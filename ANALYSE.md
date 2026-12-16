# En 2026, les modèles de fondation ont-ils déjà détrôné les approches connues ?

Pour : Karim — Rédigé par : Wassim

<!-- toc -->
## Sommaire

- [En une phrase](#en-une-phrase)
- [Ce que montrent nos mesures](#ce-que-montrent-nos-mesures)
- [Ce que disent les classements publiés](#ce-que-disent-les-classements-publiés)
- [Limites](#limites)
- [Conséquences pour le client](#conséquences-pour-le-client)
<!-- /toc -->

## En une phrase

Sur nos deux séries, oui : Chronos-3 et TimesFM 3.0, sans aucun entraînement, prévoient mieux que le modèle TiDE entraîné sur 2021-2025, et l'écart est net.

## Ce que montrent nos mesures

Année juillet 2025 - juin 2026, utilisée une seule fois. Prévision à 14 jours depuis 50 dimanches. La MAE est l'erreur moyenne, en arrivées par jour.

| Modèle | MAE Centre | MAE Océan | Biais Centre | Biais Océan | MAE relative | Entraînement | Une prévision |
|---|---|---|---|---|---|---|---|
| Semaine précédente | 34,1 | 21,7 | 0,2 | −0,1 | 1,19 | aucun | immédiat |
| Moyenne 4 semaines | 27,8 | 18,8 | −0,3 | 0,0 | 1,00 | aucun | immédiat |
| Année précédente (méthode actuelle) | 32,4 | 19,8 | −5,6 | −2,6 | 1,11 | aucun | immédiat |
| TiDE, série seule | 25,1 | 16,7 | −6,3 | −4,2 | 0,90 | 2 s | 0,02 s |
| TiDE, avec calendrier | 25,5 | 15,7 | −7,0 | −3,4 | 0,88 | 2 s | 0,02 s |
| Chronos-3 small, série seule | 23,3 | 15,2 | −5,0 | −3,1 | 0,82 | aucun | 0,4 s |
| Chronos-3 small, avec calendrier | **22,4** | **14,3** | −5,4 | −2,7 | **0,78** | aucun | 2,7 s |
| TimesFM 3.0, série seule | 23,6 | 15,1 | −5,0 | −2,3 | 0,83 | aucun | 0,4 s |
| TimesFM 3.0, avec calendrier | 23,3 | 14,5 | −4,7 | −2,7 | 0,81 | aucun | 1,7 s |

La MAE relative rapporte la MAE à celle de la moyenne 4 semaines, en moyenne sur les deux hôtels. Les temps de prévision sont mesurés sur processeur.

- **Les deux approches battent les références naïves.** Par rapport à la méthode actuelle du directeur, l'erreur baisse de 31 % au Centre et de 28 % à l'Océan avec Chronos-3, de 21 % avec TiDE.
- **Chronos-3 bat TiDE, et l'écart est net.** Avec calendrier, l'écart de MAE est de 3,2 au Centre (intervalle à 95 % : 2,4 à 4,0) et de 1,4 à l'Océan (1,0 à 1,9). Chronos-3 gagne 90 % des points de départ au Centre et 84 % à l'Océan.
- **L'écart dépasse la variabilité de l'entraînement.** D'une graine à l'autre, la MAE de TiDE varie avec un écart-type de 0,6 au Centre et de 0,2 à l'Océan. Sa moyenne sur 5 graines est de 24,8 et 15,8 avec calendrier. Le tableau présente la graine 0, fixée à l'avance.
- **Le calendrier aide surtout Chronos-3.** Il lui fait gagner 1,0 au Centre et 0,9 à l'Océan. Pour TiDE, le gain est net à l'Océan (1,0) mais pas au Centre.
- **Un second modèle de fondation confirme.** TimesFM 3.0, lui aussi sans entraînement, bat nettement TiDE : 2,2 de moins au Centre, 1,2 à l'Océan. Chronos-3 reste devant lui au Centre (écart de 1,0, net) et à égalité à l'Océan.
- **L'avantage tient partout.** Chronos-3 est devant dans les deux hôtels, aux quatre saisons, les jours d'événement comme les autres jours.
- **L'horizon ne dégrade pas la prévision.** La deuxième semaine est aussi bien prévue que la première.

La validation 2024-2025 annonçait le même classement : 22,1 et 13,0 pour Chronos-3, 24,5 et 13,9 pour TiDE.

## Ce que disent les classements publiés

Sources consultées le 15/12/2026.

| Source | Ce qu'elle publie |
|---|---|
| [Fiche de Chronos-3](https://huggingface.co/amazon/chronos-3-small) (Amazon, décembre 2026) | Gain sur la référence naïve saisonnière, en prévision ponctuelle : 42 % sur fev-bench, 35 % sur GIFT-Eval, 38 % sur TIME pour la taille small |
| [Dépôt de TimesFM](https://github.com/google-research/timesfm) (Google, août 2026) | TimesFM 3.0 annoncé premier sur les trois mêmes classements |
| Classements [fev-bench](https://huggingface.co/spaces/autogluon/fev-leaderboard), [GIFT-Eval](https://huggingface.co/spaces/Salesforce/GIFT-Eval), [TIME](https://huggingface.co/spaces/Real-TSF/TIME-leaderboard) | Des dizaines de jeux de données et de tâches. Lus ici à travers ce qu'en rapportent les deux éditeurs |

- **Ce qu'ils permettent de conclure.** En moyenne sur beaucoup de séries, les modèles de fondation battent largement les références naïves sans entraînement. Notre mesure va dans le même sens.
- **Ce qu'ils ne permettent pas de conclure.** Une moyenne sur des centaines de séries ne dit rien de nos deux hôtels. Notre gain sur la moyenne 4 semaines est de 22 %, loin des 35 à 42 % publiés : nos séries sont très bruitées. Les chiffres viennent des éditeurs eux-mêmes, et deux éditeurs se disent chacun premier. Les classements ne testent ni nos événements rares, ni notre calendrier, ni le coût chez un client.
- **Ce que notre mesure ajoute.** Un protocole identique pour tous les modèles, sur des séries que les modèles n'ont pas pu voir, avec un intervalle sur chaque écart.

## Limites

- **Données.** Deux séries fictives, quatre ans d'historique. Le résultat ne se généralise pas à d'autres clients sans mesure.
- **Bruit.** Les arrivées varient de ±40 % autour de leur niveau du moment. Même le meilleur modèle se trompe de 22 arrivées par jour au Centre, soit 28 % du volume.
- **Niveau.** L'année 2025-2026 est plus haute que la précédente (79 arrivées par jour au Centre contre 73). Tous les modèles prévoient trop peu : biais de −5 à −7 au Centre.
- **Événements rares.** Les jours de salon et de congrès restent mal prévus au Centre : 48 à 52 d'erreur pour Chronos-3, 67 à 82 pour TiDE. Il n'y a que 4 jours de chaque sur l'année.
- **Protocole.** TiDE est figé pendant 12 mois. Un réentraînement régulier pourrait réduire l'écart. Une seule année de test.
- **Ce qui n'a pas été testé.** Une seule architecture entraînée et un seul réglage, qui lit 56 jours d'historique. Deux modèles de fondation, Chronos-3 dans sa taille small et TimesFM 3.0. Ni les tailles supérieures de Chronos, ni l'ajustement d'un modèle de fondation sur nos données.

## Conséquences pour le client

- **Précision.** Chronos-3 avec le calendrier est le meilleur choix mesuré. Le directeur gagne environ 10 arrivées d'erreur par jour au Centre et 5,5 à l'Océan par rapport à sa méthode actuelle.
- **Coût.** Aucun entraînement. Une prévision prend moins de 3 secondes sur un processeur ordinaire, pour un besoin d'une prévision par semaine. Aucune carte graphique n'est nécessaire. Le modèle pèse 311 Mo.
- **Maintenance.** Rien à réentraîner quand les données s'allongent. En contrepartie, le client dépend d'un modèle publié par un tiers : il faut figer la version utilisée et refaire cette mesure avant tout changement de version.
- **Licence.** Chronos-3 est sous licence Apache-2.0, qui permet l'usage commercial. Les poids de TimesFM 3.0 sont sous licence non commerciale : ce modèle a été mesuré, mais il ne peut pas être mis en service chez le client.
- **Confidentialité.** Le modèle tourne en local. Aucune donnée du client ne sort.
- **Risques.** Le modèle sous-estime les arrivées : prévoir une marge de personnel, surtout au Centre. Les jours de salon et de congrès demandent toujours un ajustement humain.
- **Suite proposée.** Garder la moyenne 4 semaines comme repère permanent, et suivre la MAE et le biais chaque mois. Le modèle entraîné reste une solution de repli, sans dépendance externe.

Le consultant a raison sur ce cas. Il a tort sur un point : « sans entraînement » ne veut pas dire « sans mesure ». C'est le protocole commun qui permet de l'affirmer.
