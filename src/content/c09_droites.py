GD1 = r"""<div class="g" data-x="-2,6" data-y="-2,6" data-f="2*x-1|d : y = 2x − 1|0;-x+5|d′ : y = −x + 5|1" data-p="2,3,I" data-alt="Deux droites sécantes en I"></div>"""
GD2 = r"""<div class="g" data-x="-2,5" data-y="-2,6" data-f="2*x+1|d|0" data-p="0,1,;1,3," data-alt="Une droite"></div>"""

CH = dict(
id="droites", part="geometrie",
title="Droites du plan",
sub="Vecteur directeur · équation cartésienne · équation réduite · pente · parallèles et sécantes · intersection",
objectifs=[
 "Connaître la notion de vecteur directeur d’une droite.",
 "Savoir que toute droite a une équation cartésienne $ax+by+c=0$ (démonstration avec le déterminant) et en déduire un vecteur directeur $(-b\\,;a)$.",
 "Passer à l’équation réduite $y=mx+p$ (ou $x=c$) ; interpréter la pente $m$.",
 "Déterminer une équation de droite à partir de deux points, d’un point et d’un vecteur directeur, ou d’un point et de la pente.",
 "Tracer une droite à partir de son équation ; lire pente et ordonnée à l’origine sur un graphique.",
 "Reconnaître des droites parallèles ou sécantes ; calculer le point d’intersection ; étudier un alignement.",
],
fiche=r"""
<h3>1. Vecteur directeur</h3>
<div class="box def"><b>Définition</b>Un <b>vecteur directeur</b> d’une droite $d$ est un vecteur non nul $\vec u$ qui a la même direction que $d$. Si $A$ et $B$ sont deux points distincts de $d$, $\overrightarrow{AB}$ est un vecteur directeur. Tout vecteur colinéaire non nul en est un aussi.</div>

<h3>2. Équation cartésienne</h3>
<div class="box prop"><b>Théorème</b>Toute droite a une équation de la forme $ax+by+c=0$ avec $(a\,;b)\neq(0\,;0)$. Un vecteur directeur est alors $\vec u\begin{pmatrix}-b\\a\end{pmatrix}$. Réciproquement, une telle équation définit une droite.</div>
<details class="demo"><summary>Démonstration (avec le déterminant)</summary>
<p>Soit $d$ passant par $A(x_A\,;y_A)$ de vecteur directeur $\vec u\begin{pmatrix}\alpha\\\beta\end{pmatrix}$. Un point $M(x\,;y)$ est sur $d$ si et seulement si $\overrightarrow{AM}$ et $\vec u$ sont colinéaires, c’est-à-dire :</p>
$$\det(\overrightarrow{AM},\vec u)=(x-x_A)\beta-\alpha(y-y_A)=0$$
<p>En développant : $\beta x-\alpha y+(\alpha y_A-\beta x_A)=0$. C’est la forme $ax+by+c=0$ avec $a=\beta$, $b=-\alpha$ : on retrouve bien $\vec u\begin{pmatrix}-b\\a\end{pmatrix}$.</p></details>
<div class="box ex"><b>Exemple</b>$d : 2x-3y+1=0$. Vecteur directeur $\vec u\begin{pmatrix}3\\2\end{pmatrix}$. Le point $(1\,;1)$ est sur $d$ car $2-3+1=0$.</div>

<h3>3. Équation réduite et pente</h3>
<div class="box prop"><b>Propriété</b>
<ul><li>Si $d$ n’est pas parallèle à l’axe des ordonnées, elle a une unique équation de la forme $y=mx+p$ (<b>équation réduite</b>). $m$ est la <b>pente</b> (coefficient directeur), $p$ l’<b>ordonnée à l’origine</b>. Un vecteur directeur est $\begin{pmatrix}1\\m\end{pmatrix}$.</li>
<li>Si $d$ est parallèle à l’axe des ordonnées (verticale), son équation est $x=c$.</li></ul></div>
<div class="box retenir"><b>Pente avec deux points</b>$$m=\frac{y_B-y_A}{x_B-x_A}\qquad(x_A\neq x_B)$$ Quand on avance de 1 vers la droite, on monte de $m$ (ou on descend si $m<0$).</div>
""" + GD2 + r"""
<p>Ici $p=1$ (la droite coupe l’axe vertical en 1) et $m=2$ : de $(0\,;1)$ à $(1\,;3)$, on avance de 1 et on monte de 2. Équation : $y=2x+1$.</p>

<h3>4. Droites parallèles, droites sécantes</h3>
<div class="box prop"><b>Propriété</b>
<ul><li>Deux droites sont <b>parallèles</b> si et seulement si leurs vecteurs directeurs sont colinéaires (déterminant nul), autrement dit si elles ont la <b>même pente</b> (ou sont toutes deux verticales).</li>
<li>Sinon, elles sont <b>sécantes</b> en un unique point.</li></ul></div>

<h3>5. Point d’intersection</h3>
<p>Les coordonnées du point d’intersection vérifient les deux équations à la fois : on résout un <b>système</b> de deux équations à deux inconnues.</p>""" + GD1 + r"""
<div class="box ex"><b>Exemple</b>$2x-1=-x+5\iff3x=6\iff x=2$, puis $y=2\times2-1=3$. Les droites se coupent en $I(2\,;3)$.</div>
""",
pieges=[
 r"La pente se calcule « $\Delta y$ sur $\Delta x$ » : $\dfrac{y_B-y_A}{x_B-x_A}$, pas l’inverse.",
 r"Pour $ax+by+c=0$, un vecteur directeur est $(-b\,;a)$ : attention à l’ordre et au signe.",
 r"Une droite verticale n’a pas d’équation réduite $y=\dots$ : son équation est $x=c$.",
 r"Pour passer de $2x+4y-3=0$ à l’équation réduite, on isole $y$ : $4y=-2x+3$, donc $y=-0{,}5x+0{,}75$. On divise <b>tous</b> les termes par 4.",
 r"Le point d’intersection est un point : on donne ses <b>deux</b> coordonnées.",
],
methodes=[
dict(t="Équation réduite à partir de deux points", html=r"""
<div class="step"><span>1</span><div>Calcule la pente $m=\dfrac{y_B-y_A}{x_B-x_A}$.</div></div>
<div class="step"><span>2</span><div>Remplace les coordonnées de $A$ dans $y=mx+p$ pour trouver $p$.</div></div>
<div class="box ex"><b>Exemple</b>$A(1\,;3)$, $B(3\,;7)$ : $m=\frac{7-3}{3-1}=2$ ; $3=2\times1+p\Rightarrow p=1$. $(AB) : y=2x+1$.</div>
"""),
dict(t="Équation cartésienne avec un point et un vecteur directeur", html=r"""
<div class="step"><span>1</span><div>Prends $M(x\,;y)$ quelconque et écris $\overrightarrow{AM}$.</div></div>
<div class="step"><span>2</span><div>Écris $\det(\overrightarrow{AM},\vec u)=0$ et développe.</div></div>
<div class="box ex"><b>Exemple</b>$A(1\,;2)$, $\vec u\begin{pmatrix}3\\1\end{pmatrix}$. $\overrightarrow{AM}\begin{pmatrix}x-1\\y-2\end{pmatrix}$. $(x-1)\times1-3(y-2)=0\iff x-3y+5=0$.</div>
<p class="hand" style="font-size:22px;color:var(--red)">Vérifie : le point A doit vérifier l’équation. 1 − 6 + 5 = 0 ✓</p>
"""),
dict(t="Tracer une droite à partir de son équation", html=r"""
<p>Pour $y=-\frac12x+3$ : on place le point $(0\,;3)$ (ordonnée à l’origine), puis on avance de 2 et on descend de 1 (pente $-\frac12$) : point $(2\,;2)$. On trace la droite passant par ces deux points.</p>
<div class="g" data-x="-1,7" data-y="-1,4" data-f="-0.5*x+3|y = −x/2 + 3|0" data-p="0,3,;2,2," data-alt="Droite de pente -1/2"></div>
"""),
dict(t="Parallèles ou sécantes ?", html=r"""
<div class="step"><span>1</span><div>Mets les deux équations sous forme réduite (ou trouve deux vecteurs directeurs).</div></div>
<div class="step"><span>2</span><div>Compare les pentes (ou calcule le déterminant des vecteurs directeurs).</div></div>
<div class="box ex"><b>Exemple</b>$d : y=3x+1$ et $d' : 6x-2y+5=0\iff y=3x+2{,}5$. Même pente 3 : parallèles (et distinctes car $1\neq2{,}5$).</div>
"""),
dict(t="Calculer le point d’intersection", html=r"""
<p><b>Avec deux équations réduites</b> : on égalise les deux expressions de $y$ (voir l’exemple de la fiche).</p>
<p><b>Avec deux équations cartésiennes</b>, on peut additionner les équations pour éliminer une inconnue :</p>
$$\begin{cases}2x+y=7\\x-y=2\end{cases}\Rightarrow 3x=9\Rightarrow x=3,\ \text{puis } y=x-2=1.$$
<p>Le point d’intersection est $(3\,;1)$. On vérifie dans les deux équations.</p>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"Donne l’équation réduite $y=mx+p$ de la droite passant par $A(1\,;3)$ et $B(3\,;7)$.",fields=["$m$","$p$"],a=[2,1],sol=r"$m=\frac{7-3}{3-1}=2$ ; $3=2+p$ donc $p=1$."),
dict(lvl=1,type="qcm",q=r"Un vecteur directeur de $d : 2x-3y+1=0$ est :",opts=[r"$\begin{pmatrix}3\\2\end{pmatrix}$",r"$\begin{pmatrix}2\\-3\end{pmatrix}$",r"$\begin{pmatrix}2\\3\end{pmatrix}$",r"$\begin{pmatrix}-3\\2\end{pmatrix}$"],a=0,sol=r"$a=2$, $b=-3$ ; $\vec u\begin{pmatrix}-b\\a\end{pmatrix}=\begin{pmatrix}3\\2\end{pmatrix}$."),
dict(lvl=1,type="vf",q=r"Le point $A(2\,;5)$ appartient à la droite $y=3x-1$.",a=True,sol=r"$3\times2-1=5$."),
dict(lvl=1,type="num",q=r"Quelle est la pente de la droite $y=-4x+7$ ?",a=-4,sol=r"C’est le coefficient de $x$ : $-4$."),
dict(lvl=2,type="num",q=r"Lis la pente $m$ et l’ordonnée à l’origine $p$ de cette droite." + GD2,fields=["$m$","$p$"],a=[2,1],sol=r"Elle coupe l’axe vertical en 1 ; de $(0\,;1)$ à $(1\,;3)$ on monte de 2 : $y=2x+1$."),
dict(lvl=2,type="qcm",q=r"$d : y=3x+1$ et $d' : 6x-2y+5=0$ sont :",opts=["parallèles","sécantes","confondues"],a=0,sol=r"$d' : y=3x+2{,}5$. Même pente, ordonnées à l’origine différentes : parallèles distinctes."),
dict(lvl=2,type="num",q=r"Calcule les coordonnées du point d’intersection de $y=2x-1$ et $y=-x+5$.",fields=["$x$","$y$"],a=[2,3],sol=r"$2x-1=-x+5\iff x=2$, $y=3$."),
dict(lvl=2,type="qcm",q=r"Une équation de la droite passant par $A(1\,;2)$ de vecteur directeur $\vec u\begin{pmatrix}3\\1\end{pmatrix}$ est :",opts=[r"$x-3y+5=0$",r"$3x+y-5=0$",r"$x+3y-7=0$",r"$x-3y-5=0$"],a=0,sol=r"$\det(\overrightarrow{AM},\vec u)=(x-1)\times1-3(y-2)=x-3y+5$. Vérification avec $A$ : $1-6+5=0$."),
dict(lvl=2,type="qcm",q=r"Une équation de la droite parallèle à l’axe des ordonnées passant par $A(4\,;-1)$ est :",opts=[r"$x=4$",r"$y=-1$",r"$y=4x-1$",r"$x+y=3$"],a=0,sol=r"Droite verticale : tous ses points ont pour abscisse 4."),
dict(lvl=2,type="num",q=r"Résous le système $\begin{cases}2x+y=7\\x-y=2\end{cases}$",fields=["$x$","$y$"],a=[3,1],sol=r"En additionnant : $3x=9$, $x=3$, puis $y=3-2=1$."),
dict(lvl=3,type="num",q=r"Pour quelle valeur de $p$ le point $A(3\,;5)$ est-il sur la droite $y=2x+p$ ?",a=-1,sol=r"$5=6+p\iff p=-1$."),
dict(lvl=3,type="qcm",q=r"L’équation réduite de $2x+4y-3=0$ est :",opts=[r"$y=-0{,}5x+0{,}75$",r"$y=-2x+3$",r"$y=0{,}5x-0{,}75$",r"$y=-0{,}5x-0{,}75$"],a=0,sol=r"$4y=-2x+3\iff y=-\frac24x+\frac34$."),
dict(lvl=3,type="open",q=r"Démontre que $A(-1\,;-1)$, $B(1\,;3)$ et $C(3\,;7)$ sont alignés en déterminant l’équation de $(AB)$.",sol=r"$m=\frac{3-(-1)}{1-(-1)}=2$ ; $-1=-2+p\Rightarrow p=1$ : $(AB) : y=2x+1$. Pour $C$ : $2\times3+1=7=y_C$, donc $C\in(AB)$."),
],
bilan=dict(titre="Devoir bilan — Droites du plan",duree=55,calc=True,exos=[
dict(intro=r"<p>On donne $A(-1\,;2)$, $B(3\,;4)$ et $C(1\,;-2)$.</p>",qs=[
 dict(q=r"Détermine l’équation réduite de $(AB)$.",pts=2,sol=r"$m=\frac{4-2}{3+1}=0{,}5$ ; $2=-0{,}5+p\Rightarrow p=2{,}5$. $(AB) : y=0{,}5x+2{,}5$."),
 dict(q=r"Donne la pente, l’ordonnée à l’origine et un vecteur directeur de $(AB)$.",pts=1,sol=r"Pente $0{,}5$ ; ordonnée à l’origine $2{,}5$ ; vecteur directeur $\begin{pmatrix}1\\0{,}5\end{pmatrix}$ ou $\overrightarrow{AB}\begin{pmatrix}4\\2\end{pmatrix}$."),
 dict(q=r"Détermine une équation cartésienne de la droite $d$ passant par $C$ et parallèle à $(AB)$.",pts=2,sol=r"Vecteur directeur $\begin{pmatrix}4\\2\end{pmatrix}$. $\det(\overrightarrow{CM},\vec u)=2(x-1)-4(y+2)=0\iff2x-4y-10=0\iff x-2y-5=0$."),
 dict(q=r"Le point $D(7\,;1)$ appartient-il à $d$ ?",pts=2,sol=r"$7-2\times1-5=0$ : oui."),
]),
dict(intro=r"<p>On considère $d_1 : y=-x+4$ et $d_2 : 2x-y-2=0$.</p>",qs=[
 dict(q=r"Donne l’équation réduite de $d_2$.",pts=1.5,sol=r"$y=2x-2$."),
 dict(q=r"Explique comment tracer $d_1$ et $d_2$ (deux points pour chacune).",pts=1.5,sol=r"$d_1$ passe par $(0\,;4)$ et $(4\,;0)$ ; $d_2$ passe par $(0\,;-2)$ et $(1\,;0)$."),
 dict(q=r"Justifie que $d_1$ et $d_2$ sont sécantes.",pts=2,sol=r"Pentes $-1$ et $2$ différentes : sécantes."),
 dict(q=r"Calcule les coordonnées de leur point d’intersection.",pts=2,sol=r"$-x+4=2x-2\iff x=2$, $y=2$ : point $(2\,;2)$."),
]),
dict(intro=r"<p>Taxi A : 2 € de prise en charge + 1,50 € par km. Taxi B : 5 € + 1 € par km. On note $x$ la distance en km et $y$ le prix en €.</p>",qs=[
 dict(q=r"Écris l’équation de la droite représentant le prix de chaque taxi.",pts=2,sol=r"A : $y=1{,}5x+2$ ; B : $y=x+5$."),
 dict(q=r"Calcule les coordonnées du point d’intersection de ces deux droites.",pts=2,sol=r"$1{,}5x+2=x+5\iff0{,}5x=3\iff x=6$ ; $y=11$. Point $(6\,;11)$."),
 dict(q=r"Interprète ce résultat : quel taxi choisir selon la distance ?",pts=2,sol=r"Pour 6 km, les deux coûtent 11 €. En dessous de 6 km, A est moins cher (pente plus forte mais départ plus bas) ; au-delà, B est moins cher."),
]),
]),
)
