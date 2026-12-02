TV1 = r"""<table class="tv"><tr><th>$x$</th><td>$-2$</td><td></td><td>$1$</td><td></td><td>$4$</td></tr>
<tr class="f"><th>$f(x)$</th><td class="top">$5$</td><td class="dn">↘</td><td class="bot">$-4$</td><td class="up">↗</td><td class="top">$5$</td></tr></table>"""
TVB = r"""<table class="tv"><tr><th>$x$</th><td>$-4$</td><td></td><td>$-1$</td><td></td><td>$3$</td><td></td><td>$5$</td></tr>
<tr class="f"><th>$f(x)$</th><td class="top">$3$</td><td class="dn">↘</td><td class="bot">$-2$</td><td class="up">↗</td><td class="top">$4$</td><td class="dn">↘</td><td class="mid">$1$</td></tr></table>"""
GG = r"""<div class="g" data-x="-2.5,2.5" data-y="-3,3" data-f="(x>=-2&&x<=2)?x*x*x-3*x:NaN|Cg|0" data-p="-1,2,;1,-2,;-2,-2,;2,2," data-alt="Courbe de g sur [-2;2]"></div>"""
TVH = r"""<table class="tv"><tr><th>$x$</th><td>$-\infty$</td><td></td><td>$2$</td><td></td><td>$+\infty$</td></tr>
<tr><th>signe de $h(x)$</th><td></td><td>$-$</td><td>$0$</td><td>$+$</td><td></td></tr>
<tr class="f"><th>variations</th><td class="bot"></td><td class="up">↗</td><td class="mid">$0$</td><td class="up">↗</td><td class="top"></td></tr></table>"""

CH = dict(
id="variations", part="fonctions",
title="Variations et extremums",
sub="Croissante, décroissante · tableau de variations · maximum, minimum · optimisation",
objectifs=[
 "Connaître les définitions de fonction croissante, décroissante, monotone sur un intervalle.",
 "Passer d’une courbe à un tableau de variations, et inversement.",
 "Déterminer un maximum ou un minimum sur un intervalle.",
 "Comparer deux images à l’aide du sens de variation.",
 "Démontrer le sens de variation d’une fonction affine selon le signe de son coefficient.",
 "Résoudre un problème d’optimisation ; approcher un extremum avec la calculatrice ou Python.",
],
fiche=r"""
<h3>1. Sens de variation</h3>
<div class="box def"><b>Définitions</b> ($I$ est un intervalle)
<ul><li>$f$ est <b>croissante</b> sur $I$ si pour tous $a$ et $b$ de $I$ : $a<b\Rightarrow f(a)\le f(b)$. Elle <b>conserve l’ordre</b>. (Strictement croissante : $f(a)<f(b)$.)</li>
<li>$f$ est <b>décroissante</b> sur $I$ si pour tous $a$ et $b$ de $I$ : $a<b\Rightarrow f(a)\ge f(b)$. Elle <b>inverse l’ordre</b>.</li>
<li>$f$ est <b>monotone</b> sur $I$ si elle est soit croissante, soit décroissante sur tout $I$.</li></ul></div>
<p>Graphiquement : quand on parcourt la courbe de gauche à droite, elle <b>monte</b> si $f$ est croissante, elle <b>descend</b> si $f$ est décroissante.</p>

<h3>2. Tableau de variations</h3>
<p>On résume les variations dans un tableau : la première ligne donne les valeurs de $x$ où la fonction change de sens (et les bornes), la deuxième des flèches et les images.</p>
<div class="g" data-x="-3,5" data-y="-5,6" data-f="(x>=-2&&x<=4)?x*x-2*x-3:NaN|Cf|0" data-p="-2,5,;1,-4,;4,5," data-alt="Courbe de f sur [-2;4]"></div>""" + TV1 + r"""
<p>$f$ est décroissante sur $[-2\,;1]$ et croissante sur $[1\,;4]$.</p>

<h3>3. Maximum et minimum</h3>
<div class="box def"><b>Définitions</b>
<ul><li>$M$ est le <b>maximum</b> de $f$ sur $I$ si $f(x)\le M$ pour tout $x\in I$, et s’il existe $a\in I$ tel que $f(a)=M$.</li>
<li>$m$ est le <b>minimum</b> de $f$ sur $I$ si $f(x)\ge m$ pour tout $x\in I$, et s’il existe $b\in I$ tel que $f(b)=m$.</li></ul>
On dit « extremum » pour un maximum ou un minimum.</div>
<div class="box ex"><b>Exemple</b>Dans le tableau ci-dessus, sur $[-2\,;4]$ : le minimum de $f$ est $-4$, atteint en $x=1$ ; le maximum est $5$, atteint en $x=-2$ et en $x=4$.</div>

<h3>4. Fonctions affines</h3>
<div class="box prop"><b>Propriété</b>Soit $f(x)=mx+p$.
<ul><li>Si $m>0$, $f$ est strictement croissante sur $\mathbb R$.</li><li>Si $m<0$, $f$ est strictement décroissante sur $\mathbb R$.</li><li>Si $m=0$, $f$ est constante.</li></ul></div>
<details class="demo"><summary>Démonstration</summary>
<p>Soient $a<b$. $f(b)-f(a)=(mb+p)-(ma+p)=m(b-a)$. Comme $b-a>0$, $f(b)-f(a)$ a le même signe que $m$.</p>
<p>Si $m>0$ : $f(b)-f(a)>0$, donc $f(a)<f(b)$ : $f$ est strictement croissante. Si $m<0$ : $f(a)>f(b)$, $f$ est strictement décroissante.</p></details>

<h3>5. Comparer des images</h3>
<div class="box retenir"><b>À retenir</b>Si $a$ et $b$ sont dans un même intervalle où $f$ est monotone, on peut comparer $f(a)$ et $f(b)$ sans calcul. Si $a$ et $b$ sont de part et d’autre d’un changement de sens, on ne peut pas conclure avec le seul tableau.</div>

<h3>6. Avec la calculatrice ou Python</h3>
<p>Le tableau de valeurs de la calculatrice (ou un programme) permet d’<b>observer</b> les variations et d’<b>approcher</b> un extremum : on calcule $f$ pour des $x$ de plus en plus proches (méthode du <b>balayage</b>).</p>
<pre><code>def f(x):
    return x**2 - 3*x + 1

x = 0
pas = 0.01
while f(x + pas) &lt; f(x):   # tant que ça descend
    x = x + pas
print(x, f(x))   # environ 1.5 et -1.25</code></pre>
""",
pieges=[
 r"Un tableau de variations donne des <b>valeurs de $x$</b> sur la première ligne et des <b>images</b> sur la deuxième : le maximum est une valeur de $f(x)$, atteinte <b>en</b> une valeur de $x$.",
 r"On ne dit pas « $f$ est croissante sur $[-2\,;1]\cup[3\,;5]$ » : on donne chaque intervalle séparément.",
 r"Pour comparer $f(a)$ et $f(b)$, vérifie que $a$ et $b$ sont dans le même intervalle de monotonie.",
 r"Une fonction décroissante <b>inverse</b> l’ordre : si $2<7$ et $f$ décroissante, alors $f(2)\ge f(7)$.",
],
methodes=[
dict(t="Dresser un tableau de variations à partir d’une courbe", html=r"""
<div class="step"><span>1</span><div>Repère les abscisses des bornes et des « sommets » (là où la courbe change de sens).</div></div>
<div class="step"><span>2</span><div>Écris-les dans l’ordre sur la ligne des $x$.</div></div>
<div class="step"><span>3</span><div>Place les images correspondantes en haut (si c’est un sommet haut) ou en bas, et relie par des flèches ↗ ou ↘.</div></div>
<p>Exemple : la fonction $g$ ci-dessous, définie sur $[-2\,;2]$.</p>""" + GG + r"""
<table class="tv"><tr><th>$x$</th><td>$-2$</td><td></td><td>$-1$</td><td></td><td>$1$</td><td></td><td>$2$</td></tr>
<tr class="f"><th>$g(x)$</th><td class="bot">$-2$</td><td class="up">↗</td><td class="top">$2$</td><td class="dn">↘</td><td class="bot">$-2$</td><td class="up">↗</td><td class="top">$2$</td></tr></table>
"""),
dict(t="Trouver un maximum ou un minimum", html=r"""
<p>Dans le tableau de variations, le maximum est la plus grande valeur de la ligne des images, le minimum la plus petite. On précise <b>en quelle(s) valeur(s) de $x$</b> ils sont atteints.</p>
<div class="box ex"><b>Exemple</b>Pour $g$ sur $[-2\,;2]$ : maximum $2$, atteint en $x=-1$ et $x=2$ ; minimum $-2$, atteint en $x=-2$ et $x=1$.</div>
"""),
dict(t="Comparer deux images sans les calculer", html=r"""
<div class="step"><span>1</span><div>Vérifie que les deux nombres sont dans un même intervalle où $f$ est monotone.</div></div>
<div class="step"><span>2</span><div>Compare les deux nombres, puis applique : croissante → même ordre ; décroissante → ordre inversé.</div></div>
<div class="box ex"><b>Exemple</b>$f$ décroissante sur $[0\,;10]$. $2<7$ donc $f(2)\ge f(7)$.<br>$f$ décroissante sur $[-3\,;0]$ et croissante sur $[0\,;3]$ : pour $f(-2)$ et $f(1)$, on ne peut pas conclure.</div>
"""),
dict(t="Démontrer le sens de variation d’une fonction affine", html=r"""
<div class="box ex"><b>Exemple</b>$f(x)=-3x+2$. Soient $a<b$. $f(b)-f(a)=-3b+2+3a-2=-3(b-a)$. Comme $b-a>0$, $f(b)-f(a)<0$ donc $f(b)<f(a)$ : $f$ est strictement décroissante sur $\mathbb R$.</div>
"""),
dict(t="Résoudre un problème d’optimisation", html=r"""
<p>Un rectangle a un périmètre de 20 cm. Quelle largeur $x$ donne l’aire maximale ?</p>
<div class="step"><span>1</span><div>Exprime la grandeur à optimiser : longueur $10-x$, aire $A(x)=x(10-x)$, pour $x\in\,]0\,;10[$.</div></div>
<div class="step"><span>2</span><div>Observe (tableau de valeurs, courbe) : le maximum semble atteint en $x=5$.</div></div>
<div class="step"><span>3</span><div>Démontre si on te donne une forme adaptée : $A(x)=25-(x-5)^2$. Comme $(x-5)^2\ge0$, $A(x)\le25$, avec égalité si $x=5$.</div></div>
<p>Conclusion : l’aire est maximale (25 cm²) pour un carré de côté 5 cm.</p>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Voici le tableau de variations d’une fonction $f$. Sur quel intervalle $f$ est-elle croissante ?"+TV1,opts=[r"$[1\,;4]$",r"$[-2\,;1]$",r"$[-4\,;5]$",r"$[-2\,;4]$"],a=0,sol=r"La flèche monte entre $x=1$ et $x=4$."),
dict(lvl=1,type="num",q=r"Avec le même tableau, quel est le minimum de $f$ sur $[-2\,;4]$ ?"+TV1,a=-4,sol=r"La plus petite image est $-4$, atteinte en $x=1$. (Attention : le minimum est $-4$, pas $1$.)"),
dict(lvl=1,type="qcm",q=r"La fonction $f(x)=-3x+2$ est :",opts=["strictement décroissante","strictement croissante","constante"],a=0,sol=r"Son coefficient directeur $-3$ est négatif."),
dict(lvl=1,type="vf",q=r"Si $f$ est croissante sur $[0\,;5]$, alors $f(1)\le f(3)$.",a=True,sol=r"$1<3$ et $f$ conserve l’ordre."),
dict(lvl=2,type="qcm",q=r"Voici la courbe d’une fonction $g$ définie sur $[-2\,;2]$. Quelles sont ses variations ?"+GG,opts=[r"croissante sur $[-2\,;-1]$, décroissante sur $[-1\,;1]$, croissante sur $[1\,;2]$",r"décroissante sur $[-2\,;-1]$, croissante sur $[-1\,;1]$, décroissante sur $[1\,;2]$",r"croissante sur $[-2\,;2]$",r"croissante sur $[-2\,;2]$ sauf en 0"],a=0,sol=r"La courbe monte jusqu’au point $(-1\,;2)$, descend jusqu’à $(1\,;-2)$, puis remonte."),
dict(lvl=2,type="num",q=r"Avec la même courbe, quel est le maximum de $g$ sur $[-2\,;2]$ ?"+GG,a=2,sol=r"La plus grande ordonnée est $2$, atteinte en $x=-1$ et en $x=2$."),
dict(lvl=2,type="qcm",q=r"$f$ est décroissante sur $[0\,;10]$. Alors :",opts=[r"$f(2)\ge f(7)$",r"$f(2)\le f(7)$",r"$f(2)=f(7)$",r"on ne peut pas savoir"],a=0,sol=r"$2<7$ et $f$ inverse l’ordre."),
dict(lvl=2,type="qcm",q=r"$f$ est décroissante sur $[-3\,;0]$ et croissante sur $[0\,;3]$. Comparer $f(-2)$ et $f(1)$ :",opts=[r"$f(-2)>f(1)$",r"$f(-2)<f(1)$",r"on ne peut pas conclure"],a=2,sol=r"$-2$ et $1$ ne sont pas dans le même intervalle de monotonie : il faudrait plus d’informations."),
dict(lvl=2,type="num",q=r"L’aire d’un rectangle de périmètre 20 cm est $A(x)=x(10-x)$. Pour quelle valeur de $x$ est-elle maximale ?",a=5,hint=r"Fais un tableau de valeurs pour $x=3,4,5,6,7$.",sol=r"$A(4)=24$, $A(5)=25$, $A(6)=24$… Le maximum est atteint en $x=5$ (car $A(x)=25-(x-5)^2$)."),
dict(lvl=2,type="num",q=r"""Quelle valeur de <code>x</code> ce programme affiche-t-il (environ) ?<pre><code>def f(x):
    return x**2 - 3*x + 1
x = 0
pas = 0.01
while f(x + pas) &lt; f(x):
    x = x + pas
print(x)</code></pre>""",a=1.5,tol=0.011,sol=r"On avance tant que $f$ diminue : on s’arrête au minimum de $f$, qui est en $x=1{,}5$ (car $f(x)=(x-1{,}5)^2-1{,}25$)."),
dict(lvl=3,type="open",q=r"Démontre que la fonction $f(x)=5-2x$ est strictement décroissante sur $\mathbb R$.",sol=r"Soient $a<b$. $f(b)-f(a)=5-2b-5+2a=-2(b-a)<0$ car $b-a>0$. Donc $f(b)<f(a)$ : $f$ est strictement décroissante."),
dict(lvl=3,type="qcm",q=r"$f$ est croissante sur $[1\,;4]$, avec $f(1)=-2$ et $f(4)=3$. Pour tout $x\in[1\,;4]$ :",opts=[r"$-2\le f(x)\le3$",r"$1\le f(x)\le4$",r"$f(x)\ge3$",r"$f(x)\le-2$"],a=0,sol=r"$1\le x\le4$ et $f$ conserve l’ordre : $f(1)\le f(x)\le f(4)$."),
dict(lvl=3,type="num",q=r"Quel est le minimum de $f(x)=(x-3)^2+1$ sur $\mathbb R$ ?",a=1,sol=r"Un carré est positif : $(x-3)^2\ge0$ donc $f(x)\ge1$, et $f(3)=1$. Le minimum est $1$, atteint en $x=3$."),
],
bilan=dict(titre="Devoir bilan — Variations et extremums",duree=55,calc=True,exos=[
dict(intro=r"<p>Voici le tableau de variations d’une fonction $f$ définie sur $[-4\,;5]$. On admet que sa courbe se trace sans lever le crayon.</p>"+TVB,qs=[
 dict(q=r"Décris les variations de $f$.",pts=1.5,sol=r"$f$ est décroissante sur $[-4\,;-1]$, croissante sur $[-1\,;3]$, décroissante sur $[3\,;5]$."),
 dict(q=r"Donne le maximum et le minimum de $f$ sur $[-4\,;5]$, et où ils sont atteints.",pts=1.5,sol=r"Maximum $4$, atteint en $x=3$. Minimum $-2$, atteint en $x=-1$."),
 dict(q=r"Compare $f(-3)$ et $f(-2)$, puis $f(0)$ et $f(2)$. Justifie.",pts=2,sol=r"$-3<-2$ dans $[-4\,;-1]$ où $f$ est décroissante : $f(-3)\ge f(-2)$. $0<2$ dans $[-1\,;3]$ où $f$ est croissante : $f(0)\le f(2)$."),
 dict(q=r"Combien l’équation $f(x)=0$ a-t-elle de solutions ? Justifie.",pts=2,sol=r"Sur $[-4\,;-1]$, $f$ descend de 3 à $-2$ : elle passe une fois par 0. Sur $[-1\,;3]$, elle monte de $-2$ à 4 : une fois. Sur $[3\,;5]$, elle reste entre 1 et 4 : jamais. <b>2 solutions.</b>"),
]),
dict(intro=r"<p>Fonctions affines.</p>",qs=[
 dict(q=r"Démontre que $g(x)=-4x+7$ est strictement décroissante sur $\mathbb R$.",pts=2,sol=r"Pour $a<b$ : $g(b)-g(a)=-4(b-a)<0$, donc $g(b)<g(a)$."),
 dict(q=r"Sans calculer, compare $g(\sqrt2)$ et $g(1{,}4)$.",pts=2,sol=r"$\sqrt2\approx1{,}414>1{,}4$ et $g$ est décroissante, donc $g(\sqrt2)<g(1{,}4)$."),
 dict(q=r"Soit $h(x)=3x-6$. Dresse son tableau de signes et son tableau de variations.",pts=2,sol=r"$h(x)=0\iff x=2$ ; coefficient $3>0$ : négatif avant 2, positif après, et $h$ est croissante."+TVH),
]),
dict(intro=r"<p>Un fermier dispose de 40 m de clôture pour fermer un enclos rectangulaire le long d’un mur (le mur forme un côté, la clôture les trois autres). On note $x$ la longueur des deux côtés perpendiculaires au mur.</p>",qs=[
 dict(q=r"Dans quel intervalle $x$ peut-il varier ?",pts=1,sol=r"Le troisième côté mesure $40-2x>0$, et $x>0$ : $x\in\,]0\,;20[$."),
 dict(q=r"Montre que l’aire de l’enclos est $A(x)=40x-2x^2$.",pts=1.5,sol=r"$A(x)=x\times(40-2x)=40x-2x^2$."),
 dict(q=r"Calcule $A(5)$, $A(8)$, $A(10)$, $A(12)$, $A(15)$.",pts=1.5,sol=r"$150$ ; $192$ ; $200$ ; $192$ ; $150$ (en m²)."),
 dict(q=r"Montre que $A(x)=200-2(x-10)^2$.",pts=1.5,sol=r"$200-2(x^2-20x+100)=200-2x^2+40x-200=40x-2x^2$."),
 dict(q=r"En déduire les dimensions de l’enclos d’aire maximale et cette aire.",pts=1.5,sol=r"$2(x-10)^2\ge0$ donc $A(x)\le200$, avec égalité pour $x=10$. Enclos de 10 m sur 20 m, aire maximale 200 m²."),
]),
]),
)
