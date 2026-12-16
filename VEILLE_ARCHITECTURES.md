# Veille : architectures de prévision de séries temporelles

Binôme : Wassim, Fred, Nelson — Date de la veille : 15/12/2026

<!-- toc -->
## Sommaire

- [Nos séries en quelques lignes](#nos-séries-en-quelques-lignes)
- [Architectures recensées](#architectures-recensées)
- [Architectures retenues](#architectures-retenues)
<!-- /toc -->

## Nos séries en quelques lignes

- 2 séries quotidiennes (Centre, Océan), 1 461 jours, sans valeur manquante.
- Tendance : niveau bas de juillet 2021 à février 2022 (reprise), puis stable (72 et 41 arrivées par jour).
- Saisonnalité annuelle : creux d'hiver au Centre, pic de printemps à l'Océan.
- Saisonnalité hebdomadaire marquée, différente selon l'hôtel.
- Bruit fort : environ ±40 % autour de la moyenne sur 28 jours.
- Variables externes connues à l'avance : le calendrier. Effets mesurés :
  - Centre : salon ×2,1, congrès ×1,4.
  - Océan : vacances britanniques ×1,5, vacances espagnoles ×1,4.
- Contraintes retenues pour le choix :
  - variables externes : l'architecture doit utiliser le calendrier connu sur les 14 jours à prévoir ;
  - temps d'entraînement : un réglage par validation croisée demande plus de 100 entraînements.

## Architectures recensées

| Architecture | Famille | Source (lien, date) | Principe | Données nécessaires | Variables externes ? | Coût d'entraînement sur processeur | Bibliothèque |
|---|---|---|---|---|---|---|---|
| LSTM | Recurrent | [Hochreiter et Schmidhuber, 1997](https://doi.org/10.1162/neco.1997.9.8.1735) | Mémoire à portes, lit la série pas à pas | Quelques années | Oui | Moyen | neuralforecast, darts |
| DeepAR | Probabilistic recurrent | [Salinas et al., 2017](https://arxiv.org/abs/1704.04110) | LSTM autorégressif, prévoit une loi de probabilité | Plusieurs séries de préférence | Oui | Moyen | neuralforecast, pytorch-forecasting |
| TCN | Convolutional | [Bai et al., 2018](https://arxiv.org/abs/1803.01271) | Convolutions causales dilatées | Quelques années | Oui (passé) | Faible | darts |
| N-BEATSx | MLP | [Olivares et al., 2021](https://arxiv.org/abs/2104.05522) | Blocs MLP empilés, décomposition tendance et saisonnalité | Quelques années | Oui | Faible | neuralforecast |
| N-HiTS | MLP | [Challu et al., 2022](https://arxiv.org/abs/2201.12886) | N-BEATS avec échantillonnage multi-échelle | Quelques années | Oui | Faible | neuralforecast, darts |
| DLinear | Linear | [Zeng et al., 2022](https://arxiv.org/abs/2205.13504) | Tendance et reste, une couche linéaire chacun | Peu | Non | Très faible | neuralforecast, darts |
| TiDE | MLP encoder-decoder | [Das et al., 2023](https://arxiv.org/abs/2304.08424) | Encode le passé, décode avec les variables futures connues | Quelques années | Oui (passé et futur) | Faible | neuralforecast, darts |
| TSMixer(x) | MLP | [Chen et al., 2023](https://arxiv.org/abs/2303.06053) | Mélange alterné dans le temps et entre variables | Quelques années | Oui | Faible | neuralforecast, darts |
| TFT | Attention | [Lim et al., 2019](https://arxiv.org/abs/1912.09363) | LSTM, sélection de variables et attention | Beaucoup | Oui (passé et futur) | Élevé | neuralforecast, darts, pytorch-forecasting |
| PatchTST | Transformer | [Nie et al., 2022](https://arxiv.org/abs/2211.14730) | Découpe en patchs, attention entre patchs | Beaucoup | Non | Élevé | neuralforecast |
| iTransformer | Transformer | [Liu et al., 2023](https://arxiv.org/abs/2310.06625) | Attention entre variables, chaque série est un jeton | Beaucoup | Non | Moyen | neuralforecast |
| LightGBM | Gradient boosting | [Ke et al., 2017](https://proceedings.neurips.cc/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html) | Arbres de décision construits en série, sur des variables préparées (retards, jour de la semaine, calendrier) | Quelques années | Oui | Très faible | lightgbm, mlforecast, darts |
| Chronos (2 et 3) | Foundation model | [Ansari et al., 2024](https://arxiv.org/abs/2403.07815), [Chronos-2, 2025](https://arxiv.org/abs/2510.15821), Chronos-3 le 06/12/2026 | Transformer pré-entraîné sur de nombreuses séries, prévoit sans entraînement (zero shot), en quantiles | Un historique en entrée, pas d'entraînement | Oui depuis Chronos-2 (passé et futur) | Aucun, inférence seule | chronos-forecasting |
| TimesFM | Foundation model | [Das et al., 2023](https://arxiv.org/abs/2310.10688), TimesFM 3.0 en août 2026 | Transformer décodeur sur des patchs, pré-entraîné, zero shot | Un historique en entrée, pas d'entraînement | Oui (passé et futur en 3.0) | Aucun, inférence seule | timesfm |

Versions sur PyPI au 15/12/2026 : neuralforecast 3.4.1, darts 0.48.1, pytorch-forecasting 1.8.0, lightgbm 4.7.0, mlforecast 1.1.0, chronos-forecasting 3.0.0, timesfm 3.0.2.

Chronos et TimesFM ne s'entraînent pas : ils servent de point de comparaison en zero shot (tâches 10 et 11). Les poids de Chronos sont sous licence Apache-2.0. Ceux de TimesFM 3.0 sont sous licence non commerciale, alors que ceux de TimesFM 2.5 sont sous Apache-2.0.

## Architectures retenues

| Membre du binôme | Architecture | Pourquoi, au regard de nos séries et de nos contraintes |
|---|---|---|
| Wassim | TiDE (neuralforecast) | Les effets du calendrier sont forts et propres à chaque hôtel (salon ×2,1 au Centre, vacances GB ×1,5 à l'Océan). TiDE les prend en compte jour par jour sur l'horizon. Sa partie linéaire suit les saisonnalités hebdomadaire et annuelle. Variables externes : passées et futures. Temps d'entraînement : faible, 2 secondes mesurées par entraînement. |
| Fred | N-HiTS (neuralforecast) | La série combine des motifs à plusieurs échelles : semaine, saison, année. N-HiTS traite chaque échelle dans un bloc distinct. Variables externes : le calendrier entre comme variable future. Temps d'entraînement : faible, blocs MLP. |
| Nelson | LightGBM (lightgbm) | Les événements ont des effets de seuil, très différents selon l'hôtel (salon ×2,1 au Centre, ×0,86 à l'Océan). Les arbres captent ces effets et leurs interactions avec le jour de la semaine. Approche sans réseau de neurones, utile comme point de comparaison. Variables externes : le calendrier entre comme colonnes. Temps d'entraînement : très faible. |
