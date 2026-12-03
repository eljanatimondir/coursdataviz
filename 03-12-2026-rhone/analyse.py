from pathlib import Path
import io
import hashlib
import requests
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, FuncFormatter
from math import cos, radians
import folium
from folium.plugins import FastMarkerCluster

OUT = Path(__file__).resolve().parent
URL = "https://www.data.gouv.fr/api/1/datasets/r/104dbb32-704f-4e99-a71e-43563cb604f2"
MOIS = ["Janv.", "Févr.", "Mars", "Avr.", "Mai", "Juin", "Juil.", "Août", "Sept.", "Oct.", "Nov.", "Déc."]
LUM = {1:"Plein jour", 2:"Crépuscule ou aube", 3:"Nuit sans éclairage public", 4:"Nuit, éclairage éteint", 5:"Nuit, éclairage allumé"}
def fmt(x):
    return f"{x:,.0f}".replace(",", " ")
def pct(x, n):
    return f"{100*x/n:.1f}".replace(".", ",") + " %"
def save(fig, path):
    fig.savefig(OUT / path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
def style(ax, axis):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.grid(axis=axis, color="#e2e8f0", linewidth=.7)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
def footer(fig):
    fig.text(.01, .01, "Source : BAAC 2023 • ONISR / Ministère de l’Intérieur • Département 69", fontsize=8, color="#475569")

response = requests.get(URL, timeout=90)
response.raise_for_status()
raw = response.content
df = pd.read_csv(io.BytesIO(raw), sep=";", dtype=str, encoding="utf-8-sig")
df.columns = df.columns.str.strip()
required = {"Num_Acc","dep","an","mois","jour","lat","long","lum"}
assert required <= set(df), df.columns.tolist()
national = len(df)
region = df[df.dep.str.strip().str.lstrip("0").eq("69") & df.an.str.strip().eq("2023")].copy()
before = len(region)
assert before > 0
region = region[region.Num_Acc.notna() & region.Num_Acc.str.strip().ne("")].drop_duplicates("Num_Acc").copy()
n = len(region)
assert n > 0
for col in ["lat","long"]:
    region[col] = pd.to_numeric(region[col].str.replace(",", ".", regex=False), errors="coerce")
geo = region[region.lat.between(45.35,46.45) & region.long.between(4.0,5.4)].copy()
assert len(geo) > 0
dates = pd.to_datetime(pd.DataFrame({"year":pd.to_numeric(region.an,errors="coerce"),"month":pd.to_numeric(region.mois,errors="coerce"),"day":pd.to_numeric(region.jour,errors="coerce")}), errors="coerce")
monthly = dates.dt.month.value_counts().reindex(range(1,13),fill_value=0).sort_index()
lights = pd.to_numeric(region.lum,errors="coerce").map(LUM).fillna("Non renseigné").value_counts()
region.assign(date=dates.dt.strftime("%Y-%m-%d"),luminosite=pd.to_numeric(region.lum,errors="coerce").map(LUM).fillna("Non renseigné"))[["Num_Acc","dep","date","lat","long","luminosite"]].to_csv(OUT/"accidents_nettoyes.csv",index=False)
pd.DataFrame({"mois":MOIS,"effectif":monthly.values}).to_csv(OUT/"par_mois.csv",index=False)
lights.rename_axis("luminosite").rename("effectif").to_csv(OUT/"par_luminosite.csv")

plt.rcParams.update({"font.size":11,"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(8,8),layout="constrained")
outline=False
try:
    b=requests.get("https://geo.api.gouv.fr/departements/69?format=geojson&geometry=contour",timeout=20)
    b.raise_for_status()
    obj=b.json()
    geom=obj.get("geometry",obj)
    polys=geom["coordinates"]
    if geom["type"]=="Polygon": polys=[polys]
    for poly in polys:
        for ring in poly:
            xx,yy=zip(*[(p[0],p[1]) for p in ring])
            ax.plot(xx,yy,color="#64748b",lw=.8,zorder=1)
    outline=True
except Exception as exc:
    print("Contour non disponible :",exc)
h=ax.hexbin(geo.long,geo.lat,gridsize=45,mincnt=1,bins="log",cmap="viridis",linewidths=0,zorder=2)
ax.scatter([4.8357],[45.7640],marker="+",s=65,color="#e11d48",zorder=3)
ax.annotate("Lyon",(4.8357,45.7640),xytext=(8,8),textcoords="offset points",color="#9f1239",weight="bold",zorder=4)
ax.set_aspect(1/cos(radians(45.8)))
ax.set_xlabel("Longitude (°)");ax.set_ylabel("Latitude (°)")
ax.set_title("Où se concentrent les accidents corporels ?\nRhône (69), 2023",loc="left",weight="bold")
cb=fig.colorbar(h,ax=ax,shrink=.72,pad=.03)
cb.set_label("Accidents par cellule (échelle logarithmique)")
fig.text(.01,.01,"Source : BAAC 2023 | GPS exploitables : "+fmt(len(geo)),fontsize=8)
save(fig,"carte.png")
m=folium.Map(location=[45.85,4.7],zoom_start=9,tiles="CartoDB positron")
FastMarkerCluster(geo[["lat","long"]].values.tolist(),name="Accidents (regroupés)").add_to(m)
m.fit_bounds([[geo.lat.min(),geo.long.min()],[geo.lat.max(),geo.long.max()]])
folium.LayerControl().add_to(m)
m.save(str(OUT/"carte_interactive.html"))

fig,ax=plt.subplots(figsize=(10,5))
bars=ax.bar(MOIS,monthly.values,color="#21618c",width=.72)
ax.bar_label(bars,labels=[fmt(x) for x in monthly],padding=4,fontsize=9)
ax.set_ylim(0,monthly.max()*1.20)
ax.yaxis.set_major_locator(MaxNLocator(integer=True,nbins=5))
ax.set_ylabel("Nombre d’accidents")
ax.set_title("Accidents corporels par mois | Rhône, 2023",loc="left",weight="bold")
style(ax,"y");footer(fig);fig.tight_layout(rect=(0,.06,1,1))
save(fig,"mois.png")

fig,ax=plt.subplots(figsize=(10,4.8))
bars=ax.barh(lights.index,lights.values,color="#21618c",height=.62)
ax.invert_yaxis()
ax.bar_label(bars,labels=[fmt(x)+" ("+pct(x,n)+")" for x in lights],padding=5,fontsize=10)
ax.set_xlim(0,lights.max()*1.30)
ax.xaxis.set_major_locator(MaxNLocator(integer=True,nbins=5))
ax.set_xlabel("Nombre d’accidents")
ax.set_title("Accidents selon la luminosité | Rhône, 2023",loc="left",weight="bold")
style(ax,"x");footer(fig);fig.tight_layout(rect=(0,.06,1,1))
save(fig,"luminosite.png")

# Densest cell determined from the rendered aggregation, not a visual guess.
counts=h.get_array()
xy=h.get_offsets()
imax=int(counts.argmax())
peak=int(counts[imax])
lon,lat=xy[imax]
peak_month=int(monthly.idxmax()); low_month=int(monthly.idxmin())
report=(OUT/"base.md").read_text(encoding="utf-8")
report+=f"""
### Résultats du nettoyage

| Contrôle | Effectif |
|---|---:|
| Lignes nationales du CSV | {fmt(national)} |
| Lignes du Rhône en 2023 avant dédoublonnage | {fmt(before)} |
| Accidents uniques conservés | {fmt(n)} |
| Coordonnées GPS exploitables | {fmt(len(geo))} |
| Coordonnées exclues de la carte | {fmt(n-len(geo))} |
| Dates non valides | {fmt(dates.isna().sum())} |
| Luminosité non renseignée | {fmt(lights.get("Non renseigné",0))} |

Le fichier officiel a été téléchargé et contrôlé par le script. Empreinte SHA-256 : `{hashlib.sha256(raw).hexdigest()}`.

### Visualisation 1 — Répartition spatiale

![Carte hexagonale des accidents du Rhône](carte.png)

Une cellule plus claire correspond à un effectif plus élevé. La cellule la plus chargée contient {fmt(peak)} accidents (centre approximatif : {lat:.3f}° N, {lon:.3f}° E). La carte permet de repérer les concentrations sans empiler les points. {"Le contour départemental provient de l’API Géo de l’État." if outline else "Le contour départemental n’a pas pu être téléchargé ; Lyon et les axes géographiques servent de repères."} L'échelle logarithmique rend visibles les cellules peu peuplées. Ce sont des comptes par cellule, pas des taux de risque.

[Carte interactive à télécharger et ouvrir dans un navigateur](carte_interactive.html).

### Visualisation 2 — Comparaison mensuelle

![Effectifs mensuels](mois.png)

| Mois | Accidents |
|---|---:|
"""
for i,value in monthly.items():
    report+=f"| {MOIS[i-1]} | {fmt(value)} |\n"
report+=f"""
Le mois le plus représenté est {MOIS[peak_month-1]} ({fmt(monthly.max())} accidents), contre {fmt(monthly.min())} en {MOIS[low_month-1]}, le minimum observé. Il s'agit d'une comparaison de volumes mensuels ; les différences de durée des mois, de trafic et de météo ne sont pas contrôlées.

### Visualisation 3 — Comparaison selon la luminosité

![Effectifs selon la luminosité](luminosite.png)

| Luminosité | Accidents | Part |
|---|---:|---:|
"""
for label,value in lights.items():
    report+=f"| {label} | {fmt(value)} | {pct(value,n)} |\n"
report+=f"""
La modalité la plus fréquente est « {lights.index[0]} » ({fmt(lights.iloc[0])}, soit {pct(lights.iloc[0],n)}). Ce résultat décrit la distribution des accidents, pas la dangerosité de cette condition : il faudrait connaître les distances parcourues sous chaque condition.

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

Les {fmt(n)} accidents recensés sur le territoire étudié montrent que la distribution spatiale, temporelle et lumineuse peut être décrite par des visuels complémentaires. Le nombre d'accidents ne mesure pas directement le risque : un secteur traversé par davantage de véhicules peut avoir plus d'accidents sans être intrinsèquement plus dangereux. Les données GPS manquantes ou aberrantes sont exclues uniquement de la carte ; les accidents non déclarés ne sont pas couverts par cette analyse.

### Reproduire le travail

```bash
pip install pandas matplotlib requests folium
python 03-12-2026-rhone/analyse.py
```

[Script Python](analyse.py) · [Données nettoyées](accidents_nettoyes.csv) · [Effectifs mensuels](par_mois.csv) · [Effectifs par luminosité](par_luminosite.csv)
"""
(OUT/"README.md").write_text(report,encoding="utf-8")
print("Rapport généré :",n,"accidents,",len(geo),"GPS exploitables.")
