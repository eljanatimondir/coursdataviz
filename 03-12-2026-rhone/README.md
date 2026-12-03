# Lisibilité des visualisations et accidents routiers dans le Rhône (2023)

**Mondir EL JANATI — BUT 3 Science des données, VCOD — 3 décembre 2026**

## Partie 1 — Les règles 7 à 16

Support : [GoldenViz, Lisibilité, Wajdi Ben Saad](https://goldenviz.org/fr/readability.html). Les illustrations liées au cours n'ont pas pu être consultées ; les problèmes sont décrits à partir du texte du support et les applications sont proposées pour cette étude.

| Règle | Problème | Correction | Application personnelle |
|---|---|---|---|
| 7 — Étiquettes et graduations | Les noms et les graduations se chevauchent ou sont trop petits. | Réduire les graduations et utiliser une orientation horizontale. | Afficher les modalités de luminosité à gauche des barres. |
| 8 — Couleurs accessibles | Des teintes voisines rendent les séries difficiles à distinguer. | Employer un contraste suffisant et doubler le codage couleur par du texte. | Choisir une palette séquentielle viridis pour la carte, et écrire les effectifs sur les barres. |
| 9 — Étiquetage direct | Une légende éloignée oblige à chercher la correspondance. | Placer les informations à côté des données. | Annoter chaque barre avec son effectif. |
| 10 — Chartjunk | Les effets de relief, ombres et cadres encombrent le graphique. | Garder les éléments qui aident à lire les valeurs. | Retirer les bordures inutiles et garder une grille discrète. |
| 11 — Trop de catégories | Une longue liste rend les comparaisons pénibles. | Regrouper, filtrer ou répartir les groupes. | Limiter la carte au Rhône et le graphique temporel à douze mois. |
| 12 — Tri des barres | Un ordre arbitraire cache les extrêmes. | Trier les groupes par valeur, sauf ordre naturel pertinent. | Classer les conditions de luminosité par effectif ; conserver les mois chronologiques. |
| 13 — Surimpression | Les points se recouvrent et masquent les concentrations. | Agréger les points ou réduire leur opacité. | Utiliser des hexagones et une carte interactive avec regroupements. |
| 14 — Décimales | Les chiffres inutilement précis ralentissent la lecture. | Adapter l'arrondi au phénomène. | Effectifs entiers, pourcentages à une décimale. |
| 15 — Dates | Une accumulation de dates produit un axe illisible. | Choisir une granularité pertinente et des formats courts. | Janv., févr., mars, etc., pour la comparaison mensuelle. |
| 16 — Économie visuelle | Trop d'informations simultanées détournent l'attention. | Décomposer le message en visuels complémentaires. | Une carte pour le lieu, un graphique pour la période et un pour la luminosité. |

## Partie 2 — Nouvelle étude : Rhône (69), année 2023

Cette étude est indépendante du projet antérieur sur l'Île-de-France en 2024. Elle cherche à décrire la répartition des accidents corporels déclarés, leur évolution mensuelle et les conditions de luminosité.

Source : [BAAC, Ministère de l'Intérieur / ONISR](https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2025), [ressource Caractéristiques 2023](https://explore.data.gouv.fr/fr/resources/104dbb32-704f-4e99-a71e-43563cb604f2), Licence Ouverte. L'explorateur officiel indique 54 822 lignes au niveau national et 1 921 lignes de code départemental 69. Le calcul ci-dessous utilise directement le CSV officiel, sans réutiliser les données de l'ancien projet.

Variables : `Num_Acc` (identifiant), `dep` (département), `an`, `mois`, `jour` (date), `lat`, `long` (coordonnées GPS) et `lum` (luminosité). Une seule table suffit pour ces variables : aucune jointure avec les usagers ou véhicules, ce qui évite de multiplier les lignes par accident. Le code 69 couvre aussi la métropole de Lyon.

Le script contrôle les identifiants, les dates, les catégories de luminosité et les coordonnées ; il garde les accidents sans GPS dans les comparaisons non géographiques. La carte ne retient que les coordonnées numériques comprises dans une enveloppe géographique large du Rhône. Cette enveloppe est un contrôle de plausibilité, pas une validation cadastrale.


**Calcul en cours :** les résultats et les visualisations seront ajoutés par le workflow après téléchargement et traitement du CSV officiel.
