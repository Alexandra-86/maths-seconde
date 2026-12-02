HIST = r"""<svg viewBox="0 0 400 230" role="img" aria-label="Histogramme : [0;5[ effectif 3, [5;10[ effectif 8, [10;15[ effectif 12, [15;20[ effectif 7" style="width:100%;max-width:420px;display:block;margin:8px auto" font-family="Lexend,sans-serif">
<g fill="var(--hl)" stroke="var(--amber)" stroke-width="2"><rect x="40" y="170" width="80" height="30"/><rect x="120" y="120" width="80" height="80"/><rect x="200" y="80" width="80" height="120"/><rect x="280" y="130" width="80" height="70"/></g>
<line x1="30" y1="200" x2="380" y2="200" stroke="var(--ink)"/><g font-size="15" fill="var(--ink)" text-anchor="middle"><text x="40" y="220">0</text><text x="120" y="220">5</text><text x="200" y="220">10</text><text x="280" y="220">15</text><text x="360" y="220">20</text>
<text x="80" y="162">3</text><text x="160" y="112">8</text><text x="240" y="72">12</text><text x="320" y="122">7</text></g></svg>"""
BX1 = r"""<div class="bx" data-r="0,20" data-b="Série A:4,8,11,14,19|Série B:6,9,10,12,15"></div>"""
BXB = r"""<div class="bx" data-r="0,20" data-b="2nde A:4,9,12,14,18|2nde B:7,10,11,12,16"></div>"""

CH = dict(
id="stats", part="stats",
title="Statistiques descriptives",
sub="Moyenne · médiane et quartiles · écart type · boîtes à moustaches · séries regroupées en classes",
objectifs=[
 "Calculer une moyenne (simple ou pondérée) ; utiliser la linéarité de la moyenne.",
 "Déterminer médiane, quartiles, écart interquartile ; construire et lire une boîte à moustaches.",
 "Interpréter l’écart type comme mesure de dispersion (calcul à la calculatrice).",
 "Comparer deux séries avec (moyenne, écart type) ou (médiane, écart interquartile).",
 "Connaître l’effet de l’ajout ou de la suppression d’une valeur sur la moyenne et la médiane.",
 "Pour une série en classes : histogramme, moyenne avec les centres, classe médiane, estimation de la médiane.",
 "Lire une fonction Python qui calcule une moyenne ou un écart type.",
],
fiche=r"""
<h3>1. Vocabulaire</h3>
<p>On étudie une <b>population</b> formée d’<b>individus</b>, selon un <b>caractère</b> (ou variable) <b>quantitatif</b> (un nombre : taille, note…) ou <b>qualitatif</b> (couleur, sport…). L’<b>effectif</b> d’une valeur est le nombre d’individus qui l’ont ; sa <b>fréquence</b> est $\frac{\text{effectif}}{\text{effectif total}}$.</p>

<h3>2. Moyenne</h3>
<div class="box def"><b>Définition</b>Pour des valeurs $x_1,\dots,x_p$ d’effectifs $n_1,\dots,n_p$ (effectif total $N$) :
$$\bar x=\frac{n_1x_1+n_2x_2+\dots+n_px_p}{N}$$</div>
<div class="box prop"><b>Linéarité</b>Si on transforme chaque valeur par $y=ax+b$, alors $\bar y=a\bar x+b$.<br>Exemple : si on ajoute 1,5 point à chaque note, la moyenne augmente de 1,5.</div>

<h3>3. Médiane et quartiles</h3>
<div class="box def"><b>Définitions</b> (série rangée dans l’ordre croissant, effectif $N$)
<ul><li><b>Médiane</b> $Me$ : la valeur qui partage la série en deux moitiés. Si $N$ est impair, c’est la valeur de rang $\frac{N+1}{2}$ ; si $N$ est pair, la moyenne des valeurs de rangs $\frac N2$ et $\frac N2+1$.</li>
<li><b>Premier quartile</b> $Q_1$ : la plus petite valeur telle qu’au moins 25 % des valeurs lui sont inférieures ou égales (rang : $\frac N4$ arrondi à l’entier supérieur).</li>
<li><b>Troisième quartile</b> $Q_3$ : idem avec 75 % (rang : $\frac{3N}{4}$ arrondi à l’entier supérieur).</li>
<li><b>Écart interquartile</b> : $Q_3-Q_1$.</li></ul></div>
<div class="box ex"><b>Boîtes à moustaches</b>Les moustaches vont du minimum au maximum, la boîte de $Q_1$ à $Q_3$, avec un trait à la médiane.""" + BX1 + r"""
La série B a une médiane plus faible (10 contre 11) mais elle est plus <b>homogène</b> : écart interquartile 3 contre 6.</div>

<h3>4. Écart type</h3>
<div class="box def"><b>Définition</b>L’<b>écart type</b> $s$ mesure la dispersion des valeurs autour de la moyenne :
$$s=\sqrt{\frac{n_1(x_1-\bar x)^2+\dots+n_p(x_p-\bar x)^2}{N}}$$
On le calcule à la calculatrice (souvent noté $\sigma x$). Plus $s$ est grand, plus les valeurs sont dispersées.</div>
<p>Pour beaucoup de séries « en cloche », environ 95 % des valeurs sont dans l’intervalle $[\bar x-2s\,;\bar x+2s]$.</p>
<pre><code>from math import sqrt
def indicateurs(L):
    n = len(L)
    m = sum(L) / n
    s = sqrt(sum((x - m)**2 for x in L) / n)
    dedans = 0
    for x in L:
        if m - 2*s &lt;= x &lt;= m + 2*s:
            dedans = dedans + 1
    return m, s, dedans / n</code></pre>

<h3>5. Comparer des séries</h3>
<div class="box retenir"><b>À retenir</b>On compare deux séries avec un indicateur de <b>position</b> et un indicateur de <b>dispersion</b> : (moyenne ; écart type) ou (médiane ; écart interquartile). La médiane est peu sensible aux valeurs extrêmes, la moyenne beaucoup.</div>

<h3>6. Séries regroupées en classes</h3>
<p>Quand les valeurs sont regroupées en classes de même amplitude, on les représente par un <b>histogramme</b>. Exemple (notes de 30 élèves) :</p>""" + HIST + r"""
<ul><li><b>Moyenne</b> : on remplace chaque classe par son <b>centre</b> : $\bar x=\frac{2{,}5\times3+7{,}5\times8+12{,}5\times12+17{,}5\times7}{30}=\frac{340}{30}\approx11{,}33$.</li>
<li><b>Classe médiane</b> : effectifs cumulés $3\,;11\,;23\,;30$. La 15ᵉ valeur est dans $[10\,;15[$.</li>
<li><b>Estimation de la médiane</b> (si les valeurs sont réparties uniformément dans la classe) : il faut avancer de $15-11=4$ valeurs sur les 12 de la classe : $Me\approx10+\frac{4}{12}\times5\approx11{,}67$.</li></ul>
""",
pieges=[
 r"Pour la médiane, on <b>range d’abord</b> les valeurs dans l’ordre croissant.",
 r"Dans une moyenne pondérée, on divise par l’<b>effectif total</b> (somme des effectifs), pas par le nombre de valeurs différentes.",
 r"Une valeur extrême (très grande ou très petite) change beaucoup la moyenne mais peu, ou pas, la médiane.",
 r"Le quartile $Q_1$ n’est pas « la médiane de la première moitié » en Seconde : on utilise le rang $\frac N4$ arrondi à l’entier supérieur.",
],
methodes=[
dict(t="Calculer une moyenne pondérée", html=r"""
<table><tr><th>Note</th><td>8</td><td>12</td><td>15</td></tr><tr><th>Effectif</th><td>3</td><td>5</td><td>2</td></tr></table>
<p>$\bar x=\dfrac{8\times3+12\times5+15\times2}{3+5+2}=\dfrac{24+60+30}{10}=11{,}4$.</p>
"""),
dict(t="Trouver médiane et quartiles", html=r"""
<p>Série rangée ($N=11$) : $2\,;4\,;5\,;7\,;8\,;10\,;11\,;13\,;15\,;18\,;20$.</p>
<div class="step"><span>1</span><div>Médiane : rang $\frac{11+1}{2}=6$ → $Me=10$.</div></div>
<div class="step"><span>2</span><div>$Q_1$ : $\frac{11}{4}=2{,}75$ → rang 3 → $Q_1=5$.</div></div>
<div class="step"><span>3</span><div>$Q_3$ : $\frac{3\times11}{4}=8{,}25$ → rang 9 → $Q_3=15$. Écart interquartile : $15-5=10$.</div></div>
"""),
dict(t="Interpréter l’écart type", html=r"""
<p>Deux élèves ont 10 de moyenne. Écart type de Léa : 1,2 ; de Tom : 4,5. Les notes de Léa sont <b>régulières</b>, proches de 10 ; celles de Tom sont très <b>dispersées</b> (des notes très bonnes et très mauvaises).</p>
"""),
dict(t="Comparer deux séries avec des boîtes à moustaches", html=r"""
<div class="step"><span>1</span><div>Compare les médianes (position).</div></div>
<div class="step"><span>2</span><div>Compare les écarts interquartiles et les étendues (dispersion).</div></div>
<div class="step"><span>3</span><div>Fais des phrases avec les pourcentages : « au moins 50 % des élèves ont au moins… », « au moins 75 % ont au plus $Q_3$ »…</div></div>
"""),
dict(t="Effet de l’ajout d’une valeur", html=r"""
<p>La moyenne de 5 notes est 10 (somme 50). On ajoute une note de 16 : nouvelle moyenne $\frac{50+16}{6}=11$.</p>
<p>Pour la médiane, on recommence le rangement : elle ne bouge souvent que légèrement.</p>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"Calcule la moyenne de : $12\,;15\,;9\,;14$.",a=12.5,sol=r"$\frac{12+15+9+14}{4}=\frac{50}{4}=12{,}5$."),
dict(lvl=1,type="num",q=r"Donne la médiane de : $3\,;8\,;5\,;12\,;7$.",a=7,sol=r"Rangée : $3\,;5\,;7\,;8\,;12$. Valeur du milieu (rang 3) : 7."),
dict(lvl=1,type="num",q=r"Donne la médiane de : $4\,;9\,;2\,;10\,;6\,;7$.",a=6.5,sol=r"Rangée : $2\,;4\,;6\,;7\,;9\,;10$. Effectif pair : $\frac{6+7}{2}=6{,}5$."),
dict(lvl=2,type="num",q=r"Trois élèves ont 8, cinq ont 12, deux ont 15. Calcule la moyenne.",a=11.4,sol=r"$\frac{24+60+30}{10}=11{,}4$."),
dict(lvl=2,type="num",q=r"Série rangée : $2\,;4\,;5\,;7\,;8\,;10\,;11\,;13\,;15\,;18\,;20$. Donne $Q_1$ et $Q_3$.",fields=["$Q_1$","$Q_3$"],a=[5,15],sol=r"$N=11$. $Q_1$ : rang 3 → 5. $Q_3$ : rang 9 → 15."),
dict(lvl=2,type="num",q=r"La moyenne d’une classe est 11,2. Le professeur ajoute 1,5 point à chaque copie. Nouvelle moyenne ?",a=12.7,sol=r"Linéarité : $11{,}2+1{,}5=12{,}7$."),
dict(lvl=2,type="qcm",q=r"La moyenne de 5 valeurs est 10. On ajoute la valeur 16. La nouvelle moyenne est :",opts=[r"$11$",r"$13$",r"$10{,}5$",r"$12$"],a=0,sol=r"Somme $50+16=66$, effectif 6 : $\frac{66}{6}=11$."),
dict(lvl=2,type="qcm",q=r"Quelle série est la plus homogène ?"+BX1,opts=["la série B","la série A","elles sont aussi homogènes"],a=0,sol=r"Écart interquartile : A $14-8=6$, B $12-9=3$. B est plus resserrée."),
dict(lvl=2,type="qcm",q=r"Deux séries ont la même moyenne 10. Écarts types : $s_A=1{,}2$ et $s_B=4{,}5$. Alors :",opts=["les valeurs de B sont plus dispersées","les valeurs de A sont plus dispersées","B a plus de valeurs","on ne peut rien dire"],a=0,sol=r"Un écart type plus grand signifie des valeurs plus éloignées de la moyenne."),
dict(lvl=3,type="num",q=r"Avec l’histogramme ci-dessous (notes de 30 élèves), calcule la moyenne en utilisant les centres des classes (arrondie au centième)."+HIST,a=11.33,tol=0.01,sol=r"$\frac{2{,}5\times3+7{,}5\times8+12{,}5\times12+17{,}5\times7}{30}=\frac{340}{30}\approx11{,}33$."),
dict(lvl=3,type="num",q=r"Avec le même histogramme, estime la médiane (répartition uniforme dans chaque classe, arrondie au centième).",a=11.67,tol=0.01,hint=r"Effectifs cumulés : 3 ; 11 ; 23 ; 30. Où est la 15ᵉ valeur ?",sol=r"Classe médiane $[10\,;15[$ ; on avance de $\frac{15-11}{12}$ de la classe : $10+\frac4{12}\times5\approx11{,}67$."),
dict(lvl=3,type="qcm",q=r"Dans une série, on remplace la plus grande valeur 20 par 40. Que se passe-t-il ?",opts=["la médiane ne change pas, la moyenne augmente","les deux augmentent","la médiane augmente, la moyenne ne change pas","rien ne change"],a=0,sol=r"La médiane ne dépend que des valeurs du milieu ; la moyenne dépend de la somme, qui augmente de 20."),
dict(lvl=3,type="num",q=r"Calcule l’écart type de la série $8\,;12$.",a=2,sol=r"Moyenne 10 ; écarts $-2$ et $2$ ; $s=\sqrt{\frac{4+4}{2}}=2$."),
dict(lvl=3,type="qcm",q=r"""Que renvoie cette fonction ?<pre><code>def mystere(L):
    m = sum(L) / len(L)
    c = 0
    for x in L:
        if x > m:
            c = c + 1
    return c</code></pre>""",opts=["le nombre de valeurs strictement supérieures à la moyenne","la moyenne","la médiane","le nombre de valeurs de la liste"],a=0,sol=r"<code>m</code> est la moyenne, et <code>c</code> compte les <code>x</code> tels que <code>x &gt; m</code>. Par exemple <code>mystere([4, 8, 10, 18])</code> renvoie 1."),
],
bilan=dict(titre="Devoir bilan — Statistiques",duree=55,calc=True,exos=[
dict(intro=r"<p>Temps de trajet domicile-lycée (en minutes) de 15 élèves, rangés :<br>$5\,;8\,;10\,;10\,;12\,;15\,;15\,;15\,;18\,;20\,;22\,;25\,;30\,;35\,;45$.</p>",qs=[
 dict(q=r"Calcule la moyenne.",pts=1.5,sol=r"Somme $285$ ; $\bar x=\frac{285}{15}=19$ min."),
 dict(q=r"Détermine la médiane, $Q_1$ et $Q_3$.",pts=2,sol=r"$N=15$. $Me$ : rang 8 → 15. $Q_1$ : rang 4 → 10. $Q_3$ : rang 12 → 25."),
 dict(q=r"À la calculatrice, donne l’écart type (au dixième). Interprète.",pts=1.5,sol=r"$s\approx10{,}6$ min : les temps sont assez dispersés autour de 19 min."),
 dict(q=r"Un nouvel élève arrive, avec un trajet de 60 min. Calcule la nouvelle moyenne et la nouvelle médiane. Commente.",pts=2,sol=r"Moyenne $\frac{345}{16}\approx21{,}6$ min. Médiane : 16 valeurs, rangs 8 et 9 : $\frac{15+18}{2}=16{,}5$ min. La moyenne augmente nettement, la médiane peu : elle est moins sensible à la valeur extrême."),
]),
dict(intro=r"<p>Notes d’un même devoir dans deux classes.</p>"+BXB,qs=[
 dict(q=r"Lis la médiane et l’écart interquartile de chaque classe.",pts=2,sol=r"2nde A : $Me=12$, $Q_3-Q_1=14-9=5$. 2nde B : $Me=11$, $Q_3-Q_1=12-10=2$."),
 dict(q=r"Compare les deux classes.",pts=2,sol=r"A a une médiane plus élevée (meilleurs résultats « au milieu »), mais B est beaucoup plus homogène (écart interquartile et étendue plus petits)."),
 dict(q=r"Vrai ou faux ? Justifie. a) Au moins 25 % des élèves de A ont au moins 14. b) Au plus 25 % des élèves de B ont plus de 12.",pts=2,sol=r"a) Vrai : $Q_3=14$, donc au moins 25 % des notes sont $\ge14$. b) Vrai : $Q_3=12$, au moins 75 % des notes sont $\le12$, donc au plus 25 % sont au-dessus."),
]),
dict(intro=r"<p>Temps passé chaque jour sur un écran par 40 élèves (en heures).</p><table><tr><th>Temps</th><td>$[0\,;2[$</td><td>$[2\,;4[$</td><td>$[4\,;6[$</td><td>$[6\,;8[$</td></tr><tr><th>Effectif</th><td>6</td><td>12</td><td>14</td><td>8</td></tr></table>",qs=[
 dict(q=r"Calcule la fréquence de chaque classe, en %.",pts=1.5,sol=r"$15\,\%$ ; $30\,\%$ ; $35\,\%$ ; $20\,\%$."),
 dict(q=r"Calcule la moyenne en utilisant les centres des classes.",pts=2,sol=r"$\frac{1\times6+3\times12+5\times14+7\times8}{40}=\frac{168}{40}=4{,}2$ h."),
 dict(q=r"Détermine la classe médiane.",pts=1.5,sol=r"Effectifs cumulés : $6\,;18\,;32\,;40$. Les 20ᵉ et 21ᵉ valeurs sont dans $[4\,;6[$."),
 dict(q=r"Estime la médiane en supposant les valeurs réparties uniformément dans chaque classe.",pts=2,sol=r"Il faut avancer de $20-18=2$ valeurs sur 14 : $4+\frac2{14}\times2\approx4{,}29$ h."),
]),
]),
)
