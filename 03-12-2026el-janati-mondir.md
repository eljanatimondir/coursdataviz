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


### Résultats du nettoyage

| Contrôle | Effectif |
|---|---:|
| Lignes nationales du CSV | 54 822 |
| Lignes du Rhône en 2023 avant dédoublonnage | 1 921 |
| Accidents uniques conservés | 1 921 |
| Coordonnées GPS exploitables | 1 921 |
| Coordonnées exclues de la carte | 0 |
| Dates non valides | 0 |
| Luminosité non renseignée | 0 |

Le fichier officiel a été téléchargé et contrôlé par le script. Empreinte SHA-256 : `e6cb8685b7e144e56365bed7c542bd90a95c3512431b9ba0e62a01cfd4a87ac0`.

### Visualisation 1 — Répartition spatiale

![Carte hexagonale des accidents du Rhône](03-12-2026-rhone/carte.png)

Une cellule plus claire correspond à un effectif plus élevé. La cellule la plus chargée contient 66 accidents (centre approximatif : 45.763° N, 4.851° E). La carte permet de repérer les concentrations sans empiler les points. Le contour départemental n’a pas pu être téléchargé ; Lyon et les axes géographiques servent de repères. L'échelle logarithmique rend visibles les cellules peu peuplées. Ce sont des comptes par cellule, pas des taux de risque.

[Carte interactive à télécharger et ouvrir dans un navigateur](03-12-2026-rhone/carte_interactive.html).

### Visualisation 2 — Comparaison mensuelle

![Effectifs mensuels](03-12-2026-rhone/mois.png)

| Mois | Accidents |
|---|---:|
| Janv. | 159 |
| Févr. | 145 |
| Mars | 157 |
| Avr. | 176 |
| Mai | 164 |
| Juin | 192 |
| Juil. | 128 |
| Août | 125 |
| Sept. | 201 |
| Oct. | 180 |
| Nov. | 150 |
| Déc. | 144 |

**Interprétation :** le graphique montre que le nombre d'accidents corporels varie au cours de l'année 2023 dans le Rhône. Les effectifs augmentent de février (145 accidents) à avril (176), puis atteignent 192 en juin. Une baisse nette apparaît pendant l'été, avec 128 accidents en juillet et 125 en août. Septembre enregistre le maximum annuel, avec 201 accidents, soit 76 accidents de plus qu'en août (+60,8 %). Les effectifs diminuent ensuite progressivement jusqu'en décembre (144 accidents). Ces variations pourraient notamment être liées aux déplacements et aux périodes de vacances, mais les données ne permettent pas d'en établir les causes. Il s'agit d'effectifs mensuels, et non de taux de risque rapportés au trafic ou au nombre de jours.

**Justification du choix graphique :** le diagramme en barres verticales facilite la comparaison des douze mois dans l'ordre chronologique. L'axe des ordonnées commence à zéro, les valeurs sont indiquées au-dessus des barres, les mois sont abrégés et une couleur uniforme évite de créer des distinctions artificielles.

### Visualisation 3 — Comparaison selon la luminosité

![Effectifs selon la luminosité](03-12-2026-rhone/luminosite.png)

| Luminosité | Accidents | Part |
|---|---:|---:|
| Plein jour | 1 220 | 63,5 % |
| Nuit, éclairage allumé | 432 | 22,5 % |
| Nuit sans éclairage public | 126 | 6,6 % |
| Crépuscule ou aube | 124 | 6,5 % |
| Nuit, éclairage éteint | 19 | 1,0 % |

La modalité la plus fréquente est « Plein jour » (1 220, soit 63,5 %). Ce résultat décrit la distribution des accidents, pas la dangerosité de cette condition : il faudrait connaître les distances parcourues sous chaque condition.

### Règles effectivement appliquées

- **7** : libellés lisibles et graduations peu nombreuses.
- **8** : viridis pour les valeurs ordonnées, barres de couleur uniforme et annotations numériques.
- **9** : valeurs écrites au-dessus ou à côté des barres.
- **10** : graphiques 2D et grilles légères, sans décor superflu.
- **11** : catégories limitées à un département, douze mois et modalités de luminosité.
- **12** : luminosité triée par effectif, mois en ordre naturel.
- **13** : cellules hexagonales et regroupement interactif des marqueurs.
- **14** : nombres entiers et pourcentages arrondis à une décimale.
- **15** : noms de mois abrégés, non inclinés.
- **16** : trois visuels séparés pour trois questions distinctes.

### Conclusion et limites

Les 1 921 accidents recensés sur le territoire étudié montrent que la distribution spatiale, temporelle et lumineuse peut être décrite par des visuels complémentaires. Le nombre d'accidents ne mesure pas directement le risque : un secteur traversé par davantage de véhicules peut avoir plus d'accidents sans être intrinsèquement plus dangereux. Les données GPS manquantes ou aberrantes sont exclues uniquement de la carte ; les accidents non déclarés ne sont pas couverts par cette analyse.

### Reproduire le travail

```bash
pip install pandas matplotlib requests folium
python 03-12-2026-rhone/analyse.py
```

[Script Python](03-12-2026-rhone/analyse.py) · [Données nettoyées](03-12-2026-rhone/accidents_nettoyes.csv) · [Effectifs mensuels](03-12-2026-rhone/par_mois.csv) · [Effectifs par luminosité](03-12-2026-rhone/par_luminosite.csv)
