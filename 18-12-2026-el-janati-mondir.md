# Une même donnée, plusieurs interprétations : les émissions de CO₂

**Mondir EL JANATI — BUT 3 Science des données, parcours VCOD — Rendu du 18 décembre 2026**

## 1. Problématique

Quels pays contribuent le plus aux émissions de CO₂, et comment l'interprétation change-t-elle selon les indicateurs, les échelles ou les périodes ?

L'objectif est de comparer deux mesures de la même réalité sans confondre contribution absolue et émission moyenne par personne. Les deux graphiques principaux utilisent le même ensemble de pays et territoires et la même année. Les brouillons servent uniquement à montrer les défauts de représentation ; les versions améliorées constituent le résultat à retenir.

## 2. Données et méthode

**Source :** [Our World in Data – CO₂ and Greenhouse Gas Emissions](https://github.com/owid/co2-data), [dictionnaire des variables](https://github.com/owid/co2-data/blob/master/owid-co2-codebook.csv) ; émissions issues du Global Carbon Budget. Année retenue : **2023**, année de référence commune choisie pour la comparaison, et période 1990–2023 pour le recul historique.

| Variable | Signification et unité |
|---|---|
| country / iso_code | Pays ou territoire et code ISO |
| year | Année |
| co2 | Émissions territoriales annuelles, millions de tonnes de CO₂ (Mt) |
| co2_per_capita | Tonnes de CO₂ par habitant et par an |
| population | Nombre d'habitants |

Les émissions comptabilisées proviennent des combustibles fossiles et des procédés industriels ; le changement d'usage des terres est exclu. Les émissions liées aux importations sont attribuées au territoire où elles sont produites.

Le CSV contient 56 269 lignes entité-année. Les agrégats (monde, continents, groupes de revenus) sont exclus du classement grâce aux codes ISO à trois lettres. Cette définition inclut certains territoires et ne prétend pas définir un ensemble d'États souverains. L'unicité des couples code-année est vérifiée. En 2023, 223 entités correspondent au filtre ISO ; 218 ont des valeurs exploitables pour les deux indicateurs et une population positive. Les 5 autres sont exclues de la comparaison, sans remplacer les valeurs manquantes par zéro.

Les cinq premiers de chaque classement sont retenus, puis réunis (soit 10 entités distinctes). Cela garantit que les deux graphiques comparent exactement les mêmes entités. Le classement est calculé sur l'ensemble des entités éligibles, pas uniquement sur les barres affichées.

Relation : émissions par habitant = émissions totales (Mt) × 1 000 000 / population. Les valeurs par habitant fournies par OWID sont utilisées directement ; les totaux sont convertis en Gt (1 Gt = 1 000 Mt).

Fichier téléchargé : [https://owid-public.owid.io/data/co2/owid-co2-data.csv](https://owid-public.owid.io/data/co2/owid-co2-data.csv) ; SHA-256 : 377bd643aeeefe1eebf4913a81babf588fc8bd66d5c806905b32d94ee9334697.

## 3. Deux premières visualisations : les limites du brouillon

![Deux graphiques initiaux à critiquer](06-12-2026-co2/01_brouillons.png)

Le premier graphique montre les émissions totales et le second les émissions par habitant. Les valeurs sont réelles, mais les titres sont vagues, les unités ne sont pas indiquées, les noms inclinés sont difficiles à lire, les couleurs ne portent pas de message et l'ordre alphabétique masque les classements. Un lecteur peut comparer directement des hauteurs exprimées dans des unités différentes ou croire que le plus grand émetteur total est aussi celui dont les habitants émettent le plus.

## 4. Versions améliorées et interprétation des deux graphiques

![Comparaison des émissions totales et par habitant](06-12-2026-co2/02_versions_ameliorees.png)

### Graphique A — Émissions totales

La Chine occupe le premier rang des entités éligibles avec 12,30 Gt, soit 32,3 % des émissions mondiales de CO₂ indiquées par OWID pour 2023. Les États-Unis émettent 4,92 Gt et l'Inde 3,05 Gt. Cet indicateur mesure le volume émis sur un territoire : les grandes populations et les activités économiques peuvent contribuer à des volumes élevés. Il est pertinent pour identifier où une réduction absolue importante peut se produire, mais ne mesure pas l'émission moyenne d'une personne.

### Graphique B — Émissions par habitant

Le Qatar est en tête du classement par habitant avec 32,8 t/personne. La Chine est au rang 30 et présente 8,6 t/personne, contre 14,3 pour les États-Unis et 2,1 pour l'Inde. Les États-Unis émettent ainsi davantage par habitant que la Chine, alors que leurs émissions totales sont plus faibles. Le Qatar illustre ce contraste : premier par habitant mais seulement 42ᵉ en émissions totales dans le classement étudié. Une petite population peut donc présenter un total faible et une moyenne élevée. La normalisation modifie donc réellement la lecture des données.

Les deux graphiques répondent à des questions différentes : « où les volumes sont-ils les plus élevés ? » et « quelles sont les émissions moyennes rapportées à la population ? ». Une moyenne nationale n'est pas l'empreinte personnelle de chaque habitant.

| Entité | CO₂ total (Gt) | CO₂ par habitant (t) | Rang total | Rang par habitant |
|---|---:|---:|---:|---:|
| Chine | 12,30 | 8,6 | 1 | 30 |
| États-Unis | 4,92 | 14,3 | 2 | 12 |
| Inde | 3,05 | 2,1 | 3 | 131 |
| Russie | 1,73 | 11,9 | 4 | 17 |
| Japon | 0,99 | 7,9 | 5 | 35 |
| Koweït | 0,11 | 22,1 | 39 | 4 |
| Qatar | 0,10 | 32,8 | 42 | 1 |
| Bahreïn | 0,04 | 24,9 | 63 | 2 |
| Trinité-et-Tobago | 0,03 | 21,4 | 71 | 5 |
| Brunei | 0,01 | 23,9 | 106 | 3 |

## 5. Influence des échelles : une démonstration contrôlée

![Comparaison des axes tronqué et à zéro](06-12-2026-co2/03_effet_echelle.png)

Les deux panneaux utilisent exactement les mêmes valeurs : Trinité-et-Tobago (21,36 t/personne) et Koweït (22,09 t/personne). L'écart réel est de 3,4 %. À gauche, l'axe commence à 21,18 : la différence paraît disproportionnée parce qu'une partie des barres est masquée. À droite, la base à zéro restitue la comparaison des longueurs. Le changement d'échelle n'a modifié aucune donnée, seulement la perception. Le panneau tronqué est volontairement signalé comme un contre-exemple.

## 6. Influence de la période : de 1990 à 2023

![Évolution historique des cinq grands émetteurs](06-12-2026-co2/04_evolution.png)

La comparaison ne porte pas sur un classement rétrospectif exhaustif : elle suit les cinq entités les plus émettrices en 2023. Parmi ces entités, les États-Unis sont en tête en 1990, alors que la Chine est en tête en 2023. Les courbes montrent l'évolution des volumes annuels plutôt qu'une photographie isolée. La Chine dépasse les États-Unis vers 2006 et atteint 12,30 Gt en 2023, contre 2,49 Gt en 1990. L'Inde connaît également une forte croissance, de 0,58 à 3,05 Gt. À l'inverse, les émissions des États-Unis, de la Russie et du Japon sont plus faibles en 2023 qu'en 1990. Ces évolutions décrivent des tendances ; elles ne permettent pas d'attribuer les variations à une politique ou à une cause précise.

| Entité | 1990 (Gt) | 2023 (Gt) | Variation 1990–2023 |
|---|---:|---:|---:|
| Chine | 2,49 | 12,30 | 394,4 % |
| États-Unis | 5,13 | 4,92 | -4,0 % |
| Inde | 0,58 | 3,05 | 422,1 % |
| Russie | 2,55 | 1,73 | -31,9 % |
| Japon | 1,15 | 0,99 | -14,5 % |

Choisir une seule année peut masquer les trajectoires passées. Les émissions annuelles ne sont pas les émissions cumulées : le calcul d'une contribution historique totale depuis le début de l'industrialisation nécessiterait un autre indicateur et un périmètre temporel clairement défini. Les changements historiques des frontières nationales constituent aussi une limite.

## 7. Règles GoldenViz mobilisées

Référence : Wajdi Ben Saad (2026), [Les 25 règles d'or de la visualisation de données](https://goldenviz.org/fr/), chapitres [Complétude](https://goldenviz.org/fr/completeness.html), [Lisibilité](https://goldenviz.org/fr/readability.html) et [Intégrité](https://goldenviz.org/fr/integrity.html).

| Règle du cours | Application aux versions améliorées |
|---|---|
| 1 — Titre clair | Mention de l'indicateur et de l'année. |
| 2 — Étiquettes d'axes | Les axes identifient la mesure et le temps. |
| 3 — Clarté des unités et de l'échelle | Gt et t/personne sont distinguées. |
| 7 — Étiquettes et graduations lisibles | Barres horizontales, noms non inclinés, peu de graduations. |
| 9 — Étiquetage direct | Valeurs inscrites au bout des barres. |
| 10 — Éviter le chartjunk | Grilles légères, sans 3D ni effets décoratifs. |
| 11 — Trop de catégories | Union des deux top 5, critère annoncé et classement complet disponible en CSV. |
| 12 — Trier les barres catégorielles | Tri décroissant pour faire ressortir les rangs. |
| 14 — Précision décimale | Deux décimales en Gt, une décimale en t/personne pour les graphiques principaux. |
| 17 — Échelle appropriée | Base zéro pour les barres corrigées et démonstration de la distorsion. |
| 18 — Type de graphique | Barres pour les catégories, courbes pour les séries temporelles. |
| 20 — Éviter les doubles axes | Deux panneaux distincts au lieu d'un double axe pour les deux unités. |
| 24 — Cohérence des couleurs catégorielles | La Chine reste orange dans les deux panneaux principaux ; les autres entités restent bleues. |

## 8. Limites et conclusion

- Les émissions territoriales ne mesurent pas l'empreinte de consommation, notamment les émissions incorporées dans les importations.
- Le CO₂ seul n'inclut ni tous les gaz à effet de serre, ni le changement d'usage des terres dans cet indicateur.
- Une valeur par habitant est une moyenne, elle masque les inégalités à l'intérieur d'un pays et peut être influencée par les activités industrielles exportatrices.
- L'étude compare des estimations nationales et ne présente pas d'intervalles d'incertitude, non disponibles dans les colonnes utilisées.
- La sélection des extrêmes ne représente pas la distribution mondiale complète ; le CSV du classement complet est fourni.
- Ni la contribution absolue, ni la moyenne par habitant ne suffit à définir une responsabilité climatique individuelle ou historique.

**Conclusion :** la représentation influence la perception, et l'indicateur influence la question à laquelle on répond. Les émissions totales renseignent sur la contribution annuelle absolue ; les émissions par habitant fournissent un autre point de comparaison, normalisé par la population. Les deux mesures sont complémentaires. Des axes explicites et non tronqués, des catégories comparables et une période annoncée permettent de communiquer ces résultats sans amplifier artificiellement les différences.

## 9. Reproductibilité

Python, Pandas et Matplotlib. Le script télécharge le CSV officiel, filtre les données, produit les quatre figures et génère ce compte rendu.

~~~bash
pip install pandas matplotlib requests
python 06-12-2026-co2/analyse.py
~~~

[Code Python](06-12-2026-co2/analyse.py) · [Données de la comparaison](06-12-2026-co2/comparaison_2023.csv) · [Classement complet](06-12-2026-co2/classement_2023.csv) · [Historique](06-12-2026-co2/historique_1990_2023.csv)
