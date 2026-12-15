"""Protocole d'évaluation commun, décrit dans PROTOCOLE.md.

Reprend les fonctions de notebooks/00_exploration.ipynb pour les notebooks 01 et 02.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
HORIZON = 14

# Validation croisée dans le temps : 4 plis de 3 mois, fenêtre d'entraînement croissante.
PLIS = [
    ("2024-07-01", "2024-09-30"),
    ("2024-10-01", "2024-12-31"),
    ("2025-01-01", "2025-03-31"),
    ("2025-04-01", "2025-06-30"),
]
EVALUATION_FINALE = [("2025-07-01", "2026-06-30")]  # utilisée une seule fois, en tâche 8


def charger():
    """Arrivées 2021-2025 et calendrier, indexés par date."""
    arrivees = pd.read_csv(ROOT / "data" / "arrivees_2021_2025.csv", parse_dates=["date"], index_col="date")
    calendrier = pd.read_csv(ROOT / "data" / "calendrier.csv", parse_dates=["date"], index_col="date")
    return arrivees, calendrier


def points_de_depart(debut, fin):
    """Dimanches t dont les 14 jours suivants (lundi t+1 à dimanche t+14) sont dans [debut, fin]."""
    debut, fin = pd.Timestamp(debut), pd.Timestamp(fin)
    return pd.date_range(debut - pd.Timedelta(days=1), fin - pd.Timedelta(days=HORIZON), freq="W-SUN")


def dates_prevues(t):
    """Les 14 jours prévus depuis le point de départ t."""
    return pd.date_range(t + pd.Timedelta(days=1), periods=HORIZON)


def evaluer(construire, series, calendrier, plis=PLIS):
    """construire(entrainement, calendrier) -> prevoir(historique, depart) -> DataFrame (14 jours x hôtels).

    Le modèle est construit sur les données antérieures au pli.
    À chaque point de départ, il reçoit les arrivées connues jusqu'à ce jour inclus.
    Le calendrier est connu sur tout l'horizon.
    """
    lignes = []
    for k, (debut, fin) in enumerate(plis, start=1):
        prevoir = construire(series.loc[: pd.Timestamp(debut) - pd.Timedelta(days=1)], calendrier)
        for t in points_de_depart(debut, fin):
            dates = dates_prevues(t)
            prev = prevoir(series.loc[:t], t)
            for h in series.columns:
                lignes.append(pd.DataFrame({
                    "pli": k, "depart": t, "date": dates, "h": np.arange(1, HORIZON + 1), "hotel": h,
                    "vrai": series.loc[dates, h].to_numpy(), "prev": prev.loc[dates, h].to_numpy(),
                }))
    return pd.concat(lignes, ignore_index=True)


def metriques(res, par="hotel"):
    """MAE, RMSE, WAPE et biais (prévision - réel)."""
    res = res.assign(e=res.prev - res.vrai)
    g = res.assign(ae=res.e.abs(), se=res.e**2).groupby(par)
    return pd.DataFrame({
        "MAE": g.ae.mean(),
        "RMSE": np.sqrt(g.se.mean()),
        "WAPE %": 100 * g.ae.sum() / g.vrai.sum(),
        "Biais": g.e.mean(),
    }).round(1)


# Références naïves


def naif_semaine(entrainement, calendrier):
    """Répète les 7 derniers jours observés."""
    return lambda hist, t: pd.DataFrame(
        np.tile(hist.iloc[-7:].to_numpy(), (2, 1)), columns=hist.columns, index=dates_prevues(t))


def naif_4_semaines(entrainement, calendrier):
    """Moyenne des 4 dernières semaines, jour par jour de la semaine."""
    def prevoir(hist, t):
        profil = hist.iloc[-28:].to_numpy().reshape(4, 7, -1).mean(axis=0)
        return pd.DataFrame(np.tile(profil, (2, 1)), columns=hist.columns, index=dates_prevues(t))
    return prevoir


def naif_annee(entrainement, calendrier):
    """Même jour de la semaine, 52 semaines plus tôt (364 jours)."""
    def prevoir(hist, t):
        dates = dates_prevues(t)
        return hist.loc[dates - pd.Timedelta(days=364)].set_axis(dates)
    return prevoir


NAIVES = {"Semaine précédente": naif_semaine, "Moyenne 4 semaines": naif_4_semaines, "Année précédente": naif_annee}
