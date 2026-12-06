from pathlib import Path
import hashlib, io
import requests
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

OUT=Path(__file__).resolve().parent
YEAR=2023
START=1990
URLS=["https://owid-public.owid.io/data/co2/owid-co2-data.csv","https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"]
COLS=["country","iso_code","year","population","co2","co2_per_capita"]
NAMES={"China":"Chine","United States":"États-Unis","India":"Inde","Russia":"Russie","Japan":"Japon","Saudi Arabia":"Arabie saoudite","Bahrain":"Bahreïn","Kuwait":"Koweït","United Arab Emirates":"Émirats arabes unis","Trinidad and Tobago":"Trinité-et-Tobago","Australia":"Australie","New Caledonia":"Nouvelle-Calédonie","Singapore":"Singapour","Mongolia":"Mongolie","Palau":"Palaos","South Korea":"Corée du Sud","Germany":"Allemagne","Taiwan":"Taïwan","Turkmenistan":"Turkménistan"}
def fr(s): return NAMES.get(s,s)
def fmt(x,d=1): return f"{x:,.{d}f}".replace(","," ").replace(".",",")
def pct(x): return fmt(x,1)+" %"
def save(fig,name): 
    fig.savefig(OUT/name,dpi=160,bbox_inches="tight",facecolor="white")
    plt.close(fig)
for url in URLS:
    try:
        r=requests.get(url,timeout=100)
        r.raise_for_status()
        raw=r.content
        df=pd.read_csv(io.BytesIO(raw),usecols=COLS,low_memory=False)
        break
    except Exception as exc: print(url,exc)
else: raise RuntimeError("Téléchargement impossible")
national=df[df.iso_code.fillna("").str.fullmatch("[A-Z]{3}")].copy()
assert not national.duplicated(["iso_code","year"]).any()
year=national[national.year.eq(YEAR)].copy()
v=year[year[["population","co2","co2_per_capita"]].notna().all(axis=1)&year.population.gt(0)&year.co2.ge(0)&year.co2_per_capita.ge(0)].copy()
assert len(v)>100
v["rang_total"]=v.co2.rank(method="min",ascending=False).astype(int)
v["rang_habitant"]=v.co2_per_capita.rank(method="min",ascending=False).astype(int)
t=v.nlargest(5,"co2")
p=v.nlargest(5,"co2_per_capita")
s=pd.concat([t,p]).drop_duplicates("iso_code").copy()
s["nom"]=s.country.map(fr)
s["co2_gt"]=s.co2/1000
s=s.sort_values("nom")
world=df.loc[(df.country=="World")&df.year.eq(YEAR),"co2"].dropna().iloc[0]
s.to_csv(OUT/"comparaison_2023.csv",index=False)
v.sort_values("co2",ascending=False).to_csv(OUT/"classement_2023.csv",index=False)
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.titleweight":"bold"})
# Deux brouillons intentionnellement incomplets.
fig,axs=plt.subplots(1,2,figsize=(13,5.8))
for ax,col,title in zip(axs,["co2_gt","co2_per_capita"],["CO₂","CO₂ / habitant"]):
    ax.bar(s.nom,s[col],color=plt.cm.tab20.colors[:len(s)])
    ax.set_title(title);ax.tick_params(axis="x",rotation=65,labelsize=9)
fig.suptitle("Brouillons à critiquer — mêmes entités, 2023",weight="bold",fontsize=15)
fig.text(.01,.01,"Contre-exemples pédagogiques volontairement incomplets.",fontsize=10,color="#9b2226")
fig.tight_layout(rect=(0,.06,1,.93));save(fig,"01_brouillons.png")
# Deux graphiques améliorés, périmètre et période identiques.
fig,axs=plt.subplots(1,2,figsize=(15,6.6))
for ax,col,title,unit,dec in zip(axs,["co2_gt","co2_per_capita"],["A — Contribution totale annuelle","B — Émissions annuelles par habitant"],["Milliards de tonnes de CO₂ (Gt)","Tonnes de CO₂ par habitant (t/personne)"],[2,1]):
    d=s.sort_values(col)
    bars=ax.barh(d.nom,d[col],color=["#9a4c18" if c=="CHN" else "#246b87" for c in d.iso_code],height=.65)
    ax.bar_label(bars,labels=[fmt(x,dec) for x in d[col]],padding=4,fontsize=10)
    ax.set_xlim(0,d[col].max()*1.23);ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.set_xlabel(unit);ax.set_title(title,loc="left",fontsize=12,pad=12)
    ax.grid(axis="x",color="#e2e8f0",linewidth=.7);ax.set_axisbelow(True)
    ax.spines[["top","right","left"]].set_visible(False);ax.tick_params(axis="both",length=0)
fig.suptitle("Émissions territoriales de CO₂ en 2023 : deux indicateurs, deux classements",fontsize=16,weight="bold",y=.98)
fig.text(.01,.06,"Même sélection : union des cinq premiers par indicateur. Chine en orange dans les deux panneaux.",fontsize=10)
fig.text(.01,.025,"Source : Our World in Data / Global Carbon Budget. Hors changement d’usage des terres.",fontsize=9)
fig.tight_layout(rect=(0,.10,1,.94),w_pad=3);save(fig,"02_versions_ameliorees.png")
# Illustration de l'échelle : deux valeurs proches, strictement identiques dans les panneaux.
q=s[s.co2_per_capita.gt(0)].sort_values("co2_per_capita").reset_index(drop=True)
ratio,i=min((q.loc[i+1,"co2_per_capita"]/q.loc[i,"co2_per_capita"],i) for i in range(len(q)-1) if q.loc[i+1,"co2_per_capita"]>q.loc[i,"co2_per_capita"])
pair=q.iloc[i:i+2];lo,hi=pair.co2_per_capita.min(),pair.co2_per_capita.max()
cut=max(0,lo-(hi-lo)*.25)
fig,axs=plt.subplots(1,2,figsize=(11,5.3))
for ax,title,base in zip(axs,["A — Axe tronqué (à éviter)","B — Axe à zéro (corrigé)"],[cut,0]):
    bars=ax.bar(pair.nom,pair.co2_per_capita,color="#246b87",width=.52)
    ax.set_ylim(base,hi+(hi-base)*.25);ax.bar_label(bars,labels=[fmt(x,2) for x in pair.co2_per_capita],padding=4)
    ax.set_ylabel("t de CO₂ par habitant");ax.set_title(title,fontsize=12)
    ax.grid(axis="y",color="#e2e8f0");ax.set_axisbelow(True)
    ax.spines[["top","right"]].set_visible(False);ax.yaxis.set_major_locator(MaxNLocator(5))
fig.suptitle("Même donnée, impression visuelle différente — 2023",fontsize=15,weight="bold")
fig.text(.02,.015,"Source : OWID / Global Carbon Budget. Le panneau A est un contre-exemple.",fontsize=9)
fig.tight_layout(rect=(0,.07,1,.91));save(fig,"03_effet_echelle.png")
# Historique des cinq grands émetteurs de 2023.
codes=t.iso_code.tolist()
h=national[national.iso_code.isin(codes)&national.year.between(START,YEAR)&national.co2.notna()&national.co2.ge(0)].copy()
h["nom"]=h.country.map(fr);h.to_csv(OUT/"historique_1990_2023.csv",index=False)
fig,ax=plt.subplots(figsize=(11,6))
for code,color in zip(codes,["#9a4c18","#246b87","#16836e","#784c9c","#64748b"]):
    d=h[h.iso_code.eq(code)].sort_values("year")
    z=d.set_index("year").co2.reindex(range(START,YEAR+1))/1000
    ax.plot(z.index,z.values,label=d.nom.iloc[0],color=color,lw=2.2)
ax.set_ylim(bottom=0);ax.set_xlim(START,YEAR)
ax.set_ylabel("Milliards de tonnes de CO₂ (Gt)");ax.set_xlabel("Année")
ax.set_title("Évolution des cinq plus grands émetteurs de 2023, de 1990 à 2023",loc="left",fontsize=14)
ax.legend(frameon=False,loc="upper left",ncols=2);ax.grid(axis="y",color="#e2e8f0");ax.set_axisbelow(True)
ax.spines[["top","right"]].set_visible(False)
fig.text(.02,.015,"Source : OWID / Global Carbon Budget. Émissions territoriales, hors changement d’usage des terres.",fontsize=9)
fig.tight_layout(rect=(0,.06,1,1));save(fig,"04_evolution.png")
a,b=t.iloc[0],p.iloc[0]
china=v[v.iso_code.eq("CHN")].iloc[0];us=v[v.iso_code.eq("USA")].iloc[0];ind=v[v.iso_code.eq("IND")].iloc[0]
hist=h.pivot(index="iso_code",columns="year",values="co2")
old=hist[START].dropna().idxmax()
old_name=fr(h.loc[h.iso_code.eq(old),"country"].iloc[0])
report=f"""# Une même donnée, plusieurs interprétations : les émissions de CO₂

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

Le CSV contient {fmt(len(df),0)} lignes entité-année. Les agrégats (monde, continents, groupes de revenus) sont exclus du classement grâce aux codes ISO à trois lettres. Cette définition inclut certains territoires et ne prétend pas définir un ensemble d'États souverains. L'unicité des couples code-année est vérifiée. En 2023, {len(year)} entités correspondent au filtre ISO ; {len(v)} ont des valeurs exploitables pour les deux indicateurs et une population positive. Les {len(year)-len(v)} autres sont exclues de la comparaison, sans remplacer les valeurs manquantes par zéro.

Les cinq premiers de chaque classement sont retenus, puis réunis (soit {len(s)} entités distinctes). Cela garantit que les deux graphiques comparent exactement les mêmes entités. Le classement est calculé sur l'ensemble des entités éligibles, pas uniquement sur les barres affichées.

Relation : émissions par habitant = émissions totales (Mt) × 1 000 000 / population. Les valeurs par habitant fournies par OWID sont utilisées directement ; les totaux sont convertis en Gt (1 Gt = 1 000 Mt).

Fichier téléchargé : [{url}]({url}) ; SHA-256 : {hashlib.sha256(raw).hexdigest()}.

## 3. Deux premières visualisations : les limites du brouillon

![Deux graphiques initiaux à critiquer](01_brouillons.png)

Le premier graphique montre les émissions totales et le second les émissions par habitant. Les valeurs sont réelles, mais les titres sont vagues, les unités ne sont pas indiquées, les noms inclinés sont difficiles à lire, les couleurs ne portent pas de message et l'ordre alphabétique masque les classements. Un lecteur peut comparer directement des hauteurs exprimées dans des unités différentes ou croire que le plus grand émetteur total est aussi celui dont les habitants émettent le plus.

## 4. Versions améliorées et interprétation des deux graphiques

![Comparaison des émissions totales et par habitant](02_versions_ameliorees.png)

### Graphique A — Émissions totales

La {fr(a.country)} occupe le premier rang des entités éligibles avec {fmt(a.co2/1000,2)} Gt, soit {pct(100*a.co2/world)} des émissions mondiales de CO₂ indiquées par OWID pour 2023. Les États-Unis émettent {fmt(us.co2/1000,2)} Gt et l'Inde {fmt(ind.co2/1000,2)} Gt. Cet indicateur mesure le volume émis sur un territoire : les grandes populations et les activités économiques peuvent contribuer à des volumes élevés. Il est pertinent pour identifier où une réduction absolue importante peut se produire, mais ne mesure pas l'émission moyenne d'une personne.

### Graphique B — Émissions par habitant

Le {fr(b.country)} est en tête du classement par habitant avec {fmt(b.co2_per_capita,1)} t/personne. La Chine est au rang {int(china.rang_habitant)} et présente {fmt(china.co2_per_capita,1)} t/personne, contre {fmt(us.co2_per_capita,1)} pour les États-Unis et {fmt(ind.co2_per_capita,1)} pour l'Inde. Les États-Unis émettent ainsi davantage par habitant que la Chine, alors que leurs émissions totales sont plus faibles. Une petite population peut aussi présenter un total faible et une moyenne élevée. La normalisation modifie donc réellement la lecture des données.

Les deux graphiques répondent à des questions différentes : « où les volumes sont-ils les plus élevés ? » et « quelles sont les émissions moyennes rapportées à la population ? ». Une moyenne nationale n'est pas l'empreinte personnelle de chaque habitant.

| Entité | CO₂ total (Gt) | CO₂ par habitant (t) | Rang total | Rang par habitant |
|---|---:|---:|---:|---:|
"""
for _,r in s.sort_values("co2",ascending=False).iterrows():
    report+=f"| {r.nom} | {fmt(r.co2_gt,2)} | {fmt(r.co2_per_capita,1)} | {int(r.rang_total)} | {int(r.rang_habitant)} |\n"
report+=f"""
## 5. Influence des échelles : une démonstration contrôlée

![Comparaison des axes tronqué et à zéro](03_effet_echelle.png)

Les deux panneaux utilisent exactement les mêmes valeurs : {pair.nom.iloc[0]} ({fmt(lo,2)} t/personne) et {pair.nom.iloc[1]} ({fmt(hi,2)} t/personne). L'écart réel est de {pct((ratio-1)*100)}. À gauche, l'axe commence à {fmt(cut,2)} : la différence paraît disproportionnée parce qu'une partie des barres est masquée. À droite, la base à zéro restitue la comparaison des longueurs. Le changement d'échelle n'a modifié aucune donnée, seulement la perception. Le panneau tronqué est volontairement signalé comme un contre-exemple.

## 6. Influence de la période : de 1990 à 2023

![Évolution historique des cinq grands émetteurs](04_evolution.png)

La comparaison ne porte pas sur un classement rétrospectif exhaustif : elle suit les cinq entités les plus émettrices en 2023. Le classement change entre 1990 ({old_name} en tête) et 2023 ({fr(a.country)} en tête). Les courbes montrent l'évolution des volumes annuels plutôt qu'une photographie isolée.

| Entité | 1990 (Gt) | 2023 (Gt) | Variation 1990–2023 |
|---|---:|---:|---:|
"""
for code in codes:
    x,y=hist.loc[code,START],hist.loc[code,YEAR]
    name=fr(h.loc[h.iso_code.eq(code),"country"].iloc[0])
    report+=f"| {name} | {fmt(x/1000,2) if pd.notna(x) else 'ND'} | {fmt(y/1000,2) if pd.notna(y) else 'ND'} | {pct((y/x-1)*100) if pd.notna(x) and x>0 and pd.notna(y) else 'ND'} |\n"
report+="""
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
python 18-12-2026-co2/analyse.py
~~~

[Code Python](analyse.py) · [Données de la comparaison](comparaison_2023.csv) · [Classement complet](classement_2023.csv) · [Historique](historique_1990_2023.csv)
"""
(OUT/"18-12-2026-el-janati-mondir.md").write_text(report,encoding="utf-8")
print("Rapport généré :",len(v),"entités éligibles,",len(s),"sélectionnées.")
