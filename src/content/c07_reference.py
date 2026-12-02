def tv(xs, ys, arrows, pos):
    head = "".join(f"<td>{x}</td>" + ("<td></td>" if i < len(xs) - 1 else "") for i, x in enumerate(xs))
    row = ""
    for i, y in enumerate(ys):
        row += f'<td class="{pos[i]}">{y}</td>'
        if i < len(arrows): row += f'<td class="{"up" if arrows[i]=="u" else "dn"}">{"↗" if arrows[i]=="u" else "↘"}</td>'
    return f'<table class="tv"><tr><th>$x$</th>{head}</tr><tr class="f"><th>$f(x)$</th>{row}</tr></table>'

TV_CARRE = tv([r"$-\infty$", "$0$", r"$+\infty$"], ["", "$0$", ""], "du", ["top", "bot", "top"])
TV_INV = r"""<table class="tv"><tr><th>$x$</th><td>$-\infty$</td><td></td><td class="bl">$0$</td><td></td><td>$+\infty$</td></tr>
<tr class="f"><th>$\frac1x$</th><td class="top"></td><td class="dn">↘</td><td class="bl"></td><td class="dn">↘</td><td class="bot"></td></tr></table>"""

CH = dict(
id="reference", part="fonctions",
title="Fonctions de référence",
sub="Affine · carré · inverse · racine carrée · cube · valeur absolue",
objectifs=[
 "Pour une fonction affine $x\\mapsto mx+p$ : interpréter $m$ (pente, taux d’accroissement) et $p$ (ordonnée à l’origine) ; trouver $m$ et $p$ à partir de deux points.",
 "Connaître la définition, la courbe, la parité, le signe et les variations des fonctions carré, inverse, racine carrée, cube et valeur absolue.",
 "Démontrer les variations des fonctions carré, inverse et racine carrée.",
 "Résoudre $f(x)=k$ et $f(x)<k$ pour ces fonctions, graphiquement et par le calcul.",
 "Comparer des nombres et encadrer une image à l’aide des variations.",
 "Connaître les positions relatives des courbes de $x$, $x^2$ et $x^3$ sur $[0\\,;+\\infty[$.",
],
fiche=r"""
<h3>1. Fonctions affines</h3>
<div class="box def"><b>Définition</b>$f(x)=mx+p$. Sa courbe est une <b>droite</b>.
<ul><li>$p=f(0)$ est l’<b>ordonnée à l’origine</b> (là où la droite coupe l’axe vertical).</li>
<li>$m$ est le <b>coefficient directeur</b> (la pente) : quand $x$ augmente de 1, $f(x)$ augmente de $m$. C’est le <b>taux d’accroissement</b> : $m=\dfrac{f(b)-f(a)}{b-a}$ pour tous $a\neq b$.</li>
<li>Si $p=0$, $f$ est <b>linéaire</b> (situation de proportionnalité). Si $m=0$, $f$ est constante.</li></ul></div>
<div class="g" data-x="-3,4" data-y="-3,5" data-f="2*x+1|y = 2x + 1|0;-0.5*x+3|y = −0,5x + 3|1" data-alt="Deux droites"></div>
<p>Croissante si $m>0$, décroissante si $m<0$. Elle s’annule en $-\frac pm$ et a le signe de $m$ à droite de ce point.</p>

<h3>2. Fonction carré : $x\mapsto x^2$</h3>
<div class="box prop"><b>Propriétés</b>Définie sur $\mathbb R$, toujours positive ($x^2\ge0$). Sa courbe est une <b>parabole</b> de sommet $O$. Elle est <b>paire</b> (symétrie par rapport à l’axe des ordonnées). Décroissante sur $]-\infty\,;0]$, croissante sur $[0\,;+\infty[$. Minimum $0$ en $x=0$.</div>
<div class="g" data-x="-3,3" data-y="-1,6" data-f="x*x|x²|0" data-alt="Parabole"></div>""" + TV_CARRE + r"""
<details class="demo"><summary>Démonstration des variations</summary>
<p>Soient $a<b$. $b^2-a^2=(b-a)(b+a)$ avec $b-a>0$.</p>
<p>Sur $[0\,;+\infty[$ : $b+a>0$, donc $b^2-a^2>0$, soit $a^2<b^2$ : croissante.</p>
<p>Sur $]-\infty\,;0]$ : $b+a<0$, donc $b^2-a^2<0$, soit $a^2>b^2$ : décroissante.</p></details>

<h3>3. Fonction inverse : $x\mapsto\frac1x$</h3>
<div class="box prop"><b>Propriétés</b>Définie sur $\mathbb R^*=\,]-\infty\,;0[\,\cup\,]0\,;+\infty[$ (pas en 0). Sa courbe est une <b>hyperbole</b>. Elle est <b>impaire</b> (symétrie de centre $O$). Elle est décroissante sur $]-\infty\,;0[$ <b>et</b> décroissante sur $]0\,;+\infty[$. $\frac1x$ a le signe de $x$.</div>
<div class="g" data-x="-4,4" data-y="-4,4" data-f="1/x|1/x|1" data-alt="Hyperbole"></div>""" + TV_INV + r"""
<details class="demo"><summary>Démonstration des variations sur $]0\,;+\infty[$</summary>
<p>Soient $0<a<b$. $\dfrac1b-\dfrac1a=\dfrac{a-b}{ab}$. Or $a-b<0$ et $ab>0$, donc $\dfrac1b-\dfrac1a<0$ : $\dfrac1b<\dfrac1a$. La fonction inverse est décroissante sur $]0\,;+\infty[$. (Même raisonnement sur $]-\infty\,;0[$ car $ab>0$ aussi.)</p></details>
<div class="box piege"><b>Attention !</b>On ne peut <b>pas</b> dire « décroissante sur $\mathbb R^*$ » : $-1<1$ mais $\frac1{-1}=-1<1=\frac11$.</div>

<h3>4. Fonction racine carrée : $x\mapsto\sqrt x$</h3>
<div class="box prop"><b>Propriétés</b>Définie sur $[0\,;+\infty[$, positive, <b>croissante</b> sur $[0\,;+\infty[$.</div>
<div class="g" data-x="-1,9" data-y="-1,4" data-f="Math.sqrt(x)|√x|3;x|y = x|2" data-alt="Racine carrée et droite y=x"></div>
<details class="demo"><summary>Démonstration de la croissance</summary>
<p>Soient $0\le a<b$. $\sqrt b-\sqrt a=\dfrac{(\sqrt b-\sqrt a)(\sqrt b+\sqrt a)}{\sqrt b+\sqrt a}=\dfrac{b-a}{\sqrt b+\sqrt a}>0$. Donc $\sqrt a<\sqrt b$.</p></details>

<h3>5. Fonction cube : $x\mapsto x^3$</h3>
<div class="box prop"><b>Propriétés</b>Définie sur $\mathbb R$, <b>impaire</b>, <b>croissante</b> sur $\mathbb R$. $x^3$ a le signe de $x$.</div>
<details class="demo"><summary>Démonstration de la croissance</summary>
<p>Soient $a<b$. On vérifie en développant que $b^3-a^3=(b-a)(b^2+ab+a^2)$.</p>
<p>Or $b^2+ab+a^2=\left(b+\frac a2\right)^2+\frac34a^2$ est une somme de carrés, positive, et elle ne peut être nulle que si $a=b=0$, ce qui est exclu. Comme $b-a>0$, on obtient $b^3-a^3>0$ : $a^3<b^3$.</p></details>
<div class="box retenir"><b>Positions relatives sur $[0\,;+\infty[$</b>
<ul><li>Sur $[0\,;1]$ : $x^3\le x^2\le x$ (exemple : $0{,}5^3=0{,}125<0{,}25<0{,}5$).</li>
<li>Sur $[1\,;+\infty[$ : $x\le x^2\le x^3$.</li></ul></div>
<div class="g" data-x="-0.2,1.6" data-y="-0.2,2" data-f="x|x|2;x*x|x²|0;x*x*x|x³|1" data-alt="x, x carré et x cube"></div>
<details class="demo"><summary>Démonstration : position de $x^2$ et $x^3$</summary>
<p>$x^3-x^2=x^2(x-1)$, et $x^2\ge0$. Donc $x^3-x^2$ a le signe de $x-1$ : négatif sur $[0\,;1]$ ($x^3\le x^2$), positif sur $[1\,;+\infty[$ ($x^3\ge x^2$).</p></details>

<h3>6. Fonction valeur absolue : $x\mapsto|x|$</h3>
<div class="box prop"><b>Propriétés</b>$|x|=x$ si $x\ge0$ et $|x|=-x$ si $x<0$. Définie sur $\mathbb R$, positive, <b>paire</b>. Décroissante sur $]-\infty\,;0]$, croissante sur $[0\,;+\infty[$. Sa courbe est formée de deux demi-droites.</div>
<div class="g" data-x="-4,4" data-y="-1,4" data-f="Math.abs(x)|∣x∣|2" data-alt="Valeur absolue"></div>
""",
pieges=[
 r"$x^2\le9$ a pour solutions $[-3\,;3]$, et non $]-\infty\,;3]$ : les négatifs comme $-5$ ont un carré plus grand que 9.",
 r"La fonction inverse n’est pas définie en 0, et elle n’est pas décroissante « sur $\mathbb R^*$ » d’un seul tenant.",
 r"Si $-3\le x\le1$, alors $x^2$ n’est pas entre $9$ et $1$ : il est entre $0$ et $9$, car l’intervalle contient 0 (là où la fonction carré change de sens).",
 r"Si $2\le x\le5$, alors $\frac15\le\frac1x\le\frac12$ : la fonction inverse est décroissante, les inégalités se retournent.",
 r"Sur $]0\,;1[$, élever au carré <b>diminue</b> le nombre : $0{,}5^2=0{,}25<0{,}5$.",
],
methodes=[
dict(t="Trouver une fonction affine à partir de deux points", html=r"""
<div class="step"><span>1</span><div>Calcule la pente : $m=\dfrac{f(b)-f(a)}{b-a}$.</div></div>
<div class="step"><span>2</span><div>Remplace dans $f(a)=ma+p$ pour trouver $p$.</div></div>
<div class="box ex"><b>Exemple</b>$f(-1)=5$ et $f(2)=-1$. $m=\dfrac{-1-5}{2-(-1)}=\dfrac{-6}{3}=-2$. Puis $5=-2\times(-1)+p$, donc $p=3$. $f(x)=-2x+3$.</div>
"""),
dict(t=r"Résoudre $x^2=k$, $x^2\le k$, $x^2\ge k$", html=r"""
<p>On trace la parabole et la droite horizontale $y=k$.</p>
<div class="g" data-x="-4,4" data-y="-1,8" data-f="x*x|x²|0;4+0*x|y = 4|1" data-p="-2,4,;2,4," data-alt="Parabole et y=4"></div>
<ul><li>$x^2=4\iff x=-2$ ou $x=2$.</li><li>$x^2\le4\iff x\in[-2\,;2]$ (parabole sous la droite).</li><li>$x^2>4\iff x\in\,]-\infty\,;-2[\,\cup\,]2\,;+\infty[$.</li><li>$x^2<-1$ : aucune solution.</li></ul>
"""),
dict(t="Résoudre avec la fonction inverse", html=r"""
<div class="box ex"><b>Exemple : $\frac1x<2$</b>Pour $x<0$ : $\frac1x<0<2$, c’est toujours vrai. Pour $x>0$ : $\frac1x<2\iff x>\frac12$ (la fonction inverse est décroissante sur $]0\,;+\infty[$, et $\frac1{1/2}=2$).<br>$S=\,]-\infty\,;0[\,\cup\,]\frac12\,;+\infty[$.</div>
<div class="g" data-x="-4,4" data-y="-4,4" data-f="1/x|1/x|1;2+0*x|y = 2|0" data-p="0.5,2," data-alt="Hyperbole et y=2"></div>
"""),
dict(t="Résoudre avec racine carrée et valeur absolue", html=r"""
<ul><li>$\sqrt x=5\iff x=25$. $\quad\sqrt x<3\iff0\le x<9$ (ne pas oublier $x\ge0$).</li>
<li>$|x|\le3\iff-3\le x\le3$. $\quad|x|>1\iff x<-1$ ou $x>1$.</li></ul>
"""),
dict(t="Comparer et encadrer avec les variations", html=r"""
<div class="step"><span>1</span><div>Repère la fonction en jeu et l’intervalle où se trouvent les nombres.</div></div>
<div class="step"><span>2</span><div>Applique : croissante → on garde l’ordre ; décroissante → on l’inverse. Si l’intervalle contient un changement de sens, découpe-le.</div></div>
<div class="box ex"><b>Exemples</b>
<ul><li>$-2{,}5<-2{,}4\le0$ et le carré est décroissant sur $]-\infty\,;0]$, donc $(-2{,}5)^2>(-2{,}4)^2$.</li>
<li>Si $2\le x\le5$ : $\frac15\le\frac1x\le\frac12$.</li>
<li>Si $-3\le x\le1$ : sur $[-3\,;0]$, $x^2\in[0\,;9]$ ; sur $[0\,;1]$, $x^2\in[0\,;1]$. Donc $x^2\in[0\,;9]$.</li></ul></div>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"$f$ est affine, $f(1)=3$ et $f(3)=7$. Donne $m$ et $p$ tels que $f(x)=mx+p$.",fields=["$m$","$p$"],a=[2,1],sol=r"$m=\dfrac{7-3}{3-1}=2$ ; $3=2\times1+p$ donc $p=1$."),
dict(lvl=1,type="qcm",q=r"La courbe de la fonction inverse s’appelle :",opts=["une hyperbole","une parabole","une droite","deux demi-droites"],a=0,sol=r"Hyperbole pour $\frac1x$ ; parabole pour $x^2$ ; deux demi-droites pour $|x|$."),
dict(lvl=1,type="vf",q=r"La fonction inverse est définie en $0$.",a=False,sol=r"Faux : on ne peut pas diviser par 0."),
dict(lvl=1,type="qcm",q=r"Les solutions de $x^2\le9$ sont :",opts=[r"$[-3\,;3]$",r"$]-\infty\,;3]$",r"$]-\infty\,;-3]\,\cup\,[3\,;+\infty[$",r"$[0\,;3]$"],a=0,sol=r"La parabole est sous la droite $y=9$ entre $-3$ et $3$."),
dict(lvl=2,type="qcm",q=r"Les solutions de $x^2>4$ sont :",opts=[r"$]-\infty\,;-2[\,\cup\,]2\,;+\infty[$",r"$]2\,;+\infty[$",r"$]-2\,;2[$",r"$]-\infty\,;-2]\,\cup\,[2\,;+\infty[$"],a=0,sol=r"La parabole est au-dessus de $y=4$ à gauche de $-2$ et à droite de $2$ (bornes exclues car inégalité stricte)."),
dict(lvl=2,type="qcm",q=r"Les solutions de $\dfrac1x<2$ sont :",opts=[r"$]-\infty\,;0[\,\cup\,]\frac12\,;+\infty[$",r"$]\frac12\,;+\infty[$",r"$]0\,;\frac12[$",r"$]-\infty\,;\frac12[$"],a=0,hint=r"Que vaut $\frac1x$ quand $x$ est négatif ?",sol=r"Pour $x<0$, $\frac1x<0<2$ : tous les négatifs sont solutions. Pour $x>0$ : $x>\frac12$."),
dict(lvl=2,type="num",q=r"Résous $\sqrt x=5$.",fields=["$x=$"],a=[25],sol=r"$x=5^2=25$."),
dict(lvl=2,type="qcm",q=r"Les solutions de $\sqrt x<3$ sont :",opts=[r"$[0\,;9[$",r"$]-\infty\,;9[$",r"$[0\,;3[$",r"$]9\,;+\infty[$"],a=0,sol=r"$\sqrt x$ n’existe que pour $x\ge0$, et elle est croissante : $\sqrt x<3\iff0\le x<9$."),
dict(lvl=2,type="qcm",q=r"Compare $(-2{,}5)^2$ et $(-2{,}4)^2$ :",opts=[r"$(-2{,}5)^2>(-2{,}4)^2$",r"$(-2{,}5)^2<(-2{,}4)^2$",r"ils sont égaux"],a=0,sol=r"$-2{,}5<-2{,}4\le0$ et la fonction carré est décroissante sur $]-\infty\,;0]$ : l’ordre s’inverse. ($6{,}25>5{,}76$.)"),
dict(lvl=2,type="qcm",q=r"Les solutions de $|x|\le3$ sont :",opts=[r"$[-3\,;3]$",r"$]-\infty\,;3]$",r"$[3\,;+\infty[$",r"$\{-3\,;3\}$"],a=0,sol=r"La distance de $x$ à 0 est au plus 3."),
dict(lvl=2,type="qcm",q=r"Pour $x\in\,]0\,;1[$, on a :",opts=[r"$x^3<x^2<x$",r"$x<x^2<x^3$",r"$x^2<x<x^3$",r"$x^2<x^3<x$"],a=0,sol=r"Exemple $x=0{,}5$ : $0{,}125<0{,}25<0{,}5$."),
dict(lvl=3,type="qcm",q=r"Si $2\le x\le5$, alors :",opts=[r"$\frac15\le\frac1x\le\frac12$",r"$\frac12\le\frac1x\le\frac15$",r"$2\le\frac1x\le5$",r"$-5\le\frac1x\le-2$"],a=0,sol=r"La fonction inverse est décroissante sur $]0\,;+\infty[$ : les inégalités se retournent, $\frac15\le\frac1x\le\frac12$."),
dict(lvl=3,type="qcm",q=r"Si $-3\le x\le1$, alors :",opts=[r"$0\le x^2\le9$",r"$1\le x^2\le9$",r"$-9\le x^2\le1$",r"$9\le x^2\le1$"],a=0,hint=r"L’intervalle contient 0 : que vaut $0^2$ ?",sol=r"$x$ peut valoir 0, donc $x^2$ peut valoir 0 (minimum). Le plus grand carré est $(-3)^2=9$."),
dict(lvl=3,type="open",q=r"Démontre que la fonction carré est décroissante sur $]-\infty\,;0]$.",sol=r"Soient $a<b\le0$. $b^2-a^2=(b-a)(b+a)$ avec $b-a>0$ et $b+a<0$ (somme de deux négatifs, non tous deux nuls). Donc $b^2-a^2<0$, $b^2<a^2$ : l’ordre est inversé, la fonction est décroissante."),
],
bilan=dict(titre="Devoir bilan — Fonctions de référence",duree=55,calc=False,exos=[
dict(intro=r"<p>Fonction affine.</p>",qs=[
 dict(q=r"Détermine la fonction affine $f$ telle que $f(-1)=5$ et $f(2)=-1$.",pts=2,sol=r"$m=\dfrac{-1-5}{2+1}=-2$ ; $5=-2\times(-1)+p\Rightarrow p=3$. $f(x)=-2x+3$."),
 dict(q=r"Donne le sens de variation de $f$ et son tableau de signes.",pts=1.5,sol=r"$m=-2<0$ : $f$ est décroissante. $f(x)=0\iff x=\frac32$ ; $f(x)>0$ pour $x<\frac32$ et $f(x)<0$ pour $x>\frac32$."),
 dict(q=r"Le point $A(10\,;-17)$ est-il sur la droite représentant $f$ ?",pts=1.5,sol=r"$f(10)=-20+3=-17$ : oui."),
]),
dict(intro=r"<p>Fonctions de référence.</p>",qs=[
 dict(q=r"Résous : a) $x^2=7$ ; b) $\dfrac1x=-4$.",pts=2,sol=r"a) $x=\sqrt7$ ou $x=-\sqrt7$. b) $x=-\frac14$."),
 dict(q=r"Résous : a) $x^2\ge16$ ; b) $\sqrt x\le2$ ; c) $\dfrac1x>\dfrac13$.",pts=3,sol=r"a) $]-\infty\,;-4]\cup[4\,;+\infty[$. b) $[0\,;4]$. c) Il faut $x>0$, puis $x<3$ : $]0\,;3[$."),
 dict(q=r"On sait que $1\le x\le4$. Encadre $x^2$, $\sqrt x$ et $\dfrac1x$.",pts=3,sol=r"Carré croissant sur $[0\,;+\infty[$ : $1\le x^2\le16$. Racine croissante : $1\le\sqrt x\le2$. Inverse décroissante : $\frac14\le\frac1x\le1$."),
]),
dict(intro=r"<p>Comparaisons et démonstrations.</p>",qs=[
 dict(q=r"Sans calculatrice, compare : a) $0{,}7^2$ et $0{,}7^3$ ; b) $\dfrac1{\sqrt2}$ et $\dfrac1{1{,}4}$.",pts=2,sol=r"a) $0{,}7\in\,]0\,;1[$ donc $0{,}7^3<0{,}7^2$. b) $\sqrt2>1{,}4>0$ et l’inverse est décroissante sur $]0\,;+\infty[$ : $\frac1{\sqrt2}<\frac1{1{,}4}$."),
 dict(q=r"Démontre que la fonction inverse est décroissante sur $]0\,;+\infty[$.",pts=2,sol=r"$0<a<b$ : $\frac1b-\frac1a=\frac{a-b}{ab}<0$ car $a-b<0$ et $ab>0$. Donc $\frac1b<\frac1a$."),
 dict(q=r"Étudie la position relative des courbes de $x\mapsto x^2$ et $x\mapsto x^3$ sur $[0\,;+\infty[$.",pts=3,sol=r"$x^3-x^2=x^2(x-1)$. $x^2\ge0$, donc le signe est celui de $x-1$. Sur $[0\,;1]$ : $x^3\le x^2$, la courbe de $x^3$ est en dessous. Sur $[1\,;+\infty[$ : au-dessus. Elles se coupent en $(0\,;0)$ et $(1\,;1)$."),
]),
]),
)
