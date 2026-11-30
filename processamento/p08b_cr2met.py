# -*- coding: utf-8 -*-
"""Validação com o CR2MET v2.5 (Boisier, 2023, doi:10.5281/zenodo.7529682; CR2, Universidad de Chile), o produto em grade
de referência para o Chile continental (0,05°, ~5 km, calibrado com estações da DMC e da DGA).

  1. Normais 1991-2020 de temperatura média e precipitação do CR2MET, amostradas (vizinho mais próximo)
     em cada pixel de ~1 km do CHELSA: diferenças de T e P, no país, por faixa de latitude e por região.
  2. Köppen-Geiger, Thornthwaite (umidade; P do CR2MET com a ETP do CHELSA, já que o CR2MET não tem ETP)
     e Holdridge recalculados com o CR2MET, e concordância de área com as classes deste trabalho.
     Cenários híbridos (T do CHELSA + P do CR2MET e vice-versa) separam o efeito de cada variável.
     Concordância do Köppen do CR2MET com Beck et al. (2023), para triangular.
  3. Estações (as mesmas do p08: GHCN-Daily para T e GSOD para P): erro do CR2MET nos mesmos meses,
     lado a lado com o erro do CHELSA. Atenção: as estações da DMC entram na calibração do CR2MET, então
     esta comparação não é independente para o CR2MET.

Entrada: dados_brutos/externos/cr2met/CR2MET_{pr_v2.5_mon_stats,tmean_v2.5_mon}_1960_2021_005deg.nc
Saída:   dados_brutos/classificacoes/validacao_cr2met.json, cr2met_pixels.npz, estacoes_cr2met.csv
"""
import json

import netCDF4
import numpy as np
import pandas as pd

import classif as K
import config as C
import p08_validacao as V
from agrometeorologiapy.classificacao_climatica import KOPPEN_CLASSES

PASTA = C.EXTERNOS_DIR / "cr2met"
ARQ = {"pr": PASTA / "CR2MET_pr_v2.5_mon_stats_1960_2021_005deg.nc",
       "tmean": PASTA / "CR2MET_tmean_v2.5_mon_1960_2021_005deg.nc"}
I0 = (C.ANO_INICIO - 1960) * 12          # tempo = "months since 1959-12-15": índice 0 = jan/1960
I1 = (C.ANO_FIM - 1960 + 1) * 12
FAIXAS = {"norte": (-17.0, -30.33), "centro": (-30.33, -43.67), "sur": (-43.67, -57.0)}   # as do atlas


def ler_cr2met(var):
    """Série mensal 1991-2020 (360, nlat, nlon) em float32 com NaN, e as coordenadas."""
    with netCDF4.Dataset(ARQ[var]) as d:
        d.set_auto_mask(True)
        x = d[var][I0:I1].filled(np.nan).astype("float32")
        mask = d["cl_mask"][:].filled(0) > 0
        lat, lon = d["lat"][:].astype(float), d["lon"][:].astype(float)
    x[:, ~mask] = np.nan
    return x, lat, lon


def indices(lat_g, lon_g, lat, lon):
    """Índices (i, j) da célula do CR2MET mais próxima de cada ponto (grade regular crescente)."""
    dl, dn = lat_g[1] - lat_g[0], lon_g[1] - lon_g[0]
    i = np.clip(np.rint((lat - lat_g[0]) / dl).astype(int), 0, len(lat_g) - 1)
    j = np.clip(np.rint((lon - lon_g[0]) / dn).astype(int), 0, len(lon_g) - 1)
    return i, j


def pct_area(igual, area):
    return round(float(100 * area[igual].sum() / area.sum()), 2)


def grupo(cls):
    letras = np.array([KOPPEN_CLASSES.get(c, "?")[0] for c in range(256)])
    return letras[cls]


def comparar_grade(px, T, P):
    """T, P: normais mensais do CR2MET nos pixels (12, N). Devolve resultados e as classes."""
    ok = K.mascara_valida(T, P)
    area = px["area"] * ok
    lat = px["lat"]
    Tch, Pch, PETch = px["tas"], px["pr"], px["pet"]
    sel = lambda a: a[:, ok]

    def classes(Tx, Px):
        kp = np.zeros(len(lat), np.uint8)
        kp[ok] = K.koppen(sel(Tx), sel(Px), lat[ok])
        return kp
    kp = classes(T, P)
    kp_p = classes(Tch, P)        # só a P do CR2MET
    kp_t = classes(T, Pch)        # só a T do CR2MET
    um = np.zeros(len(lat), np.uint8)
    um[ok] = K.thornthwaite(sel(P), sel(PETch), lat[ok], so_umidade=True)["umidade"]
    hd = np.zeros(len(lat), np.uint8)
    hd[ok] = K.holdridge(sel(T), sel(P), lat[ok], so_id=True)["id"]
    hd_p = np.zeros(len(lat), np.uint8)
    hd_p[ok] = K.holdridge(sel(Tch), sel(P), lat[ok], so_id=True)["id"]

    beck = np.load(C.CLASSES_DIR / "validacao_pixels.npz")["beck"]
    okb = ok & (beck > 0)
    res = dict(
        cobertura=pct_area(ok, px["area"]),
        koppen=pct_area(kp == px["koppen"], area),
        koppen_grupos=pct_area(grupo(kp) == grupo(px["koppen"]), area),
        koppen_so_p=pct_area(kp_p == px["koppen"], area),
        koppen_so_t=pct_area(kp_t == px["koppen"], area),
        umidade=pct_area(um == px["th_umidade"], area),
        zona=pct_area(hd == px["holdridge"], area),
        zona_so_p=pct_area(hd_p == px["holdridge"], area),
        beck_x_cr2met=pct_area(kp == beck, px["area"] * okb),
        beck_x_chelsa=pct_area(px["koppen"] == beck, px["area"] * okb),
    )
    # composição Köppen (% da área) com os dois dados
    comp = {}
    for c in np.union1d(np.unique(kp[ok]), np.unique(px["koppen"][ok])):
        a1, a2 = area[px["koppen"] == c].sum(), area[kp == c].sum()
        if max(a1, a2) / area.sum() >= 0.005:
            comp[KOPPEN_CLASSES[int(c)]] = dict(chelsa=round(float(100 * a1 / area.sum()), 2),
                                                cr2met=round(float(100 * a2 / area.sum()), 2))
    res["composicao_koppen"] = dict(sorted(comp.items(), key=lambda x: -x[1]["chelsa"]))
    conf = {}
    for a in np.unique(px["koppen"][ok]):
        for b in np.unique(kp[ok & (px["koppen"] == a)]):
            p = 100 * area[(px["koppen"] == a) & (kp == b)].sum() / area.sum()
            if p >= 0.5:
                conf[f"{KOPPEN_CLASSES[int(a)]}>{KOPPEN_CLASSES[int(b)]}"] = round(float(p), 2)
    res["confusao"] = dict(sorted(conf.items(), key=lambda x: -x[1]))
    return res, dict(koppen=kp, umidade=um, holdridge=hd), ok


def diferencas(px, T, P, ok, regioes):
    """Diferenças das variáveis anuais (CR2MET − CHELSA) no país, por faixa e por região."""
    ta_cr, ta_ch = T.mean(0), px["v_t_anual"]
    pa_cr, pa_ch = P.sum(0), px["v_p_anual"]
    area = px["area"]

    def resumo(m):
        m = m & ok
        a = area[m]
        dt = ta_cr[m] - ta_ch[m]
        razao = np.average(pa_cr[m], weights=a) / np.average(pa_ch[m], weights=a)
        pr_rel = 100 * (pa_cr[m] - pa_ch[m]) / np.maximum(pa_ch[m], 1)
        o = np.argsort(pr_rel)
        mediana = pr_rel[o][np.searchsorted(np.cumsum(a[o]), a.sum() / 2)]
        return dict(pct_area=round(float(100 * a.sum() / area[ok].sum()), 1),
                    t_dif=round(float(np.average(dt, weights=a)), 2),
                    t_mae=round(float(np.average(np.abs(dt), weights=a)), 2),
                    p_chelsa=round(float(np.average(pa_ch[m], weights=a)), 0),
                    p_cr2met=round(float(np.average(pa_cr[m], weights=a)), 0),
                    p_razao_volume=round(float(razao), 3), p_dif_rel_mediana=round(float(mediana), 1))
    out = dict(pais=resumo(np.ones_like(ok)))
    out["faixas"] = {k: resumo((px["lat"] <= n) & (px["lat"] > s)) for k, (n, s) in FAIXAS.items()}
    out["regioes"] = {}
    for r in sorted(set(regioes[1:])):
        m = regioes[px["unidade"]] == r
        if (m & ok).any():
            out["regioes"][r] = resumo(m)
    return out, ta_cr - ta_ch, 100 * (pa_cr - pa_ch) / np.maximum(pa_ch, 1)


def estacoes(serie, lat_g, lon_g):
    """Erro do CR2MET nas estações do p08, nos mesmos meses válidos, ao lado do erro do CHELSA."""
    linhas = []
    # temperatura (GHCN)
    mens, st, _ = V.serie_ghcn()
    ref = pd.read_csv(C.CLASSES_DIR / "estacoes.csv", dtype={"id": str}).set_index("id")
    for i, m in mens.items():
        if i not in ref.index:
            continue
        a, b = indices(lat_g, lon_g, np.array([st.loc[i, "lat"]]), np.array([st.loc[i, "lon"]]))
        cr = pd.Series({(1991 + k // 12, k % 12 + 1): serie["tmean"][k, a[0], b[0]] for k in range(360)})
        cr = cr.reindex(m.index)
        okm = cr.notna()
        if okm.sum() < 120:
            continue
        linhas.append(dict(variavel="T", id=i, nome=ref.loc[i, "nome"], lat=ref.loc[i, "lat"], lon=ref.loc[i, "lon"],
                           elev=ref.loc[i, "elev"], vies_chelsa=ref.loc[i, "vies"],
                           vies_cr2met=round(float((cr[okm] - m[okm]).mean()), 2)))
    # precipitação (GSOD): total anual das normais mensais nos mesmos meses
    mens, meta, _ = V.serie_gsod()
    ref = pd.read_csv(C.CLASSES_DIR / "estacoes_precip.csv", dtype={"id": str}).set_index("id")
    for i, m in mens.items():
        if i not in ref.index:
            continue
        a, b = indices(lat_g, lon_g, np.array([meta[i]["lat"]]), np.array([meta[i]["lon"]]))
        cr = pd.Series({(1991 + k // 12, k % 12 + 1): serie["pr"][k, a[0], b[0]] for k in range(360)}).reindex(m.index)
        if cr.isna().any():
            continue
        mes = m.index.get_level_values(1)
        est, c2 = m.groupby(mes).mean().sum(), cr.groupby(mes).mean().sum()
        linhas.append(dict(variavel="P", id=i, nome=ref.loc[i, "nome"], lat=ref.loc[i, "lat"], lon=ref.loc[i, "lon"],
                           elev=ref.loc[i, "elev"], p_estacao=ref.loc[i, "p_estacao"], p_chelsa=ref.loc[i, "p_chelsa"],
                           p_cr2met=round(float(c2), 1), vies_chelsa=ref.loc[i, "vies_rel"],
                           vies_cr2met=round(float(100 * (c2 - est) / est), 1)))
    tab = pd.DataFrame(linhas)
    tab.to_csv(C.CLASSES_DIR / "estacoes_cr2met.csv", index=False, encoding="utf-8")
    t, p = tab[tab.variavel == "T"], tab[tab.variavel == "P"]
    return dict(
        t=dict(n=len(t), vies_medio_chelsa=round(float(t.vies_chelsa.mean()), 2),
               vies_medio_cr2met=round(float(t.vies_cr2met.mean()), 2),
               vies_abs_medio_chelsa=round(float(t.vies_chelsa.abs().mean()), 2),
               vies_abs_medio_cr2met=round(float(t.vies_cr2met.abs().mean()), 2)),
        p=dict(n=len(p), vies_rel_mediano_chelsa=round(float(p.vies_chelsa.median()), 1),
               vies_rel_mediano_cr2met=round(float(p.vies_cr2met.median()), 1),
               vies_rel_abs_medio_chelsa=round(float(p.vies_chelsa.abs().mean()), 1),
               vies_rel_abs_medio_cr2met=round(float(p.vies_cr2met.abs().mean()), 1)))


def main():
    px = dict(np.load(C.CLASSES_DIR / "pixels.npz"))
    transform = C.grade()[0]
    lon_px = (transform.c + (px["col"] + 0.5) * transform.a).astype(float)
    serie = {}
    for v in ("tmean", "pr"):
        serie[v], lat_g, lon_g = ler_cr2met(v)
        print(v, serie[v].shape, f"{np.isfinite(serie[v][0]).mean():.1%} de células válidas")
    i, j = indices(lat_g, lon_g, px["lat"].astype(float), lon_px)
    normal = {v: np.stack([np.nanmean(serie[v][m::12], axis=0)[i, j] for m in range(12)]) for v in serie}
    T, P = normal["tmean"], normal["pr"]

    print("1. classificações com o CR2MET")
    res, cls, ok = comparar_grade(px, T, P)
    print({k: v for k, v in res.items() if not isinstance(v, dict)})
    print("2. diferenças de T e P")
    tab = pd.read_csv(C.GADM_DIR / "unidades.csv")
    regioes = np.array([""] + tab.sort_values("indice").region.tolist(), dtype=object)
    res["diferencas"], dt, dp = diferencas(px, T, P, ok, regioes)
    print(json.dumps({k: v for k, v in res["diferencas"].items() if k != "regioes"}, indent=1))
    print(pd.DataFrame(res["diferencas"]["regioes"]).T.to_string())
    print("3. estações")
    res["estacoes"] = estacoes(serie, lat_g, lon_g)
    print(res["estacoes"])
    np.savez_compressed(C.CLASSES_DIR / "cr2met_pixels.npz", ok=ok, t_dif=np.where(ok, dt, np.nan).astype("float32"),
                        p_dif_rel=np.where(ok, dp, np.nan).astype("float32"), **cls)
    (C.CLASSES_DIR / "validacao_cr2met.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
