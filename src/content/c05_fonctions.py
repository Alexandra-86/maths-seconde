G1 = r"""<div class="g" data-x="-3,5" data-y="-5,6" data-f="x*x-2*x-3|Cf|0" data-alt="Courbe de f"></div>"""
G1k = r"""<div class="g" data-x="-3,5" data-y="-5,6" data-f="x*x-2*x-3|Cf|0;-3+0*x|y = −3|1" data-p="0,-3,;2,-3," data-alt="Courbe de f et droite y=-3"></div>"""
G2 = r"""<div class="g" data-x="-3,4" data-y="-1,8" data-f="x*x+1|Cf|0;x+3|Cg|1" data-p="-1,2,;2,5," data-alt="Courbes de f et g"></div>"""
GB = r"""<div class="g" data-x="-3,4" data-y="-5,4" data-f="(x>=-2&&x<=3)?-x*x+x+2:NaN|Cg|0;-x+2|h|1" data-p="-2,-4,;3,-4," data-alt="Courbe de g sur [-2;3] et droite h"></div>"""

CH = dict(
id="fonctions", part="fonctions",
title="Généralités sur les fonctions",
sub="Image, antécédent · ensemble de définition · courbe · résolutions graphiques · parité",
objectifs=[
 "Calculer une image ; chercher un antécédent par le calcul.",
 "Déterminer l’ensemble de définition d’une fonction (quotient, racine carrée).",
 "Savoir qu’un point $M(x\\,;y)$ est sur la courbe de $f$ si et seulement si $y=f(x)$.",
 "Lire graphiquement des images et des antécédents.",
 "Résoudre graphiquement $f(x)=k$, $f(x)<k$, $f(x)=g(x)$ et $f(x)<g(x)$.",
 "Reconnaître une fonction paire ou impaire, par le calcul et sur la courbe.",
 "Modéliser une situation par une fonction.",
],
fiche=r"""
<h3>1. Notion de fonction</h3>
<div class="box def"><b>Définition</b>Une <b>fonction</b> $f$ associe à chaque nombre $x$ d’un ensemble $D$ <b>un unique</b> nombre noté $f(x)$. On note $f : x\mapsto f(x)$.
<ul><li>$f(x)$ est l’<b>image</b> de $x$ par $f$ (il y en a toujours une seule).</li>
<li>Si $f(a)=b$, on dit que $a$ est <b>un antécédent</b> de $b$. Un nombre peut avoir 0, 1 ou plusieurs antécédents.</li></ul></div>
<div class="box ex"><b>Exemple</b>$f(x)=x^2-3$. L’image de $2$ est $f(2)=4-3=1$. Les antécédents de $1$ sont les solutions de $x^2-3=1$, soit $x^2=4$ : $2$ et $-2$.</div>

<h3>2. Ensemble de définition</h3>
<div class="box def"><b>Définition</b>L’<b>ensemble de définition</b> $\mathcal D_f$ est l’ensemble des réels $x$ pour lesquels on peut calculer $f(x)$.</div>
<div class="box retenir"><b>Les deux interdits en Seconde</b>
<ul><li>On ne divise <b>jamais par 0</b> : $\dfrac{1}{x-2}$ existe si $x\neq2$. $\mathcal D=\mathbb R\setminus\{2\}=\,]-\infty\,;2[\,\cup\,]2\,;+\infty[$.</li>
<li>On ne prend pas la <b>racine d’un négatif</b> : $\sqrt{x+1}$ existe si $x+1\ge0$, soit $x\ge-1$. $\mathcal D=[-1\,;+\infty[$.</li></ul>
Dans un problème concret, le contexte limite aussi $\mathcal D$ (une longueur est positive…).</div>

<h3>3. Courbe représentative</h3>
<div class="box def"><b>Définition</b>Dans un repère, la <b>courbe représentative</b> $\mathcal C_f$ est l’ensemble des points $M(x\,;y)$ tels que $x\in\mathcal D_f$ et $y=f(x)$. On dit que $y=f(x)$ est une <b>équation</b> de la courbe.</div>
<div class="box retenir"><b>À retenir</b>$M(x_M\,;y_M)\in\mathcal C_f \iff y_M=f(x_M)$. Sur la courbe : l’abscisse se lit sur l’axe horizontal (les $x$), l’ordonnée $f(x)$ sur l’axe vertical.</div>
<p>Exemple : la courbe de $f(x)=x^2-2x-3$.</p>""" + G1 + r"""
<ul><li><b>Image</b> de $4$ : on part de $4$ sur l’axe des abscisses, on monte jusqu’à la courbe, on lit l’ordonnée : $f(4)=5$.</li>
<li><b>Antécédents</b> de $0$ : on part de $0$ sur l’axe des ordonnées, on cherche les points de la courbe à cette hauteur, on lit leurs abscisses : $-1$ et $3$.</li></ul>

<h3>4. Résolutions graphiques</h3>
<div class="box prop"><b>Méthodes</b>
<ul><li>Les solutions de $f(x)=k$ sont les <b>abscisses</b> des points d’intersection de $\mathcal C_f$ et de la droite horizontale $y=k$.</li>
<li>Les solutions de $f(x)<k$ sont les abscisses des points de $\mathcal C_f$ situés <b>strictement en dessous</b> de cette droite.</li>
<li>Les solutions de $f(x)=g(x)$ sont les abscisses des points d’intersection de $\mathcal C_f$ et $\mathcal C_g$.</li>
<li>Les solutions de $f(x)<g(x)$ sont les abscisses des points où $\mathcal C_f$ est <b>en dessous</b> de $\mathcal C_g$.</li></ul></div>
""" + G1k + r"""
<p>Ici $f(x)=-3$ a pour solutions $0$ et $2$ ; $f(x)<-3$ a pour solutions $]0\,;2[$.</p>

<h3>5. Parité</h3>
<div class="box def"><b>Définitions</b> (sur un ensemble $\mathcal D$ symétrique par rapport à 0)
<ul><li>$f$ est <b>paire</b> si $f(-x)=f(x)$ pour tout $x$ : sa courbe est <b>symétrique par rapport à l’axe des ordonnées</b>. Exemples : $x^2$, $|x|$.</li>
<li>$f$ est <b>impaire</b> si $f(-x)=-f(x)$ pour tout $x$ : sa courbe est <b>symétrique par rapport à l’origine O</b>. Exemples : $x^3$, $\frac1x$, $x$.</li></ul>
Beaucoup de fonctions ne sont ni paires ni impaires (par exemple $x+1$).</div>
<div class="g" data-x="-3,3" data-y="-3,4" data-f="x*x|paire : x²|0;x*x*x|impaire : x³|1" data-alt="x carré (paire) et x cube (impaire)"></div>
""",
pieges=[
 r"L’image se lit sur l’axe des <b>ordonnées</b> (vertical), l’antécédent sur l’axe des <b>abscisses</b> (horizontal). Ne pas inverser !",
 r"Les solutions d’une équation $f(x)=k$ sont des <b>abscisses</b> (des valeurs de $x$), pas des points.",
 r"« $f(x)<k$ » : on regarde où la courbe est en dessous de la droite, puis on donne les $x$ correspondants sous forme d’intervalle(s).",
 r"Pour montrer qu’une fonction n’est <b>pas</b> paire, un seul contre-exemple suffit : $f(-1)\neq f(1)$. Mais pour montrer qu’elle est paire, il faut un calcul avec $x$ quelconque.",
 r"$f(-x)$ n’est pas $-f(x)$ : pour $f(x)=x^2+x$, $f(-x)=x^2-x$ alors que $-f(x)=-x^2-x$.",
],
methodes=[
dict(t="Calculer une image et chercher un antécédent", html=r"""
<p>$f(x)=2x^2-3$.</p>
<div class="step"><span>1</span><div><b>Image de $-2$</b> : on remplace $x$ par $(-2)$, <b>avec des parenthèses</b> : $f(-2)=2\times(-2)^2-3=2\times4-3=5$.</div></div>
<div class="step"><span>2</span><div><b>Antécédents de 5</b> : on résout $f(x)=5$ : $2x^2-3=5\iff x^2=4\iff x=2$ ou $x=-2$.</div></div>
"""),
dict(t="Déterminer un ensemble de définition", html=r"""
<div class="step"><span>1</span><div>Repère les dénominateurs et les racines carrées.</div></div>
<div class="step"><span>2</span><div>Écris les conditions : dénominateur $\neq0$, nombre sous la racine $\ge0$.</div></div>
<div class="step"><span>3</span><div>Résous et écris $\mathcal D_f$ avec des intervalles.</div></div>
<div class="box ex"><b>Exemples</b>$f(x)=\dfrac{3}{2x-6}$ : $2x-6\neq0\iff x\neq3$. $\mathcal D_f=\mathbb R\setminus\{3\}$.<br>$g(x)=\sqrt{4-2x}$ : $4-2x\ge0\iff x\le2$. $\mathcal D_g=\,]-\infty\,;2]$.</div>
"""),
dict(t="Savoir si un point est sur une courbe", html=r"""
<p>On calcule l’image de l’abscisse du point et on compare avec son ordonnée.</p>
<div class="box ex"><b>Exemple</b>$f(x)=x^2+1$. $A(2\,;5)$ : $f(2)=5=y_A$ donc $A\in\mathcal C_f$. $B(-1\,;3)$ : $f(-1)=2\neq3$ donc $B\notin\mathcal C_f$.</div>
"""),
dict(t=r"Résoudre graphiquement $f(x)=g(x)$ et $f(x)\le g(x)$", html=r"""
<p>$f(x)=x^2+1$ (bleu) et $g(x)=x+3$ (rouge).</p>""" + G2 + r"""
<div class="step"><span>1</span><div>Repère les points d’intersection : $(-1\,;2)$ et $(2\,;5)$.</div></div>
<div class="step"><span>2</span><div>$f(x)=g(x)$ : on garde les <b>abscisses</b> : $S=\{-1\,;2\}$.</div></div>
<div class="step"><span>3</span><div>$f(x)\le g(x)$ : la courbe bleue est en dessous (ou sur) la rouge entre $-1$ et $2$ : $S=[-1\,;2]$.</div></div>
<p>Vérification par le calcul : $x^2+1=x+3\iff x^2-x-2=0\iff(x-2)(x+1)=0$.</p>
"""),
dict(t="Étudier la parité", html=r"""
<div class="step"><span>1</span><div>Vérifie que $\mathcal D_f$ est symétrique par rapport à 0.</div></div>
<div class="step"><span>2</span><div>Calcule $f(-x)$ en remplaçant $x$ par $(-x)$, puis simplifie.</div></div>
<div class="step"><span>3</span><div>Compare à $f(x)$ (paire) et à $-f(x)$ (impaire).</div></div>
<div class="box ex"><b>Exemples</b>
<ul><li>$f(x)=x^3-3x$ : $f(-x)=(-x)^3-3(-x)=-x^3+3x=-(x^3-3x)=-f(x)$ : <b>impaire</b>.</li>
<li>$g(x)=x^2+1$ : $g(-x)=(-x)^2+1=x^2+1=g(x)$ : <b>paire</b>.</li>
<li>$h(x)=x+1$ : $h(1)=2$ et $h(-1)=0$ : $h(-1)\neq h(1)$ et $h(-1)\neq-h(1)$, ni paire ni impaire.</li></ul></div>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"$f(x)=2x^2-3$. Calcule $f(-2)$.",a=5,sol=r"$2\times(-2)^2-3=2\times4-3=5$."),
dict(lvl=1,type="num",q=r"$f(x)=2x^2-3$. Trouve les antécédents de $5$.",fields=["Plus petit","Plus grand"],a=[-2,2],sol=r"$2x^2-3=5\iff x^2=4\iff x=-2$ ou $x=2$."),
dict(lvl=1,type="qcm",q=r"L’ensemble de définition de $f(x)=\dfrac{1}{x-2}$ est :",opts=[r"$\mathbb R\setminus\{2\}$",r"$\mathbb R$",r"$]2\,;+\infty[$",r"$[2\,;+\infty[$"],a=0,sol=r"On ne peut pas diviser par 0 : $x-2\neq0$, donc $x\neq2$."),
dict(lvl=1,type="qcm",q=r"L’ensemble de définition de $f(x)=\sqrt{x+1}$ est :",opts=[r"$[-1\,;+\infty[$",r"$]-1\,;+\infty[$",r"$\mathbb R$",r"$[1\,;+\infty[$"],a=0,sol=r"$x+1\ge0\iff x\ge-1$ ($\sqrt0=0$ existe, donc $-1$ est inclus)."),
dict(lvl=1,type="vf",q=r"Le point $A(2\,;5)$ appartient à la courbe de $f(x)=x^2+1$.",a=True,sol=r"$f(2)=4+1=5=y_A$."),
dict(lvl=2,type="num",q=r"Voici la courbe d’une fonction $f$. Lis $f(4)$." + G1,a=5,sol=r"On part de $x=4$, on monte à la courbe, on lit l’ordonnée : $5$."),
dict(lvl=2,type="num",q=r"Avec la même courbe, résous graphiquement $f(x)=0$." + G1,fields=["Plus petite solution","Plus grande solution"],a=[-1,3],sol=r"La courbe coupe l’axe des abscisses ($y=0$) en $x=-1$ et $x=3$."),
dict(lvl=2,type="qcm",q=r"Avec la même courbe, l’ensemble des solutions de $f(x)<0$ est :",opts=[r"$]-1\,;3[$",r"$[-1\,;3]$",r"$]-\infty\,;-1[\,\cup\,]3\,;+\infty[$",r"$]-4\,;0[$"],a=0,sol=r"La courbe est strictement sous l’axe des abscisses pour $x$ entre $-1$ et $3$ (exclus, car en ces points $f(x)=0$)."),
dict(lvl=2,type="qcm",q=r"$f(x)=x^2+1$ (bleu) et $g(x)=x+3$ (rouge). Les solutions de $f(x)=g(x)$ sont :" + G2,opts=[r"$\{-1\,;2\}$",r"$\{2\,;5\}$",r"$\{1\,;2\}$",r"$\{-1\,;3\}$"],a=0,sol=r"On lit les <b>abscisses</b> des points d’intersection : $-1$ et $2$ (et non leurs ordonnées 2 et 5)."),
dict(lvl=2,type="qcm",q=r"Avec les mêmes courbes, les solutions de $f(x)\le g(x)$ sont :",opts=[r"$[-1\,;2]$",r"$]-1\,;2[$",r"$]-\infty\,;-1]\,\cup\,[2\,;+\infty[$",r"$[2\,;5]$"],a=0,sol=r"La courbe de $f$ est en dessous de celle de $g$ entre $-1$ et $2$, bornes incluses (inégalité large)."),
dict(lvl=2,type="qcm",q=r"La fonction $f(x)=x^3-3x$ est :",opts=["impaire","paire","ni paire ni impaire"],a=0,sol=r"$f(-x)=-x^3+3x=-f(x)$."),
dict(lvl=3,type="qcm",q=r"L’ensemble de définition de $f(x)=\sqrt{4-2x}$ est :",opts=[r"$]-\infty\,;2]$",r"$[2\,;+\infty[$",r"$]-\infty\,;2[$",r"$]-\infty\,;-2]$"],a=0,hint=r"Résous $4-2x\ge0$ (attention à la division par un négatif).",sol=r"$4-2x\ge0\iff-2x\ge-4\iff x\le2$."),
dict(lvl=3,type="open",q=r"Démontre que la fonction $f(x)=\dfrac{x^2}{x^2+1}$ est paire.",sol=r"$x^2+1>0$ pour tout $x$, donc $\mathcal D_f=\mathbb R$, symétrique. $f(-x)=\dfrac{(-x)^2}{(-x)^2+1}=\dfrac{x^2}{x^2+1}=f(x)$ : $f$ est paire."),
dict(lvl=3,type="num",q=r"Un rectangle a un périmètre de 20 cm. On note $x$ sa largeur (en cm). Son aire est $A(x)=x(10-x)$. Calcule $A(3)$ (en cm²).",a=21,sol=r"La demi-somme largeur + longueur vaut 10, donc la longueur est $10-x$. $A(3)=3\times7=21$ cm²."),
],
bilan=dict(titre="Devoir bilan — Généralités sur les fonctions",duree=55,calc=True,exos=[
dict(intro=r"<p>On considère la fonction $f$ définie sur $\mathbb R$ par $f(x)=x^2-4x+1$.</p>",qs=[
 dict(q=r"Calcule $f(0)$ et $f(-1)$.",pts=1,sol=r"$f(0)=1$ ; $f(-1)=1+4+1=6$."),
 dict(q=r"Le point $A(3\,;-2)$ appartient-il à la courbe de $f$ ?",pts=1.5,sol=r"$f(3)=9-12+1=-2=y_A$ : oui."),
 dict(q=r"Détermine par le calcul les antécédents de $1$.",pts=2,sol=r"$x^2-4x+1=1\iff x^2-4x=0\iff x(x-4)=0\iff x=0$ ou $x=4$."),
 dict(q=r"La fonction $f$ est-elle paire ? Justifie.",pts=1.5,sol=r"$f(1)=-2$ et $f(-1)=6$ : $f(-1)\neq f(1)$, donc $f$ n’est pas paire."),
]),
dict(intro=r"<p>On donne la courbe d’une fonction $g$ définie sur $[-2\,;3]$ (en bleu) et la droite représentant $h(x)=-x+2$ (en rouge).</p>" + GB,qs=[
 dict(q=r"Quel est l’ensemble de définition de $g$ ?",pts=1,sol=r"$[-2\,;3]$."),
 dict(q=r"Lis $g(0)$ et $g(-1)$.",pts=1.5,sol=r"$g(0)=2$ ; $g(-1)=0$."),
 dict(q=r"Quels sont les antécédents de $-4$ par $g$ ?",pts=1.5,sol=r"$-2$ et $3$."),
 dict(q=r"Résous graphiquement $g(x)\ge0$.",pts=2,sol=r"La courbe est au-dessus de l’axe des abscisses (ou dessus) pour $x\in[-1\,;2]$."),
 dict(q=r"Résous graphiquement $g(x)=h(x)$, puis $g(x)>h(x)$.",pts=2,sol=r"Intersections en $x=0$ et $x=2$ : $S=\{0\,;2\}$. $g(x)>h(x)$ : la courbe bleue est au-dessus de la rouge sur $]0\,;2[$."),
]),
dict(intro=r"<p>Ensembles de définition et modélisation.</p>",qs=[
 dict(q=r"Donne l’ensemble de définition de a) $u(x)=\dfrac{3}{2x-6}$ ; b) $v(x)=\sqrt{5-x}$.",pts=2,sol=r"a) $2x-6\neq0\iff x\neq3$ : $\mathbb R\setminus\{3\}$. b) $5-x\ge0\iff x\le5$ : $]-\infty\,;5]$."),
 dict(q=r"On découpe un carré de côté $x$ cm à chaque coin d’une plaque carrée de 20 cm de côté, puis on replie pour faire une boîte sans couvercle. Dans quel intervalle $x$ peut-il varier ?",pts=1,sol=r"Il faut $x>0$ et $20-2x>0$, soit $x\in\,]0\,;10[$."),
 dict(q=r"Montre que le volume de la boîte est $V(x)=x(20-2x)^2$.",pts=1.5,sol=r"Le fond est un carré de côté $20-2x$ et la hauteur vaut $x$ : $V=(20-2x)^2\times x$."),
 dict(q=r"Calcule $V(2)$ et $V(5)$.",pts=1.5,sol=r"$V(2)=2\times16^2=512$ cm³ ; $V(5)=5\times10^2=500$ cm³."),
]),
]),
)
