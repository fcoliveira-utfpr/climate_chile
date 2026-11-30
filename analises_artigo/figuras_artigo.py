# -*- coding: utf-8 -*-
"""Figuras do artigo (Terra Australis): as figuras do atlas em espanhol a 300 dpi (exigência da revista)
e a figura da área de estudo, em analises_artigo/figuras/. Roda com os dados de dados_brutos/
(ou com os assets do release dados-v1.0 descompactados lá).

Uso: python analises_artigo/figuras_artigo.py
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "processamento"))

import config as C  # noqa: E402
import p09_atlas as P  # noqa: E402
import geopandas as gpd  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

SAIDA = Path(__file__).resolve().parent / "figuras"
CIDADES = [("Arica", -18.48, -70.31), ("Antofagasta", -23.65, -70.40), ("La Serena", -29.90, -71.25),
           ("Santiago", -33.45, -70.66), ("Concepción", -36.83, -73.05), ("Temuco", -38.74, -72.60),
           ("Puerto Montt", -41.47, -72.94), ("Coyhaique", -45.57, -72.07), ("Punta Arenas", -53.16, -70.92)]


def area_estudo():
    """Figura 1: temperatura média anual como fundo (marca o relevo andino), regiões e cidades de referência."""
    B = P.Base()
    reg = gpd.read_file(C.SITE_DADOS / "regiones.geojson")
    fundo = B.grade(B.px["v_t_anual"])
    fig, axs = B.paineis()

    def desenho(ax):
        im = ax.imshow(fundo, extent=B.ext, cmap="RdYlBu_r", vmin=-10, vmax=22, interpolation="nearest", alpha=0.85)
        for n, la, lo in CIDADES:
            ax.plot(lo, la, "o", ms=3.5, mfc="k", mec="w", mew=0.6, zorder=6)
            ax.annotate(n, (lo, la), xytext=(4, 2), textcoords="offset points", fontsize=6.5, zorder=7,
                        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.75))
        return im
    im = B.eixos(axs[0], "es", desenho)
    curto = {"Libertador General Bernardo O'Higgins": "O'Higgins", "Metropolitana de Santiago": "Metropolitana",
             "Aysén del General Carlos Ibáñez del Campo": "Aysén", "Magallanes y de la Antártica Chilena": "Magallanes",
             "Arica y Parinacota": "Arica y\nParinacota"}
    for ax, (norte, _) in zip(axs[0], P.FAIXAS):
        for _, r in reg.iterrows():   # nome no oceano, à latitude do centroide da região
            y = r.geometry.representative_point().y
            y = min(y, norte - 0.8) if y < norte else y   # não encosta no rótulo da faixa
            ax.text(-75.8, y, curto.get(r.region, r.region), fontsize=6, color="#333", style="italic", zorder=5,
                    va="center", clip_on=True, bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.7))
    cb = fig.colorbar(im, ax=list(axs[0]), shrink=0.85, pad=0.02)
    cb.set_label("Temperatura media anual (°C)")
    fig.savefig(SAIDA / "fig01_area_estudio.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    SAIDA.mkdir(exist_ok=True)
    area_estudo()
    if "--so-area" in sys.argv:
        return
    # atlas em espanhol a 300 dpi, gravado em analises_artigo/figuras/es/
    P.DPI = 300
    C.SITE_ATLAS = SAIDA
    C.IDIOMAS = ["es"]
    P.main()
    print("figuras ->", SAIDA)


if __name__ == "__main__":
    main()
