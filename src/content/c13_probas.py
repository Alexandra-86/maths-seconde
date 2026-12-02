TREE1 = r"""<div class="ptree" data-t='[["A","0,3",[["B","0,8","A∩B"],["~B","0,2","A∩~B"]]],["~A","0,7",[["B","0,1","~A∩B"],["~B","0,9","~A∩~B"]]]]'></div>"""
TREE_URNE = r"""<div class="ptree" data-t='[["R","3/5",[["R","2/4","RR"],["B","2/4","RB"]]],["B","2/5",[["R","3/4","BR"],["B","1/4","BB"]]]]'></div>"""
TREE_BUS = r"""<div class="ptree" data-t='[["B","0,4",[["R","0,15"],["~R","0,85"]]],["~B","0,6",[["R","0,05"],["~R","0,95"]]]]'></div>"""
DES = r"""<table><tr><th>+</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr>
<tr><th>1</th><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td><b>7</b></td></tr>
<tr><th>2</th><td>3</td><td>4</td><td>5</td><td>6</td><td><b>7</b></td><td>8</td></tr>
<tr><th>3</th><td>4</td><td>5</td><td>6</td><td><b>7</b></td><td>8</td><td>9</td></tr>
<tr><th>4</th><td>5</td><td>6</td><td><b>7</b></td><td>8</td><td>9</td><td>10</td></tr>
<tr><th>5</th><td>6</td><td><b>7</b></td><td>8</td><td>9</td><td>10</td><td>11</td></tr>
<tr><th>6</th><td><b>7</b></td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td></tr></table>"""
TEST = r"""<table><tr><th></th><th>Test positif</th><th>Test négatif</th><th>Total</th></tr>
<tr><th>Malade</th><td>45</td><td>5</td><td>50</td></tr><tr><th>Non malade</th><td>95</td><td>855</td><td>950</td></tr>
<tr><th>Total</th><td>140</td><td>860</td><td>1 000</td></tr></table>"""
TESTB = r"""<table><tr><th></th><th>T+</th><th>T−</th><th>Total</th></tr>
<tr><th>Malade</th><td>190</td><td>10</td><td>200</td></tr><tr><th>Non malade</th><td>294</td><td>9 506</td><td>9 800</td></tr>
<tr><th>Total</th><td>484</td><td>9 516</td><td>10 000</td></tr></table>"""

CH = dict(
id="probas", part="stats",
title="Probabilités et probabilités conditionnelles",
sub="Événements · loi de probabilité · tableaux et arbres · loi des grands nombres · $P_A(B)$ · faux positifs",
objectifs=[
 "Utiliser le vocabulaire : univers, issue, événement, réunion, intersection, contraire, événements incompatibles.",
 "Définir une loi de probabilité ; calculer $P(A)$ comme somme des probabilités des issues ; cas d’équiprobabilité.",
 "Utiliser $P(\\overline A)=1-P(A)$ et $P(A\\cup B)+P(A\\cap B)=P(A)+P(B)$.",
 "Dénombrer avec un tableau à double entrée ou un arbre (expériences à deux ou trois épreuves).",
 "Comprendre la loi des grands nombres et simuler une expérience (Python ou tableur).",
 "Calculer une probabilité conditionnelle $P_A(B)$ à partir d’un tableau croisé ou d’un arbre pondéré.",
 "Construire un arbre pondéré ; probabilité d’un chemin = produit des probabilités.",
 "Distinguer $P_A(B)$ et $P_B(A)$, notamment pour les tests de dépistage (faux positifs).",
],
fiche=r"""
<h3>1. Vocabulaire</h3>
<div class="box def"><b>Définitions</b>
<ul><li>Une <b>expérience aléatoire</b> a plusieurs résultats possibles, appelés <b>issues</b>. Leur ensemble est l’<b>univers</b> $\Omega$.</li>
<li>Un <b>événement</b> est un ensemble d’issues. $A\cap B$ (« $A$ et $B$ ») ; $A\cup B$ (« $A$ ou $B$ ») ; $\overline A$ (« contraire de $A$ », « non $A$ »).</li>
<li>$A$ et $B$ sont <b>incompatibles</b> si $A\cap B=\varnothing$ (ils ne peuvent pas se produire en même temps).</li></ul></div>

<h3>2. Loi de probabilité</h3>
<div class="box def"><b>Définition</b>Une <b>loi de probabilité</b> associe à chaque issue un nombre entre 0 et 1, la somme de tous ces nombres valant 1. La probabilité d’un événement est la <b>somme</b> des probabilités de ses issues.</div>
<div class="box prop"><b>Équiprobabilité</b>Si toutes les issues ont la même probabilité (dé équilibré, tirage « au hasard »…) :
$$P(A)=\frac{\text{nombre d’issues de }A}{\text{nombre d’issues de }\Omega}=\frac{\mathrm{Card}(A)}{\mathrm{Card}(\Omega)}$$</div>
<div class="box retenir"><b>Propriétés</b>
$$P(\overline A)=1-P(A)\qquad\qquad P(A\cup B)=P(A)+P(B)-P(A\cap B)$$
Si $A$ et $B$ sont incompatibles : $P(A\cup B)=P(A)+P(B)$.</div>

<h3>3. Dénombrer avec un tableau ou un arbre</h3>
<p>On lance deux dés équilibrés et on ajoute les résultats : 36 issues équiprobables.</p>""" + DES + r"""
<p>$P(\text{somme}=7)=\frac{6}{36}=\frac16$.</p>
<p>Pour une succession d’épreuves (pile ou face trois fois, tirages successifs), un <b>arbre</b> permet de lister toutes les issues : $2\times2\times2=8$ issues pour trois lancers de pièce.</p>

<h3>4. Loi des grands nombres</h3>
<div class="box prop"><b>Propriété (version simplifiée)</b>Quand on répète un grand nombre de fois une expérience aléatoire, la <b>fréquence</b> observée d’un événement est en général proche de sa <b>probabilité</b>.</div>
<pre><code>from random import randint
def frequence_six(n):
    c = 0
    for i in range(n):
        if randint(1, 6) == 6:
            c = c + 1
    return c / n
# frequence_six(10000) donne environ 0.167 (proche de 1/6)</code></pre>

<h3>5. Probabilités conditionnelles</h3>
<div class="box def"><b>Définition</b>Si $P(A)\neq0$, la probabilité de $B$ <b>sachant</b> $A$ est
$$P_A(B)=\frac{P(A\cap B)}{P(A)}$$
C’est la probabilité de $B$ quand on sait que $A$ est réalisé. Avec un tableau d’effectifs : $P_A(B)=\dfrac{\text{effectif de }A\cap B}{\text{effectif de }A}$.</div>

<h3>6. Arbres pondérés</h3>
""" + TREE1 + r"""
<div class="box retenir"><b>Règles</b>
<ul><li>Sur les branches du 1er niveau : $P(A)$ et $P(\overline A)$. Sur celles du 2e niveau : des probabilités <b>conditionnelles</b> ($0{,}8=P_A(B)$).</li>
<li>La somme des probabilités des branches partant d’un même nœud vaut 1.</li>
<li>La probabilité d’un chemin est le <b>produit</b> des probabilités le long du chemin : $P(A\cap B)=P(A)\times P_A(B)=0{,}3\times0{,}8=0{,}24$.</li></ul></div>

<h3>7. Estimer une probabilité par une fréquence</h3>
<p>Quand on ne connaît pas une probabilité $p$ (ou une proportion dans une population), on l’<b>estime</b> par la fréquence $f$ observée sur un <b>échantillon</b> de taille $n$. Plus $n$ est grand, plus l’estimation est fiable : en simulant beaucoup d’échantillons, on constate que l’écart entre $f$ et $p$ est le plus souvent inférieur à $\frac{1}{\sqrt n}$.</p>
<p class="hand" style="font-size:21px;color:var(--red)">L’échantillonnage dépend des consignes de ton professeur cette année : demande-lui s’il est au programme de ton contrôle.</p>
<h3>8. Attention à l’ordre : $P_A(B)\neq P_B(A)$</h3>
<p>Un test de dépistage est fait sur 1 000 personnes.</p>""" + TEST + r"""
<ul><li>$P_M(T)=\frac{45}{50}=0{,}9$ : 90 % des malades ont un test positif (la <b>sensibilité</b>).</li>
<li>$P_T(M)=\frac{45}{140}\approx0{,}32$ : parmi les tests positifs, seulement 32 % de malades ! Les 95 autres sont des <b>faux positifs</b>.</li></ul>
""",
pieges=[
 r"Une probabilité est toujours entre 0 et 1. Si tu trouves 1,2 ou $-0{,}3$, il y a une erreur.",
 r"$P(A\cup B)\neq P(A)+P(B)$ en général : on enlève $P(A\cap B)$, comptée deux fois.",
 r"Dans un arbre, les nombres du 2e niveau sont des probabilités <b>conditionnelles</b>, pas des $P(A\cap B)$.",
 r"$P_A(B)$ et $P_B(A)$ sont différentes : « positif sachant malade » n’est pas « malade sachant positif ».",
 r"Tirage <b>sans remise</b> : les probabilités du 2e tirage changent (il y a une boule de moins).",
],
methodes=[
dict(t="Utiliser un tableau à double entrée", html=r"""
<p>Pour deux épreuves (deux dés, deux tirages avec remise), on fait un tableau avec les résultats de la 1re épreuve en lignes, de la 2e en colonnes. On compte les cases favorables (voir le tableau des sommes dans la fiche).</p>
<div class="box ex"><b>Exemple</b>Probabilité d’obtenir un double : 6 cases sur la diagonale, $\frac{6}{36}=\frac16$.</div>
"""),
dict(t="Calculer avec le contraire et la réunion", html=r"""
<div class="box ex"><b>Exemples</b>
<ul><li>$P(A)=0{,}35$ donc $P(\overline A)=0{,}65$.</li>
<li>$P(A)=0{,}5$, $P(B)=0{,}4$, $P(A\cap B)=0{,}2$ : $P(A\cup B)=0{,}5+0{,}4-0{,}2=0{,}7$.</li>
<li>« Au moins un » : souvent plus simple par le contraire. Trois lancers de pièce : $P(\text{au moins un pile})=1-P(\text{aucun pile})=1-\frac18=\frac78$.</li></ul></div>
"""),
dict(t="Construire un arbre et calculer un chemin", html=r"""
<p>Une urne contient 3 boules rouges et 2 bleues. On tire deux boules <b>sans remise</b>.</p>""" + TREE_URNE + r"""
<div class="step"><span>1</span><div>Premier tirage : $P(R)=\frac35$, $P(B)=\frac25$.</div></div>
<div class="step"><span>2</span><div>Si on a tiré une rouge, il reste 2 rouges et 2 bleues : $P_R(R)=\frac24$.</div></div>
<div class="step"><span>3</span><div>$P(RR)=\frac35\times\frac24=\frac{6}{20}=\frac{3}{10}$.</div></div>
"""),
dict(t="Calculer une probabilité conditionnelle avec un tableau", html=r"""
<div class="step"><span>1</span><div>Repère la condition (« sachant que… », « parmi… ») : c’est la ligne ou colonne par laquelle on divise.</div></div>
<div class="step"><span>2</span><div>Divise l’effectif de la case croisée par le total de cette ligne ou colonne.</div></div>
<div class="box ex"><b>Exemple</b>Sur 250 élèves, 120 filles dont 90 demi-pensionnaires. On choisit un élève au hasard. Sachant que c’est une fille, la probabilité qu’elle soit demi-pensionnaire est $\frac{90}{120}=0{,}75$.</div>
"""),
dict(t="Simuler une expérience en Python", html=r"""
<p><code>random()</code> donne un nombre au hasard dans $[0\,;1[$ et <code>randint(a, b)</code> un entier entre a et b. Pour un événement de probabilité $p$ : <code>if random() &lt; p</code>.</p>
<pre><code>from random import random
def echantillon(n, p):
    succes = 0
    for i in range(n):
        if random() &lt; p:
            succes = succes + 1
    return succes / n   # fréquence de succès</code></pre>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"On lance un dé équilibré à 6 faces. Probabilité d’obtenir un multiple de 3 ?",a="1/3",sol=r"Issues favorables : 3 et 6. $\frac26=\frac13$."),
dict(lvl=1,type="num",q=r"$P(A)=0{,}35$. Calcule $P(\overline A)$.",a=0.65,sol=r"$1-0{,}35=0{,}65$."),
dict(lvl=1,type="num",q=r"$P(A)=0{,}5$, $P(B)=0{,}4$ et $P(A\cap B)=0{,}2$. Calcule $P(A\cup B)$.",a=0.7,sol=r"$0{,}5+0{,}4-0{,}2=0{,}7$."),
dict(lvl=1,type="vf",q=r"Si $A$ et $B$ sont incompatibles, alors $P(A\cap B)=0$.",a=True,sol=r"Incompatibles : $A\cap B=\varnothing$, de probabilité 0."),
dict(lvl=2,type="num",q=r"On lance deux dés équilibrés. Probabilité que la somme fasse 7 ?",a="1/6",hint=r"Fais le tableau des 36 sommes.",sol=r"6 cases sur 36 : $\frac16$."+DES),
dict(lvl=2,type="num",q=r"Une loi de probabilité sur 4 issues : $0{,}1$ ; $0{,}3$ ; $x$ ; $0{,}25$. Trouve $x$.",a=0.35,sol=r"La somme vaut 1 : $x=1-0{,}65=0{,}35$."),
dict(lvl=2,type="num",q=r"Une urne contient 3 boules rouges et 2 bleues. On tire deux boules sans remise. Probabilité d’obtenir deux rouges ?",a=0.3,sol=r"$\frac35\times\frac24=\frac3{10}$."+TREE_URNE),
dict(lvl=2,type="num",q=r"D’après cet arbre, calcule $P(A\cap B)$."+TREE1,a=0.24,sol=r"Produit sur le chemin : $0{,}3\times0{,}8=0{,}24$."),
dict(lvl=2,type="num",q=r"On lance une pièce équilibrée 3 fois. Probabilité d’obtenir exactement 2 « pile » ?",a="3/8",hint=r"Liste les 8 issues : PPP, PPF, PFP…",sol=r"Issues favorables : PPF, PFP, FPP. $\frac38$."),
dict(lvl=2,type="num",q=r"Sur 250 élèves, 120 filles dont 90 demi-pensionnaires. On choisit un élève au hasard. Sachant que c’est une fille, quelle est la probabilité qu’elle soit demi-pensionnaire ?",a=0.75,sol=r"$\frac{90}{120}=0{,}75$."),
dict(lvl=3,type="num",q=r"D’après ce tableau, quelle est la probabilité qu’une personne au test positif soit malade ? (arrondie au centième)"+TEST,a=0.32,tol=0.006,sol=r"$P_T(M)=\frac{45}{140}\approx0{,}32$. Beaucoup de faux positifs !"),
dict(lvl=3,type="qcm",q=r"Avec le même tableau, que vaut $P_M(T)$, la probabilité d’avoir un test positif sachant qu’on est malade ?"+TEST,opts=[r"$\frac{45}{50}=0{,}9$",r"$\frac{45}{140}\approx0{,}32$",r"$\frac{45}{1000}=0{,}045$",r"$\frac{140}{1000}=0{,}14$"],a=0,sol=r"Sachant malade : on se restreint aux 50 malades, dont 45 positifs."),
dict(lvl=3,type="qcm",q=r"On lance une pièce équilibrée 10 000 fois. La fréquence de « pile » sera :",opts=["très probablement proche de 0,5","exactement 0,5","forcément supérieure à 0,5","impossible à prévoir, même approximativement"],a=0,sol=r"Loi des grands nombres : la fréquence est proche de la probabilité 0,5, mais pas forcément égale."),
dict(lvl=3,type="open",q=r"Écris une fonction Python <code>frequence_pair(n)</code> qui simule $n$ lancers d’un dé et renvoie la fréquence des résultats pairs.",sol=r"""<pre><code>from random import randint
def frequence_pair(n):
    c = 0
    for i in range(n):
        if randint(1, 6) % 2 == 0:
            c = c + 1
    return c / n</code></pre>Pour $n$ grand, le résultat est proche de $0{,}5$."""),
],
bilan=dict(titre="Devoir bilan — Probabilités",duree=55,calc=True,exos=[
dict(intro=r"<p>On lance un dé équilibré à 6 faces. $A$ : « le nombre est pair » ; $B$ : « le nombre est supérieur ou égal à 4 ».</p>",qs=[
 dict(q=r"Calcule $P(A)$ et $P(B)$.",pts=1.5,sol=r"$A=\{2,4,6\}$, $B=\{4,5,6\}$ : $P(A)=P(B)=\frac36=\frac12$."),
 dict(q=r"Décris $A\cap B$ et calcule sa probabilité.",pts=1.5,sol=r"$A\cap B=\{4,6\}$ (pair et $\ge4$) : $\frac26=\frac13$."),
 dict(q=r"Calcule $P(A\cup B)$ de deux façons.",pts=1.5,sol=r"Formule : $\frac12+\frac12-\frac13=\frac23$. Directement : $A\cup B=\{2,4,5,6\}$, $\frac46=\frac23$."),
 dict(q=r"Quelle est la probabilité d’obtenir un nombre qui n’est ni pair, ni supérieur ou égal à 4 ?",pts=1.5,sol=r"C’est le contraire de $A\cup B$ : $1-\frac23=\frac13$ (issues 1 et 3)."),
]),
dict(intro=r"<p>Un élève prend le bus ($B$) avec une probabilité de 0,4. S’il prend le bus, il arrive en retard ($R$) avec une probabilité de 0,15 ; sinon, avec une probabilité de 0,05.</p>",qs=[
 dict(q=r"Construis l’arbre pondéré de la situation.",pts=2,sol=TREE_BUS),
 dict(q=r"Que vaut $P_B(\overline R)$ ? Interprète.",pts=1.5,sol=r"$1-0{,}15=0{,}85$ : s’il prend le bus, il arrive à l’heure avec une probabilité de 0,85."),
 dict(q=r"Calcule la probabilité qu’il prenne le bus et arrive en retard.",pts=2,sol=r"$P(B\cap R)=0{,}4\times0{,}15=0{,}06$."),
 dict(q=r"Calcule la probabilité qu’il ne prenne pas le bus et arrive en retard.",pts=1.5,sol=r"$P(\overline B\cap R)=0{,}6\times0{,}05=0{,}03$."),
]),
dict(intro=r"<p>Une maladie touche 2 % d’une population de 10 000 personnes. Un test est positif pour 95 % des malades et pour 3 % des non-malades.</p>",qs=[
 dict(q=r"Construis le tableau croisé d’effectifs (Malade / Non malade × Test positif / Test négatif).",pts=2.5,sol=r"Malades : 200, dont $0{,}95\times200=190$ positifs. Non malades : 9 800, dont $0{,}03\times9\,800=294$ positifs."+TESTB),
 dict(q=r"Quelle est la probabilité qu’un malade ait un test positif ?",pts=1.5,sol=r"$P_M(T+)=\frac{190}{200}=0{,}95$."),
 dict(q=r"Une personne a un test positif. Quelle est la probabilité qu’elle soit malade (au millième) ?",pts=2,sol=r"$P_{T+}(M)=\frac{190}{484}\approx0{,}393$."),
 dict(q=r"Commente ce résultat.",pts=1,sol=r"Moins de 40 % des personnes testées positives sont malades : comme la maladie est rare, les faux positifs (294) sont plus nombreux que les vrais positifs (190). Il faut un second test pour confirmer."),
]),
]),
)
