# -*- coding: utf-8 -*-
"""Limites administrativos (GADM 4.1): comunas (nível 3, 345) e regiões (nível 1, 16); a província
(nível 2) segue como atributo da comuna.

O Chile insular oceânico fica fora: as geometrias são recortadas pelo bbox continental de config.py
(saem as comunas de Isla de Pascua e Juan Fernández, e as ilhas Desventuradas da comuna de Valparaíso).

Grava:
  dados/comunas.geojson    (geometria simplificada ~300 m; id = GID_3, region, provincia, comuna)
  dados/regiones.geojson   (só desenho)
  dados_brutos/gadm/unidades.tif   (índice 1..N da comuna por pixel da grade CHELSA; 0 = fora)
  dados_brutos/gadm/unidades.csv   (índice -> id, region, provincia, comuna)
"""
import json

import geopandas as gpd
import numpy as np
import pandas as pd
import rasterio
from rasterio.features import rasterize
from shapely.geometry import box

import config as C

GPKG = C.GADM_DIR / "gadm41_CHL.gpkg"
TOL = 0.003   # graus (~300 m), simplificação para o site (comunas)
TOL_REGIAO = 0.008   # regiões: só contorno, ~800 m

# GADM 4.1 trunca nomes de região em 32 caracteres e usa grafias em inglês ou antigas
REGIOES = {
    "Aysén del General Ibañez del Cam": "Aysén del General Carlos Ibáñez del Campo",
    "Libertador General Bernardo O'Hi": "Libertador General Bernardo O'Higgins",
    "Santiago Metropolitan": "Metropolitana de Santiago",
    "Magallanes y Antártica Chilena": "Magallanes y de la Antártica Chilena",
    "Araucanía": "La Araucanía",
    "Bío-Bío": "Biobío",
}
PROVINCIAS = {"Bío-Bío": "Biobío"}


def geojson_leve(gdf, campos, arq, tol=TOL):
    g = gdf[campos + ["geometry"]].copy()
    g["geometry"] = g.geometry.simplify(tol, preserve_topology=True)
    g = g[~g.geometry.is_empty]
    texto = g.to_json(drop_id=True, ensure_ascii=False)
    js = json.loads(texto)

    def arred(c):
        return [arred(x) for x in c] if isinstance(c[0], list) else [round(c[0], 4), round(c[1], 4)]
    for f in js["features"]:
        f["geometry"]["coordinates"] = arred(f["geometry"]["coordinates"])
    arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{arq.name}: {len(g)} feições, {arq.stat().st_size / 1e6:.2f} MB")


def recortar(gdf):
    """Recorta pelo bbox continental e descarta o que ficou vazio (Chile insular)."""
    caixa = box(C.OESTE, C.SUL, C.LESTE, C.NORTE)
    g = gdf.copy()
    g["geometry"] = g.geometry.intersection(caixa)
    fora = g[g.geometry.is_empty]
    if len(fora):
        col = "NAME_3" if "NAME_3" in fora else "NAME_1"
        print("Fora do bbox continental:", list(fora[col]))
    return g[~g.geometry.is_empty].reset_index(drop=True)


def main():
    C.SITE_DADOS.mkdir(parents=True, exist_ok=True)
    g3 = gpd.read_file(GPKG, layer="ADM_ADM_3")
    # GADM 4.1 chama Pozo Almonte (provincia del Tamarugal) de "Tocopilla", nome repetido da comuna de
    # Antofagasta; Pozo Almonte não aparece em nenhuma outra feição
    erro = (g3.NAME_2 == "Tamarugal") & (g3.NAME_3 == "Tocopilla")
    g3.loc[erro, "NAME_3"] = "Pozo Almonte"
    g3 = recortar(g3)
    g3["id"] = g3["GID_3"]
    g3["region"] = g3["NAME_1"].replace(REGIOES)
    g3["provincia"] = g3["NAME_2"].replace(PROVINCIAS)
    g3["comuna"] = g3["NAME_3"]
    dup = g3[g3.comuna.duplicated(keep=False)]
    if len(dup):
        print("Nomes de comuna repetidos:", dup[["region", "provincia", "comuna"]].values.tolist())
    g3 = g3.sort_values(["region", "comuna"]).reset_index(drop=True)
    g3["indice"] = np.arange(1, len(g3) + 1)

    g1 = recortar(gpd.read_file(GPKG, layer="ADM_ADM_1"))
    g1["id"] = g1["GID_1"]
    g1["region"] = g1["NAME_1"].replace(REGIOES)

    geojson_leve(g3, ["id", "region", "provincia", "comuna"], C.SITE_DADOS / "comunas.geojson")
    geojson_leve(g1, ["id", "region"], C.SITE_DADOS / "regiones.geojson", TOL_REGIAO)

    transform, crs, shape = C.grade()
    idx = rasterize(zip(g3.geometry, g3.indice), out_shape=shape, transform=transform,
                    fill=0, dtype="int16")
    # unidades pequenas sem nenhum centro de pixel: usa all_touched só para elas
    faltam = sorted(set(g3.indice) - set(np.unique(idx)))
    if faltam:
        sub = g3[g3.indice.isin(faltam)]
        extra = rasterize(zip(sub.geometry, sub.indice), out_shape=shape, transform=transform,
                          fill=0, dtype="int16", all_touched=True)
        idx = np.where((idx == 0) & (extra > 0), extra, idx)
        print("Rasterizadas com all_touched:", list(sub.comuna))
    perfil = dict(driver="GTiff", height=shape[0], width=shape[1], count=1, dtype="int16",
                  crs=crs, transform=transform, nodata=0, compress="deflate")
    with rasterio.open(C.GADM_DIR / "unidades.tif", "w", **perfil) as dst:
        dst.write(idx, 1)
    contagem = pd.Series(idx[idx > 0]).value_counts()
    tab = g3[["indice", "id", "region", "provincia", "comuna"]].copy()
    tab["n_pixels"] = tab.indice.map(contagem).fillna(0).astype(int)
    tab.to_csv(C.GADM_DIR / "unidades.csv", index=False, encoding="utf-8")
    print(f"{len(tab)} comunas; pixels por unidade: mín {tab.n_pixels.min()}, "
          f"mediana {tab.n_pixels.median():.0f}; total {tab.n_pixels.sum()}")
    print(tab.nsmallest(5, "n_pixels").to_string())


if __name__ == "__main__":
    main()
