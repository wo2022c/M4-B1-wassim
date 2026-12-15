# Protocole d'évaluation

Binôme : Wassim, Fred, Nelson

Code : `notebooks/00_exploration.ipynb`, fonctions `points_de_depart`, `evaluer` et `metriques`.

<!-- toc -->
## Sommaire

- [Découpage dans le temps](#découpage-dans-le-temps)
  - [Découpages écartés](#découpages-écartés)
- [Prévision demandée](#prévision-demandée)
- [Références naïves](#références-naïves)
- [Métriques](#métriques)
<!-- /toc -->

## Découpage dans le temps

- Entraînement et réglage : 01/07/2021 - 30/06/2025.
- Validation croisée dans le temps : 4 plis de 3 mois, entre le 01/07/2024 et le 30/06/2025. Pour chaque pli, le modèle est entraîné sur toutes les données antérieures (fenêtre croissante).

  | Pli | Entraînement | Validation |
  | --- | --- | --- |
  | 1 | 01/07/2021 - 30/06/2024 | 01/07/2024 - 30/09/2024 |
  | 2 | 01/07/2021 - 30/09/2024 | 01/10/2024 - 31/12/2024 |
  | 3 | 01/07/2021 - 31/12/2024 | 01/01/2025 - 31/03/2025 |
  | 4 | 01/07/2021 - 31/03/2025 | 01/04/2025 - 30/06/2025 |

  Les 4 plis couvrent toutes les saisons d'une année.
- Évaluation finale : juillet 2025 - juin 2026, utilisée une seule fois. Le modèle est entraîné sur 2021-2025 puis figé, sans réentraînement.

### Découpages écartés

| Découpage | Raison |
|---|---|
| 1 pli de 12 mois | Un seul entraînement : l'estimation est plus fragile. Le modèle n'apprend rien de la dernière année. |
| 12 plis d'un mois | 3 fois plus d'entraînements. Seulement 3 ou 4 points de départ par pli : les résultats par pli sont trop bruités. |
| Plis sur des années antérieures à 2024 | Trop peu de données d'entraînement après la reprise de 2022. |

Limite du découpage retenu : en validation, le modèle est réentraîné tous les 3 mois. À l'évaluation finale, il reste figé 12 mois. La validation est donc un peu optimiste.

## Prévision demandée

- Horizon : 14 jours.
- Points de départ des prévisions : chaque dimanche. La prévision couvre du lundi au dimanche de la semaine suivante. Ce sont les dimanches dont les 14 jours suivants tombent dans la période évaluée : 45 en validation (12 + 11 + 11 + 11), 50 en évaluation finale.
- Informations disponibles à chaque point de départ :
  - les arrivées jusqu'au dimanche inclus ;
  - le calendrier sur tout l'horizon, car il est connu à l'avance ;
  - aucune arrivée postérieure au point de départ.

## Références naïves

MAE sur les 4 plis de validation, en arrivées par jour.

| Référence | Définition | MAE Centre | MAE Océan |
| --- | --- | --- | --- |
| Semaine précédente | Les 7 derniers jours, répétés deux fois | 31,5 | 18,6 |
| Moyenne 4 semaines | Moyenne des 4 derniers mêmes jours de la semaine | **27,7** | **15,6** |
| Année précédente | Même jour de la semaine, 364 jours plus tôt (méthode actuelle du directeur) | 30,1 | 19,1 |

Niveau à battre : moyenne 4 semaines.

## Métriques

Calculées par hôtel, sur tous les jours prévus de tous les points de départ.

| Métrique | Définition | Pourquoi |
| --- | --- | --- |
| MAE (principale) | Moyenne de \|prévu − réel\| | En arrivées par jour, directement lisible pour le planning |
| RMSE | Racine de la moyenne de (prévu − réel)² | Pénalise les grosses erreurs des jours de pointe (files d'attente) |
| WAPE | Σ\|prévu − réel\| / Σ réel | Compare les deux hôtels malgré des niveaux différents |
| Biais | Moyenne de (prévu − réel) | Signe de l'erreur : personnel en trop (> 0) ou en manque (< 0) |

Les métriques sont aussi détaillées par horizon (1 à 14 jours), par saison, et entre jours d'événement et autres jours.
