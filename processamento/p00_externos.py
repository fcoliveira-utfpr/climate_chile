# -*- coding: utf-8 -*-
"""Baixa os dados externos usados nas etapas p03 (limites) e p08 (validação), para dados_brutos/:

  gadm/gadm41_CHL.gpkg                          limites administrativos (GADM 4.1)
  externos/ghcn/ghcnd-{stations,inventory}.txt  lista de estações GHCN-Daily (as séries vêm no p08)
  externos/gsod/isd-history.csv + {ano}/{id}.csv  NOAA GSOD, estações do Chile (código FIPS "CI")
  externos/beck/1991_2020/koppen_geiger_0p00833333.tif   Beck et al. (2023), 1 km
  externos/terraclimate/TerraClimate_19912020_{ppt,tmax,tmin,pet}.nc   normais globais
  externos/resolve/Ecoregions2017.zip           ecorregiões RESOLVE (Dinerstein et al., 2017)

Os arquivos já baixados não são baixados de novo.
"""
import zipfile
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests
from tqdm import tqdm

import config as C

EXT = C.EXTERNOS_DIR
CTRY_ISD = "CI"          # Chile no ISD/GSOD e no GHCN (FIPS 10-4)
UA = {"User-Agent": "Mozilla/5.0 (ClimaTec CL; research download)"}

URLS = {
    "gadm": "https://geodata.ucdavis.edu/gadm/gadm4.1/gpkg/gadm41_CHL.gpkg",
    "ghcn": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/{}",
    "isd": "https://www.ncei.noaa.gov/pub/data/noaa/isd-history.csv",
    "gsod": "https://www.ncei.noaa.gov/data/global-summary-of-the-day/access/{ano}/{id}.csv",
    # Beck et al. (2023), figshare 21789074, koppen_geiger_tif.zip
    "beck_api": "https://api.figshare.com/v2/articles/21789074",
    # normais globais (~150 MB cada; o serviço NCSS de recorte devolve arquivos vazios)
    "terraclimate": ("http://thredds.northwestknowledge.net:8080/thredds/fileServer/TERRACLIMATE_ALL/"
                     "climatology/TerraClimate_19912020_{v}.nc"),
    "resolve": "https://storage.googleapis.com/teow2016/Ecoregions2017.zip",
}


def baixar(url, destino, desc=None, timeout=600):
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    tmp = destino.with_name(destino.name + ".part")
    with requests.get(url, stream=True, timeout=timeout, headers=UA) as r:
        r.raise_for_status()
        total = int(r.headers.get("content-length", 0)) or None
        with open(tmp, "wb") as f, tqdm(total=total, unit="B", unit_scale=True, desc=desc or destino.name,
                                         mininterval=5, disable=total is None) as barra:
            for bloco in r.iter_content(1 << 20):
                f.write(bloco)
                barra.update(len(bloco))
    if tmp.stat().st_size == 0:
        tmp.unlink()
        raise RuntimeError(f"Download vazio: {url}")
    tmp.replace(destino)
    return destino


def gsod():
    pasta = EXT / "gsod"
    h = pd.read_csv(baixar(URLS["isd"], pasta / "isd-history.csv"), dtype=str)
    h = h[(h.CTRY == CTRY_ISD) & (h.END >= "20150101") & (h.BEGIN <= "19960101")]
    tarefas = [(a, r.USAF + r.WBAN) for _, r in h.iterrows() for a in C.ANOS
               if r.BEGIN[:4] <= str(a) <= r.END[:4]]
    print(f"GSOD: {len(h)} estações, {len(tarefas)} arquivos estação-ano")

    def um(t):
        ano, i = t
        arq = pasta / str(ano) / f"{i}.csv"
        if arq.exists():
            return
        r = requests.get(URLS["gsod"].format(ano=ano, id=i), timeout=120, headers=UA)
        if r.status_code == 404:
            return
        r.raise_for_status()
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_bytes(r.content)
    with ThreadPoolExecutor(8) as ex:
        list(tqdm(ex.map(um, tarefas), total=len(tarefas), desc="GSOD", mininterval=10))


def beck():
    destino = EXT / "beck" / "1991_2020" / "koppen_geiger_0p00833333.tif"
    if destino.exists():
        return
    arts = requests.get(URLS["beck_api"], timeout=60, headers=UA).json()
    url = next(f["download_url"] for f in arts["files"] if f["name"] == "koppen_geiger_tif.zip")
    z = baixar(url, EXT / "beck" / "koppen_geiger_tif.zip")
    with zipfile.ZipFile(z) as zf:
        nome = next(n for n in zf.namelist() if n.replace("\\", "/").endswith("1991_2020/koppen_geiger_0p00833333.tif"))
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(zf.read(nome))
    print("Beck ->", destino)


def terraclimate():
    for v in ("ppt", "tmax", "tmin", "pet"):
        url = URLS["terraclimate"].format(v=v)
        baixar(url, EXT / "terraclimate" / f"TerraClimate_19912020_{v}.nc", desc=f"TerraClimate {v}")


def main():
    baixar(URLS["gadm"], C.GADM_DIR / "gadm41_CHL.gpkg")
    for arq in ("ghcnd-stations.txt", "ghcnd-inventory.txt"):
        baixar(URLS["ghcn"].format(arq), EXT / "ghcn" / arq)
    gsod()
    beck()
    terraclimate()
    baixar(URLS["resolve"], EXT / "resolve" / "Ecoregions2017.zip")
    print("Dados externos ok")


if __name__ == "__main__":
    main()
