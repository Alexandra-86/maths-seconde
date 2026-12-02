TS1 = r"""<table class="tv"><tr><th>$x$</th><td>$-\infty$</td><td></td><td>$-3$</td><td></td><td>$2$</td><td></td><td>$+\infty$</td></tr>
<tr><th>$x+3$</th><td></td><td>$-$</td><td>$0$</td><td>$+$</td><td>|</td><td>$+$</td><td></td></tr>
<tr><th>$x-2$</th><td></td><td>$-$</td><td>|</td><td>$-$</td><td>$0$</td><td>$+$</td><td></td></tr>
<tr><th>$(x+3)(x-2)$</th><td></td><td>$+$</td><td>$0$</td><td>$-$</td><td>$0$</td><td>$+$</td><td></td></tr></table>"""
TS2 = r"""<table class="tv"><tr><th>$x$</th><td>$-\infty$</td><td></td><td>$-1$</td><td></td><td>$2$</td><td></td><td>$+\infty$</td></tr>
<tr><th>$2x-4$</th><td></td><td>$-$</td><td>|</td><td>$-$</td><td>$0$</td><td>$+$</td><td></td></tr>
<tr><th>$x+1$</th><td></td><td>$-$</td><td>$0$</td><td>$+$</td><td>|</td><td>$+$</td><td></td></tr>
<tr><th>$\dfrac{2x-4}{x+1}$</th><td></td><td>$+$</td><td>‖</td><td>$-$</td><td>$0$</td><td>$+$</td><td></td></tr></table>"""
TS3 = r"""<table class="tv"><tr><th>$x$</th><td>$-\infty$</td><td></td><td>$-1$</td><td></td><td>$2$</td><td></td><td>$+\infty$</td></tr>
<tr><th>$x+1$</th><td></td><td>$-$</td><td>$0$</td><td>$+$</td><td>|</td><td>$+$</td><td></td></tr>
<tr><th>$4-2x$</th><td></td><td>$+$</td><td>|</td><td>$+$</td><td>$0$</td><td>$-$</td><td></td></tr>
<tr><th>produit</th><td></td><td>$-$</td><td>$0$</td><td>$+$</td><td>$0$</td><td>$-$</td><td></td></tr></table>"""

CH = dict(
id="equations", part="nombres",
title="Équations, inéquations et tableaux de signes",
sub="Premier degré · $x^2=a$ · produit nul · quotient · règles des inégalités · tableaux de signes",
objectifs=[
 "Résoudre une équation du premier degré, $\\frac ax=b$ et $x^2=a$.",
 "Résoudre une équation produit nul et une équation quotient (avec valeur interdite).",
 "Appliquer les règles des inégalités (attention à la multiplication par un négatif).",
 "Résoudre une inéquation du premier degré et donner les solutions sous forme d’intervalle.",
 "Dresser le tableau de signes d’un produit ou d’un quotient et l’utiliser pour résoudre une inéquation.",
 "Modéliser un problème par une équation ou une inéquation.",
],
fiche=r"""
<h3>1. Équations du premier degré</h3>
<p>Résoudre une équation, c’est trouver <b>toutes</b> les valeurs de $x$ qui la rendent vraie. On transforme l’équation en une équation équivalente en ajoutant, soustrayant, multipliant ou divisant les deux membres par un même nombre (non nul pour la multiplication et la division).</p>
<div class="box ex"><b>Exemple</b>$3x-5=x+7 \iff 3x-x=7+5 \iff 2x=12 \iff x=6$. On écrit $S=\{6\}$.</div>

<h3>2. Équations $x^2=a$ et $\frac{a}{x}=b$</h3>
<div class="box prop"><b>Propriété</b>
<ul><li>Si $a>0$ : $x^2=a$ a <b>deux</b> solutions, $\sqrt a$ et $-\sqrt a$.</li>
<li>Si $a=0$ : une seule solution, $0$.</li>
<li>Si $a<0$ : <b>aucune</b> solution (un carré est toujours positif).</li></ul></div>
<div class="box ex"><b>Exemple</b>$\dfrac{12}{x}=3$ (avec $x\neq0$) $\iff 12=3x\iff x=4$.</div>

<h3>3. Équation produit nul</h3>
<div class="box prop"><b>Propriété</b>Un produit est nul si et seulement si l’un au moins de ses facteurs est nul : $A\times B=0\iff A=0$ ou $B=0$.</div>
<div class="box ex"><b>Exemple</b>$(2x-1)(x+3)=0 \iff 2x-1=0$ ou $x+3=0 \iff x=\frac12$ ou $x=-3$. $S=\{-3\,;\frac12\}$.</div>

<h3>4. Équation quotient</h3>
<div class="box prop"><b>Propriété</b>Un quotient est nul si et seulement si son numérateur est nul <b>et</b> son dénominateur ne l’est pas : $\dfrac AB=0\iff A=0$ et $B\neq0$. Les valeurs qui annulent le dénominateur sont des <b>valeurs interdites</b>.</div>

<h3>5. Règles sur les inégalités</h3>
<div class="box retenir"><b>À retenir</b>
<ul><li>Ajouter ou soustraire un même nombre aux deux membres <b>conserve</b> le sens : $a<b\Rightarrow a+c<b+c$.</li>
<li>Multiplier ou diviser par un nombre <b>strictement positif</b> <b>conserve</b> le sens.</li>
<li>Multiplier ou diviser par un nombre <b>strictement négatif</b> <b>change</b> le sens : $a<b\Rightarrow -2a>-2b$.</li>
<li>On peut additionner deux inégalités de même sens : $a<b$ et $c<d\Rightarrow a+c<b+d$.</li></ul></div>
<p>Lien avec les fonctions : la fonction $x\mapsto kx$ est croissante si $k>0$ (elle conserve l’ordre) et décroissante si $k<0$ (elle inverse l’ordre).</p>

<h3>6. Inéquations du premier degré</h3>
<div class="box ex"><b>Exemple</b>$-2x+6\ge0\iff -2x\ge-6\iff x\le3$ (on divise par $-2<0$, on change le sens). $S=\,]-\infty\,;3]$.<div class="nl" data-i="-inf,3,],]"></div></div>

<h3>7. Signe de $ax+b$ et tableaux de signes</h3>
<div class="box prop"><b>Signe de $ax+b$</b> ($a\neq0$)<br>$ax+b$ s’annule en $x=-\frac ba$. Il est <b>du signe de $a$ à droite</b> de cette valeur, et du signe contraire à gauche.</div>
<p>Pour étudier le signe d’un produit ou d’un quotient, on fait un tableau avec une ligne par facteur, puis on applique la règle des signes colonne par colonne.</p>
<div class="box ex"><b>Exemple</b>Signe de $(x+3)(x-2)$ :""" + TS1 + r"""
Donc $(x+3)(x-2)<0 \iff x\in\,]-3\,;2[$.</div>
<p>Pour un quotient, on met une <b>double barre ‖</b> sous la valeur interdite (le quotient n’existe pas).</p>
""",
pieges=[
 r"Quand on multiplie ou divise une inégalité par un nombre <b>négatif</b>, on change le sens. C’est l’erreur la plus fréquente !",
 r"$x^2=9$ a <b>deux</b> solutions : $3$ et $-3$. Ne pas oublier la solution négative.",
 r"Ne jamais diviser par $x$ pour résoudre $x^2=5x$ : on perdrait la solution $x=0$. On factorise : $x(x-5)=0$.",
 r"Dans une équation quotient, il faut vérifier que la solution n’est pas une valeur interdite.",
 r"Dans un tableau de signes, une valeur interdite n’est jamais incluse dans l’ensemble des solutions : crochet ouvert.",
],
methodes=[
dict(t="Résoudre une équation du premier degré", html=r"""
<div class="step"><span>1</span><div>Développe et réduis chaque membre si besoin.</div></div>
<div class="step"><span>2</span><div>Regroupe les termes en $x$ d’un côté, les nombres de l’autre.</div></div>
<div class="step"><span>3</span><div>Divise par le coefficient de $x$ et conclus avec $S=\{\dots\}$.</div></div>
<div class="box ex"><b>Exemple</b>$2(x-3)=5x+9\iff 2x-6=5x+9\iff -3x=15\iff x=-5$.</div>
"""),
dict(t="Résoudre une équation produit nul", html=r"""
<div class="step"><span>1</span><div>Mets tout d’un seul côté pour avoir « $\dots=0$ ».</div></div>
<div class="step"><span>2</span><div>Factorise (facteur commun ou identité remarquable).</div></div>
<div class="step"><span>3</span><div>Écris « un produit est nul si et seulement si l’un de ses facteurs est nul », puis résous chaque petite équation.</div></div>
<div class="box ex"><b>Exemple</b>$x^2=5x\iff x^2-5x=0\iff x(x-5)=0\iff x=0$ ou $x=5$.<br>$4x^2-9=0\iff(2x-3)(2x+3)=0\iff x=\frac32$ ou $x=-\frac32$.</div>
"""),
dict(t="Résoudre une équation quotient", html=r"""
<div class="step"><span>1</span><div>Cherche la ou les valeurs interdites (dénominateur nul).</div></div>
<div class="step"><span>2</span><div>Résous « numérateur $=0$ ».</div></div>
<div class="step"><span>3</span><div>Élimine les solutions qui sont des valeurs interdites.</div></div>
<div class="box ex"><b>Exemple</b>$\dfrac{x-4}{x+1}=0$ : valeur interdite $-1$. $x-4=0\iff x=4$, et $4\neq-1$. $S=\{4\}$.</div>
"""),
dict(t="Résoudre une inéquation du premier degré", html=r"""
<p>Même méthode qu’une équation, mais <b>à chaque division par un négatif, on change le sens</b>. On donne la réponse sous forme d’intervalle.</p>
<div class="box ex"><b>Exemple</b>$4-3x>10\iff-3x>6\iff x<-2$. $S=\,]-\infty\,;-2[$.</div>
"""),
dict(t="Utiliser un tableau de signes", html=r"""
<div class="step"><span>1</span><div>Écris l’expression sous forme de produit ou de quotient de facteurs du premier degré (on factorise si besoin).</div></div>
<div class="step"><span>2</span><div>Cherche la valeur qui annule chaque facteur et range ces valeurs dans l’ordre sur la ligne des $x$.</div></div>
<div class="step"><span>3</span><div>Remplis le signe de chaque facteur ($ax+b$ a le signe de $a$ à droite de son zéro).</div></div>
<div class="step"><span>4</span><div>Dernière ligne : règle des signes. Mets 0 où le produit s’annule, ‖ aux valeurs interdites.</div></div>
<div class="box ex"><b>Exemple</b>Résoudre $\dfrac{2x-4}{x+1}\ge0$. Zéros : $2$ (numérateur) et $-1$ (valeur interdite).""" + TS2 + r"""
$S=\,]-\infty\,;-1[\,\cup\,[2\,;+\infty[$ : on prend les $+$ et le 0 en $x=2$, mais pas $-1$ (interdit).</div>
"""),
dict(t="Modéliser un problème par une inéquation", html=r"""
<div class="step"><span>1</span><div>Choisis l’inconnue et précise ce qu’elle représente (avec l’unité).</div></div>
<div class="step"><span>2</span><div>Traduis chaque phrase en expression, puis la question en inéquation.</div></div>
<div class="step"><span>3</span><div>Résous puis <b>réponds à la question par une phrase</b>, en tenant compte du contexte (nombre entier ? positif ?).</div></div>
<div class="box ex"><b>Exemple</b>Location A : 20 € + 0,50 €/km. Location B : 35 € + 0,20 €/km. Pour $x$ km, B est moins chère si $35+0{,}2x<20+0{,}5x\iff15<0{,}3x\iff x>50$. B est plus intéressante au-delà de 50 km.</div>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"Résous $3x-5=x+7$.",fields=["$x=$"],a=[6],sol=r"$3x-x=7+5$, $2x=12$, $x=6$."),
dict(lvl=1,type="qcm",q=r"On sait que $x<4$. Alors :",opts=[r"$-2x>-8$",r"$-2x<-8$",r"$-2x>8$",r"$-2x<8$"],a=0,sol=r"On multiplie par $-2$, négatif : le sens change. $-2x>-8$."),
dict(lvl=1,type="num",q=r"Résous $x^2=49$.",fields=["Plus petite solution","Plus grande solution"],a=[-7,7],sol=r"$49>0$ : deux solutions, $-\sqrt{49}=-7$ et $\sqrt{49}=7$."),
dict(lvl=1,type="vf",q=r"L’équation $x^2=-9$ a deux solutions.",a=False,sol=r"Faux : un carré est toujours positif ou nul, il ne peut pas valoir $-9$. Aucune solution."),
dict(lvl=2,type="num",q=r"Résous $(2x-1)(x+3)=0$.",fields=["Plus petite solution","Plus grande solution"],a=[-3,0.5],sol=r"Produit nul : $2x-1=0$ ou $x+3=0$, donc $x=\frac12$ ou $x=-3$."),
dict(lvl=2,type="qcm",q=r"L’ensemble des solutions de $-2x+6\ge0$ est :",opts=[r"$]-\infty\,;3]$",r"$[3\,;+\infty[$",r"$]-\infty\,;-3]$",r"$]-\infty\,;3[$"],a=0,hint=r"Attention en divisant par $-2$.",sol=r"$-2x\ge-6\iff x\le3$ (division par $-2$ : on change le sens)."),
dict(lvl=2,type="num",q=r"Résous $\dfrac{x-4}{x+1}=0$.",fields=["$x=$"],a=[4],sol=r"Valeur interdite : $-1$. Numérateur nul : $x=4$, qui n’est pas interdit."),
dict(lvl=2,type="num",q=r"Résous $x^2=5x$.",fields=["Plus petite solution","Plus grande solution"],a=[0,5],hint=r"Ne divise pas par $x$ : factorise !",sol=r"$x^2-5x=0\iff x(x-5)=0\iff x=0$ ou $x=5$."),
dict(lvl=2,type="num",q=r"Résous $\dfrac{12}{x}=3$.",fields=["$x=$"],a=[4],sol=r"$x\neq0$ ; $12=3x$ donc $x=4$."),
dict(lvl=2,type="qcm",q=r"L’ensemble des solutions de $(x-2)(x+3)<0$ est :",opts=[r"$]-3\,;2[$",r"$]-\infty\,;-3[\,\cup\,]2\,;+\infty[$",r"$[-3\,;2]$",r"$]2\,;+\infty[$"],a=0,sol=r"Tableau de signes :"+TS1.replace("(x+3)(x-2)","\\text{produit}")+r"Le produit est strictement négatif entre $-3$ et $2$, bornes exclues."),
dict(lvl=3,type="qcm",q=r"L’ensemble des solutions de $\dfrac{2x-4}{x+1}\ge0$ est :",opts=[r"$]-\infty\,;-1[\,\cup\,[2\,;+\infty[$",r"$]-\infty\,;-1]\,\cup\,[2\,;+\infty[$",r"$[-1\,;2]$",r"$]-1\,;2]$"],a=0,sol=TS2+r"On garde les $+$ et le $0$ (en 2), mais $-1$ est interdit : crochet ouvert."),
dict(lvl=3,type="num",q=r"Location A : 20 € + 0,50 € par km. Location B : 35 € + 0,20 € par km. À partir de combien de km (strictement plus de…) la location B est-elle moins chère ?",a=50,sol=r"$35+0{,}2x<20+0{,}5x\iff15<0{,}3x\iff x>50$. Au-delà de 50 km."),
dict(lvl=3,type="num",q=r"Résous $(x+1)^2=16$.",fields=["Plus petite solution","Plus grande solution"],a=[-5,3],sol=r"$x+1=4$ ou $x+1=-4$, donc $x=3$ ou $x=-5$. (Ou : $(x+1)^2-16=0\iff(x+1-4)(x+1+4)=0$.)"),
dict(lvl=3,type="open",q=r"Résous $3(x-2)-(x+4)\le2x+1$. Que remarques-tu ?",sol=r"$3x-6-x-4\le2x+1\iff2x-10\le2x+1\iff-10\le1$. C’est toujours vrai, quel que soit $x$ : $S=\mathbb R$."),
],
bilan=dict(titre="Devoir bilan — Équations et inéquations",duree=55,calc=False,exos=[
dict(intro=r"<p>Résous les équations suivantes.</p>",qs=[
 dict(q=r"$5x-3=2x+9$",pts=1.5,sol=r"$3x=12$, $x=4$. $S=\{4\}$."),
 dict(q=r"$x^2=18$",pts=1.5,sol=r"$x=\sqrt{18}=3\sqrt2$ ou $x=-3\sqrt2$."),
 dict(q=r"$(3x+6)(5-x)=0$",pts=2,sol=r"Produit nul : $3x+6=0$ ou $5-x=0$ ; $x=-2$ ou $x=5$."),
 dict(q=r"$\dfrac{x+2}{x-3}=0$",pts=1.5,sol=r"Valeur interdite : 3. $x+2=0\iff x=-2\neq3$. $S=\{-2\}$."),
 dict(q=r"$x^2-4x=0$",pts=1.5,sol=r"$x(x-4)=0$ ; $x=0$ ou $x=4$."),
]),
dict(intro=r"<p>Inéquations.</p>",qs=[
 dict(q=r"Résous $4-3x>10$. Donne l’ensemble des solutions sous forme d’intervalle.",pts=2,sol=r"$-3x>6\iff x<-2$ (division par $-3$, sens changé). $S=\,]-\infty\,;-2[$."),
 dict(q=r"Dresse le tableau de signes de $(x+1)(4-2x)$.",pts=3,sol=r"Zéros : $-1$ et $2$. $4-2x$ a le signe de $-2$ (négatif) à droite de 2."+TS3),
 dict(q=r"En déduire les solutions de $(x+1)(4-2x)\ge0$.",pts=2,sol=r"$S=[-1\,;2]$ (on garde les $+$ et les zéros)."),
]),
dict(intro=r"<p>Un club de sport propose deux tarifs. Tarif A : 15 € la séance. Tarif B : abonnement de 90 € par an, puis 6 € la séance.</p>",qs=[
 dict(q=r"Calcule le coût de 8 séances avec chaque tarif.",pts=1,sol=r"A : $8\times15=120$ €. B : $90+8\times6=138$ €."),
 dict(q=r"On note $n$ le nombre de séances. Exprime le coût de chaque tarif en fonction de $n$, puis écris l’inéquation qui traduit « le tarif B est plus avantageux ».",pts=2,sol=r"A : $15n$ ; B : $90+6n$. B plus avantageux : $90+6n<15n$."),
 dict(q=r"Résous cette inéquation et conclus par une phrase.",pts=2,sol=r"$90<9n\iff n>10$. Le tarif B est plus avantageux à partir de 11 séances."),
]),
]),
)
