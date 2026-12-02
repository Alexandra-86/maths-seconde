T1 = r"""<table><tr><th></th><th>Sport</th><th>Pas de sport</th><th>Total</th></tr>
<tr><th>Seconde</th><td>45</td><td>75</td><td>120</td></tr><tr><th>Première</th><td>35</td><td>45</td><td>80</td></tr>
<tr><th>Total</th><td>80</td><td>120</td><td>200</td></tr></table>"""
T2 = r"""<table><tr><th></th><th>Demi-pension</th><th>Externe</th><th>Total</th></tr>
<tr><th>Filles</th><td>90</td><td>30</td><td>120</td></tr><tr><th>Garçons</th><td>60</td><td>70</td><td>130</td></tr>
<tr><th>Total</th><td>150</td><td>100</td><td>250</td></tr></table>"""
TB = r"""<table><tr><th></th><th>Bus</th><th>Vélo</th><th>À pied</th><th>Total</th></tr>
<tr><th>Seconde</th><td>88</td><td></td><td>40</td><td>160</td></tr><tr><th>Cycle terminal</th><td></td><td>58</td><td></td><td></td></tr>
<tr><th>Total</th><td>210</td><td></td><td>100</td><td>400</td></tr></table>"""
TBC = r"""<table><tr><th></th><th>Bus</th><th>Vélo</th><th>À pied</th><th>Total</th></tr>
<tr><th>Seconde</th><td>88</td><td><b>32</b></td><td>40</td><td>160</td></tr><tr><th>Cycle terminal</th><td><b>122</b></td><td>58</td><td><b>60</b></td><td><b>240</b></td></tr>
<tr><th>Total</th><td>210</td><td><b>90</b></td><td>100</td><td>400</td></tr></table>"""

CH = dict(
id="croise", part="stats",
title="Tableaux croisés : deux variables qualitatives",
sub="Tableau croisé d’effectifs · fréquences marginales · fréquences conditionnelles",
objectifs=[
 "Lire et compléter un tableau croisé d’effectifs (avec les totaux).",
 "Calculer des fréquences marginales et des fréquences conditionnelles.",
 "Bien distinguer « la fréquence de A parmi B » et « la fréquence de B parmi A ».",
 "Compléter un tableau croisé à partir de fréquences conditionnelles.",
 "Lire un programme Python qui filtre des individus (avec ET, OU, NON) ou construit un tableau croisé.",
],
fiche=r"""
<h3>1. Tableau croisé d’effectifs</h3>
<p>On étudie <b>deux caractères qualitatifs</b> sur une même population. Chaque case donne le nombre d’individus qui ont à la fois les deux modalités. Exemple : 200 élèves, selon le niveau et la pratique d’un sport.</p>""" + T1 + r"""
<p>La dernière ligne et la dernière colonne (les <b>marges</b>) donnent les totaux.</p>

<h3>2. Fréquences marginales</h3>
<div class="box def"><b>Définition</b>Une <b>fréquence marginale</b> se calcule avec un total de la marge, divisé par l’effectif total.<br>Exemple : fréquence des sportifs : $\frac{80}{200}=0{,}4=40\,\%$.</div>

<h3>3. Fréquences conditionnelles</h3>
<div class="box def"><b>Définition</b>La <b>fréquence conditionnelle</b> de $B$ <b>parmi</b> $A$ est $\dfrac{\text{effectif de }A\text{ et }B}{\text{effectif de }A}$ : on se restreint à la sous-population $A$.</div>
<div class="box ex"><b>Exemples</b>
<ul><li>Fréquence des sportifs <b>parmi les Secondes</b> : $\frac{45}{120}=37{,}5\,\%$ (on divise par le total des Secondes).</li>
<li>Fréquence des Secondes <b>parmi les sportifs</b> : $\frac{45}{80}=56{,}25\,\%$ (on divise par le total des sportifs).</li></ul></div>
<div class="box retenir"><b>À retenir</b>Le mot « <b>parmi</b> » (ou « chez les ») indique la sous-population par laquelle on divise. « Parmi les Secondes » et « parmi les sportifs » ne donnent pas le même résultat !</div>

<h3>4. Avec Python</h3>
<p>Les données sont souvent dans deux listes : la case <code>i</code> de chaque liste correspond au même individu.</p>
<pre><code>niveau = ["2nde", "1re", "2nde", "2nde", "1re"]
sport  = ["oui",  "oui", "non",  "oui",  "non"]
n = 0
for i in range(len(niveau)):
    if niveau[i] == "2nde" and sport[i] == "oui":
        n = n + 1
print(n)   # nombre de Secondes sportifs : 2</code></pre>
<p><code>and</code> : les deux conditions ; <code>or</code> : au moins une ; <code>not</code> : le contraire.</p>
""",
pieges=[
 r"« Fréquence des filles parmi les externes » ≠ « fréquence des externes parmi les filles » : on ne divise pas par le même total.",
 r"Une fréquence marginale se divise par l’effectif <b>total</b> ; une fréquence conditionnelle par l’effectif de la <b>sous-population</b>.",
 r"Pour comparer deux groupes, on compare des <b>fréquences</b>, pas des effectifs : 58 cyclistes sur 240 n’est pas « plus » que 32 sur 160 en proportion… à vérifier par le calcul !",
],
methodes=[
dict(t="Compléter un tableau croisé", html=r"""
<p>Chaque ligne et chaque colonne doit vérifier « somme des cases = total ». On commence par les lignes ou colonnes où il ne manque qu’une case.</p>
<div class="box ex"><b>Exemple</b>Si la ligne Seconde contient 45, ?, 120 : la case manquante vaut $120-45=75$.</div>
"""),
dict(t="Calculer une fréquence conditionnelle", html=r"""
<div class="step"><span>1</span><div>Repère le mot « parmi » : il donne la sous-population (le dénominateur).</div></div>
<div class="step"><span>2</span><div>Lis l’effectif de la case qui croise les deux modalités (le numérateur).</div></div>
<div class="step"><span>3</span><div>Divise, et donne le résultat en pourcentage si demandé.</div></div>
<p>Avec le tableau ci-dessous : fréquence des demi-pensionnaires parmi les filles : $\frac{90}{120}=75\,\%$ ; fréquence des filles parmi les demi-pensionnaires : $\frac{90}{150}=60\,\%$.</p>""" + T2 + r"""
"""),
dict(t="Compléter un tableau avec des pourcentages", html=r"""
<div class="box ex"><b>Exemple</b>300 élèves dont 180 filles. 40 % des filles et 50 % des garçons font du sport.
<ul><li>Filles sportives : $0{,}4\times180=72$ ; garçons : $300-180=120$, sportifs : $0{,}5\times120=60$.</li>
<li>Total des sportifs : $72+60=132$. On complète le reste par soustraction.</li></ul></div>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"Combien y a-t-il de garçons externes ?"+T2,a=70,sol=r"Case « Garçons » × « Externe » : 70."),
dict(lvl=1,type="num",q=r"Quelle est la fréquence marginale des externes (en %) ?"+T2,a=40,unit="%",sol=r"$\frac{100}{250}=40\,\%$."),
dict(lvl=1,type="num",q=r"Quelle est la fréquence des demi-pensionnaires parmi les filles (en %) ?"+T2,a=75,unit="%",sol=r"$\frac{90}{120}=75\,\%$."),
dict(lvl=2,type="num",q=r"Quelle est la fréquence des filles parmi les demi-pensionnaires (en %) ?"+T2,a=60,unit="%",sol=r"$\frac{90}{150}=60\,\%$ (on divise par le total des demi-pensionnaires)."),
dict(lvl=2,type="qcm",q=r"Parmi les garçons, la proportion d’externes est :"+T2,opts=[r"$\frac{70}{130}\approx53{,}8\,\%$",r"$\frac{70}{250}=28\,\%$",r"$\frac{70}{100}=70\,\%$",r"$\frac{130}{250}=52\,\%$"],a=0,sol=r"« Parmi les garçons » : on divise par 130."),
dict(lvl=2,type="num",q=r"Un lycée a 300 élèves dont 180 filles. 40 % des filles et 50 % des garçons font du sport. Combien d’élèves font du sport ?",a=132,sol=r"$0{,}4\times180+0{,}5\times120=72+60=132$."),
dict(lvl=2,type="vf",q=r"Avec le tableau ci-dessous, la fréquence des filles parmi les demi-pensionnaires est égale à la fréquence des demi-pensionnaires parmi les filles."+T2,a=False,sol=r"$\frac{90}{150}=60\,\%$ et $\frac{90}{120}=75\,\%$ : différentes."),
dict(lvl=3,type="num",q=r"""Qu’affiche ce programme ?<pre><code>sexe  = ["F", "G", "F", "F", "G", "G"]
sport = ["oui", "oui", "non", "oui", "non", "oui"]
n = 0
for i in range(len(sexe)):
    if sexe[i] == "G" or sport[i] == "oui":
        n = n + 1
print(n)</code></pre>""",a=5,sol=r"On compte les individus garçons <b>ou</b> sportifs : indices 0 (F, oui), 1 (G), 3 (F, oui), 4 (G), 5 (G) → 5. Seul l’individu 2 (F, non) n’est pas compté."),
dict(lvl=3,type="open",q=r"Un lycée de 500 élèves : 40 % sont en Seconde ; 30 % des Secondes sont internes ; il y a 65 internes dans les autres niveaux. Construis et complète le tableau croisé (Seconde / Autres × Interne / Externe).",sol=r"<table><tr><th></th><th>Interne</th><th>Externe</th><th>Total</th></tr><tr><th>Seconde</th><td>60</td><td>140</td><td>200</td></tr><tr><th>Autres</th><td>65</td><td>235</td><td>300</td></tr><tr><th>Total</th><td>125</td><td>375</td><td>500</td></tr></table>Seconde : $0{,}4\times500=200$ ; internes de Seconde : $0{,}3\times200=60$ ; le reste par différences."),
],
bilan=dict(titre="Devoir bilan — Tableaux croisés",duree=45,calc=True,exos=[
dict(intro=r"<p>On a interrogé 400 lycéens sur leur moyen de transport principal. Tableau incomplet :</p>"+TB,qs=[
 dict(q=r"Recopie et complète le tableau.",pts=3,sol=TBC),
 dict(q=r"Calcule la fréquence marginale des élèves qui prennent le bus.",pts=1.5,sol=r"$\frac{210}{400}=52{,}5\,\%$."),
 dict(q=r"Calcule la fréquence des cyclistes parmi les élèves de Seconde.",pts=1.5,sol=r"$\frac{32}{160}=20\,\%$."),
 dict(q=r"Calcule la fréquence des élèves de Seconde parmi les cyclistes (arrondie à 0,1 %).",pts=2,sol=r"$\frac{32}{90}\approx35{,}6\,\%$."),
]),
dict(intro=r"<p>On reprend le tableau complété.</p>",qs=[
 dict(q=r"Les élèves du cycle terminal viennent-ils plus souvent à vélo que ceux de Seconde ? Justifie avec des fréquences.",pts=2,sol=r"Seconde : 20 % ; cycle terminal : $\frac{58}{240}\approx24{,}2\,\%$. Oui, un peu plus souvent."),
 dict(q=r"Compare la part des élèves qui viennent à pied dans les deux groupes.",pts=2,sol=r"Seconde : $\frac{40}{160}=25\,\%$ ; cycle terminal : $\frac{60}{240}=25\,\%$. Identiques."),
 dict(q=r"Pourquoi ne peut-on pas comparer directement les effectifs 40 et 60 ?",pts=2,sol=r"Les deux groupes n’ont pas la même taille (160 et 240) : il faut comparer des proportions, pas des effectifs."),
]),
dict(intro=r"<p>Un club de 250 membres : 40 % sont mineurs. 70 % des mineurs et 30 % des majeurs font de la compétition, les autres du loisir.</p>",qs=[
 dict(q=r"Construis le tableau croisé (Mineur / Majeur × Compétition / Loisir) avec les totaux.",pts=3,sol=r"<table><tr><th></th><th>Compétition</th><th>Loisir</th><th>Total</th></tr><tr><th>Mineurs</th><td>70</td><td>30</td><td>100</td></tr><tr><th>Majeurs</th><td>45</td><td>105</td><td>150</td></tr><tr><th>Total</th><td>115</td><td>135</td><td>250</td></tr></table>"),
 dict(q=r"Quelle est la fréquence des mineurs parmi les compétiteurs (au dixième de %) ?",pts=1.5,sol=r"$\frac{70}{115}\approx60{,}9\,\%$."),
 dict(q=r"""Les données du club sont dans deux listes <code>age</code> et <code>pratique</code>. Que compte ce programme ?<pre><code>n = 0
for i in range(len(age)):
    if age[i] == "mineur" and not pratique[i] == "compet":
        n = n + 1</code></pre>""",pts=1.5,sol=r"Il compte les mineurs qui ne font <b>pas</b> de compétition, donc les mineurs en loisir : 30."),
]),
]),
)
