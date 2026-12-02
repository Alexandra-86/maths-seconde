GCO = r"""<div class="g" data-x="-1,8" data-y="-2,5" data-v="1,1,4,3,u⃗,0;5,4,6,1,v⃗,1" data-alt="Deux vecteurs u et v dans un repère"></div>"""
GAB = r"""<div class="g" data-x="-1,7" data-y="-2,4" data-v="1,2,5,-1,,0" data-p="1,2,A;5,-1,B" data-alt="Vecteur AB"></div>"""

CH = dict(
id="coordonnees", part="geometrie", train="vecteurs",
title="Vecteurs (2) : coordonnées et colinéarité",
sub="Coordonnées d’un vecteur · norme, distance, milieu · déterminant · alignement et parallélisme · décomposition",
transition=r"Suite du chapitre « Vecteurs (1) » : on travaille maintenant dans un repère orthonormé.",
objectifs=[
 "Lire les coordonnées d’un vecteur sur un quadrillage ; calculer les coordonnées de $\\overrightarrow{AB}$.",
 "Calculer les coordonnées d’une somme, d’un produit par un réel, d’une combinaison $a\\vec u+b\\vec v$.",
 "Calculer une norme, une distance, les coordonnées d’un milieu.",
 "Trouver les coordonnées d’un point défini par une égalité vectorielle (4ᵉ sommet d’un parallélogramme…).",
 "Calculer un déterminant et l’utiliser pour démontrer une colinéarité, un alignement, un parallélisme.",
 "Décomposer un vecteur en fonction de deux vecteurs non colinéaires.",
 "Déterminer la nature d’un triangle ou d’un quadrilatère avec des calculs.",
],
fiche=r"""
<h3>1. Coordonnées d’un vecteur</h3>
<p>Dans un repère orthonormé $(O\,;\vec\imath,\vec\jmath)$, les coordonnées d’un vecteur décrivent son <b>déplacement</b> : d’abord horizontal (abscisse), puis vertical (ordonnée).</p>
""" + GCO + r"""
<p>$\vec u$ : 3 à droite, 2 en haut, donc $\vec u\begin{pmatrix}3\\2\end{pmatrix}$. $\vec v$ : 1 à droite, 3 en bas, donc $\vec v\begin{pmatrix}1\\-3\end{pmatrix}$.</p>
<div class="box retenir"><b>Formules à connaître</b>
<ul><li>$\overrightarrow{AB}\begin{pmatrix}x_B-x_A\\y_B-y_A\end{pmatrix}$ : « <b>arrivée moins départ</b> ».</li>
<li>$\vec u+\vec v\begin{pmatrix}x+x'\\y+y'\end{pmatrix}$ et $k\vec u\begin{pmatrix}kx\\ky\end{pmatrix}$.</li>
<li>Deux vecteurs sont égaux $\iff$ ils ont les mêmes coordonnées.</li>
<li>Norme : $\|\vec u\|=\sqrt{x^2+y^2}$ ; distance : $AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}$.</li>
<li>Milieu $I$ de $[AB]$ : $I\left(\dfrac{x_A+x_B}{2}\,;\dfrac{y_A+y_B}{2}\right)$.</li></ul></div>
""" + GAB + r"""
<p>Exemple : $A(1\,;2)$, $B(5\,;-1)$. $\overrightarrow{AB}\begin{pmatrix}4\\-3\end{pmatrix}$ ; $AB=\sqrt{16+9}=5$ ; milieu $(3\,;0{,}5)$.</p>

<h3>2. Déterminant et colinéarité</h3>
<div class="box def"><b>Définition</b>Le <b>déterminant</b> de $\vec u\begin{pmatrix}x\\y\end{pmatrix}$ et $\vec v\begin{pmatrix}x'\\y'\end{pmatrix}$ est $$\det(\vec u,\vec v)=\begin{vmatrix}x&x'\\y&y'\end{vmatrix}=xy'-x'y$$ (produit « en croix », en descendant moins en montant).</div>
<div class="box prop"><b>Critère de colinéarité</b>$\vec u$ et $\vec v$ sont colinéaires $\iff\det(\vec u,\vec v)=0$ $\iff$ leurs coordonnées sont proportionnelles.
<ul><li>$A$, $B$, $C$ <b>alignés</b> $\iff\overrightarrow{AB}$ et $\overrightarrow{AC}$ colinéaires.</li>
<li>$(AB)\parallel(CD)\iff\overrightarrow{AB}$ et $\overrightarrow{CD}$ colinéaires.</li></ul></div>
<details class="demo"><summary>Démonstration du critère (vecteurs non nuls)</summary>
<p>Si $\vec v=k\vec u$ : $x'=kx$ et $y'=ky$, donc $xy'-x'y=xky-kxy=0$.</p>
<p>Réciproquement, si $xy'-x'y=0$ et $x\neq0$ : on pose $k=\frac{x'}{x}$. Alors $x'=kx$ et $y'=\frac{x'y}{x}=ky$, donc $\vec v=k\vec u$. (Si $x=0$, alors $y\neq0$ et on raisonne de même avec $k=\frac{y'}{y}$.)</p></details>

<h3>3. Décomposer un vecteur</h3>
<div class="box prop"><b>Propriété</b>Si $\vec u$ et $\vec v$ ne sont pas colinéaires, tout vecteur $\vec w$ s’écrit d’une seule façon $\vec w=a\vec u+b\vec v$. Pour trouver $a$ et $b$, on écrit l’égalité des coordonnées : cela donne un système de deux équations.</div>
""",
pieges=[
 r"Coordonnées de $\overrightarrow{AB}$ : $x_B-x_A$ (<b>arrivée moins départ</b>), et pas $x_A-x_B$.",
 r"Milieu : on <b>additionne</b> et on divise par 2 ; pour $\overrightarrow{AB}$ on <b>soustrait</b>. Ne pas mélanger les deux formules.",
 r"Avec des négatifs, mets des parenthèses : $x_B-x_A=3-(-2)=5$.",
 r"Déterminant : $xy'-x'y$. Écris les deux vecteurs en colonnes côte à côte pour ne pas te tromper.",
 r"La distance est une racine carrée : $\sqrt{9+16}=5$, mais $\sqrt{9+16}\neq3+4$.",
],
methodes=[
dict(t="Lire les coordonnées d’un vecteur", html=r"""
<div class="step"><span>1</span><div>Pars de l’origine de la flèche et compte les carreaux <b>horizontalement</b> : à droite c’est positif, à gauche négatif.</div></div>
<div class="step"><span>2</span><div>Compte <b>verticalement</b> : en haut positif, en bas négatif.</div></div>
<div class="step"><span>3</span><div>Si tu connais les points, calcule plutôt « arrivée moins départ ».</div></div>
"""),
dict(t="Calculer des coordonnées de combinaisons", html=r"""
<div class="box ex"><b>Exemple</b>$\vec u\begin{pmatrix}2\\-1\end{pmatrix}$ et $\vec v\begin{pmatrix}-3\\4\end{pmatrix}$.
$$2\vec u-\vec v\begin{pmatrix}2\times2-(-3)\\2\times(-1)-4\end{pmatrix}=\begin{pmatrix}7\\-6\end{pmatrix}$$</div>
"""),
dict(t="Trouver un point défini par une égalité vectorielle", html=r"""
<div class="step"><span>1</span><div>Écris les coordonnées des deux vecteurs de l’égalité, avec $M(x\,;y)$ inconnu.</div></div>
<div class="step"><span>2</span><div>Égalise les abscisses, puis les ordonnées, et résous.</div></div>
<div class="box ex"><b>Exemple 1 : 4ᵉ sommet</b>$A(1\,;1)$, $B(4\,;2)$, $C(5\,;5)$. $ABCD$ parallélogramme $\iff\overrightarrow{AB}=\overrightarrow{DC}$ : $\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}5-x\\5-y\end{pmatrix}$, donc $D(2\,;4)$.</div>
<div class="box ex"><b>Exemple 2</b>$A(2\,;-1)$, $B(4\,;3)$ et $\overrightarrow{AM}=3\overrightarrow{AB}$. $\overrightarrow{AB}\begin{pmatrix}2\\4\end{pmatrix}$, donc $x-2=6$ et $y+1=12$ : $M(8\,;11)$.</div>
"""),
dict(t="Démontrer un alignement ou un parallélisme", html=r"""
<div class="step"><span>1</span><div>Calcule les coordonnées des deux vecteurs utiles.</div></div>
<div class="step"><span>2</span><div>Calcule leur déterminant.</div></div>
<div class="step"><span>3</span><div>Conclus par une phrase : « Le déterminant est nul, donc les vecteurs sont colinéaires, donc les points sont alignés (ou les droites parallèles). »</div></div>
<div class="box ex"><b>Exemple</b>$A(1\,;2)$, $B(3\,;6)$, $C(4\,;8)$. $\overrightarrow{AB}\begin{pmatrix}2\\4\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}3\\6\end{pmatrix}$, $\det=2\times6-3\times4=0$ : alignés.</div>
"""),
dict(t="Déterminer la nature d’un triangle", html=r"""
<div class="step"><span>1</span><div>Calcule les trois longueurs (garde les racines, ou travaille avec les carrés).</div></div>
<div class="step"><span>2</span><div>Deux longueurs égales → isocèle. Trois → équilatéral.</div></div>
<div class="step"><span>3</span><div>Si le carré du plus grand côté est égal à la somme des carrés des deux autres → rectangle (réciproque de Pythagore).</div></div>
<div class="box ex"><b>Exemple</b>$A(-2\,;1)$, $B(2\,;3)$, $C(4\,;-1)$ : $AB^2=16+4=20$, $BC^2=4+16=20$, $AC^2=36+4=40$. $AB=BC$ et $AB^2+BC^2=AC^2$ : isocèle rectangle en $B$.</div>
"""),
dict(t="Décomposer un vecteur", html=r"""
<div class="box ex"><b>Exemple</b>$\vec u\begin{pmatrix}1\\1\end{pmatrix}$, $\vec v\begin{pmatrix}1\\-1\end{pmatrix}$, $\vec w\begin{pmatrix}5\\1\end{pmatrix}$. On cherche $a$, $b$ tels que $\vec w=a\vec u+b\vec v$ :
$$\begin{cases}a+b=5\\a-b=1\end{cases}\Rightarrow 2a=6,\ a=3,\ b=2.$$ Donc $\vec w=3\vec u+2\vec v$.</div>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"Lis les coordonnées du vecteur $\vec u$."+GCO,fields=["$x$","$y$"],a=[3,2],sol=r"3 carreaux à droite, 2 en haut : $\vec u\begin{pmatrix}3\\2\end{pmatrix}$."),
dict(lvl=1,type="num",q=r"Lis les coordonnées du vecteur $\vec v$."+GCO,fields=["$x$","$y$"],a=[1,-3],sol=r"1 carreau à droite, 3 en bas : $\vec v\begin{pmatrix}1\\-3\end{pmatrix}$."),
dict(lvl=1,type="num",q=r"$A(1\,;2)$ et $B(5\,;-1)$. Donne les coordonnées de $\overrightarrow{AB}$.",fields=["$x$","$y$"],a=[4,-3],sol=r"$x_B-x_A=5-1=4$ ; $y_B-y_A=-1-2=-3$."),
dict(lvl=1,type="num",q=r"$A(1\,;2)$ et $B(5\,;-1)$. Calcule la distance $AB$.",a=5,sol=r"$AB=\sqrt{4^2+(-3)^2}=\sqrt{25}=5$."),
dict(lvl=1,type="num",q=r"$A(1\,;2)$ et $B(5\,;-1)$. Donne les coordonnées du milieu $I$ de $[AB]$.",fields=["$x_I$","$y_I$"],a=[3,0.5],sol=r"$\left(\frac{1+5}{2}\,;\frac{2+(-1)}{2}\right)=(3\,;0{,}5)$."),
dict(lvl=1,type="num",q=r"$\vec u\begin{pmatrix}2\\-1\end{pmatrix}$ et $\vec v\begin{pmatrix}-3\\4\end{pmatrix}$. Donne les coordonnées de $\vec u+\vec v$.",fields=["$x$","$y$"],a=[-1,3],sol=r"$2+(-3)=-1$ et $-1+4=3$."),
dict(lvl=2,type="num",q=r"Avec les mêmes vecteurs, donne les coordonnées de $2\vec u-\vec v$.",fields=["$x$","$y$"],a=[7,-6],hint=r"Calcule d’abord $2\vec u$.",sol=r"$2\vec u\begin{pmatrix}4\\-2\end{pmatrix}$, puis $4-(-3)=7$ et $-2-4=-6$."),
dict(lvl=2,type="num",q=r"Calcule la norme de $\vec u\begin{pmatrix}3\\-4\end{pmatrix}$.",a=5,sol=r"$\sqrt{3^2+(-4)^2}=\sqrt{25}=5$."),
dict(lvl=2,type="num",q=r"$A(1\,;1)$, $B(4\,;2)$, $C(5\,;5)$. Trouve $D$ tel que $ABCD$ soit un parallélogramme.",fields=["$x_D$","$y_D$"],a=[2,4],hint=r"Écris $\overrightarrow{AB}=\overrightarrow{DC}$.",sol=r"$\overrightarrow{AB}\begin{pmatrix}3\\1\end{pmatrix}=\overrightarrow{DC}\begin{pmatrix}5-x\\5-y\end{pmatrix}$ donc $x=2$, $y=4$."),
dict(lvl=2,type="num",q=r"$A(2\,;-1)$ et $B(4\,;3)$. Trouve $M$ tel que $\overrightarrow{AM}=3\overrightarrow{AB}$.",fields=["$x_M$","$y_M$"],a=[8,11],sol=r"$\overrightarrow{AB}\begin{pmatrix}2\\4\end{pmatrix}$, $3\overrightarrow{AB}\begin{pmatrix}6\\12\end{pmatrix}$. $x-2=6$ et $y-(-1)=12$ : $M(8\,;11)$."),
dict(lvl=2,type="num",q=r"Calcule $\det(\vec u,\vec v)$ pour $\vec u\begin{pmatrix}2\\5\end{pmatrix}$ et $\vec v\begin{pmatrix}3\\-1\end{pmatrix}$.",a=-17,sol=r"$2\times(-1)-3\times5=-2-15=-17$. Il n’est pas nul : les vecteurs ne sont pas colinéaires."),
dict(lvl=2,type="qcm",q=r"$\vec u\begin{pmatrix}2\\-3\end{pmatrix}$ et $\vec v\begin{pmatrix}-4\\6\end{pmatrix}$ sont-ils colinéaires ?",opts=["oui","non"],a=0,sol=r"$\det=2\times6-(-4)\times(-3)=12-12=0$. (D’ailleurs $\vec v=-2\vec u$.)"),
dict(lvl=2,type="qcm",q=r"Les points $A(1\,;2)$, $B(3\,;6)$ et $C(4\,;8)$ sont-ils alignés ?",opts=["oui","non"],a=0,sol=r"$\overrightarrow{AB}\begin{pmatrix}2\\4\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}3\\6\end{pmatrix}$, $\det=12-12=0$ : alignés."),
dict(lvl=2,type="qcm",q=r"$A(0\,;1)$, $B(2\,;5)$, $C(1\,;0)$, $D(4\,;6)$. Les droites $(AB)$ et $(CD)$ sont-elles parallèles ?",opts=["oui","non"],a=0,sol=r"$\overrightarrow{AB}\begin{pmatrix}2\\4\end{pmatrix}$, $\overrightarrow{CD}\begin{pmatrix}3\\6\end{pmatrix}$, $\det=2\times6-3\times4=0$ : colinéaires, donc $(AB)\parallel(CD)$."),
dict(lvl=2,type="num",q=r"Pour quelle valeur de $m$ les vecteurs $\vec u\begin{pmatrix}2\\m\end{pmatrix}$ et $\vec v\begin{pmatrix}3\\6\end{pmatrix}$ sont-ils colinéaires ?",a=4,sol=r"$\det=2\times6-3m=0\iff m=4$."),
dict(lvl=3,type="num",q=r"$A(1\,;1)$, $B(3\,;5)$ et $C(6\,;y)$. Pour quelle valeur de $y$ les points sont-ils alignés ?",a=11,sol=r"$\overrightarrow{AB}\begin{pmatrix}2\\4\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}5\\y-1\end{pmatrix}$. $\det=2(y-1)-4\times5=0\iff y-1=10\iff y=11$."),
dict(lvl=3,type="num",q=r"$\vec u\begin{pmatrix}1\\1\end{pmatrix}$, $\vec v\begin{pmatrix}1\\-1\end{pmatrix}$, $\vec w\begin{pmatrix}5\\1\end{pmatrix}$. Trouve $a$ et $b$ tels que $\vec w=a\vec u+b\vec v$.",fields=["$a$","$b$"],a=[3,2],sol=r"$a+b=5$ et $a-b=1$ ; en additionnant $2a=6$ : $a=3$, $b=2$."),
dict(lvl=3,type="qcm",q=r"$A(-2\,;1)$, $B(2\,;3)$, $C(4\,;-1)$. Le triangle $ABC$ est :",opts=[r"isocèle rectangle en $B$",r"équilatéral",r"rectangle en $A$",r"quelconque"],a=0,sol=r"$AB^2=20$, $BC^2=20$, $AC^2=40$. $AB=BC$ et $AB^2+BC^2=AC^2$."),
dict(lvl=3,type="open",q=r"$A(-1\,;0)$, $B(2\,;1)$, $C(3\,;4)$, $D(0\,;3)$. Démontre que $ABCD$ est un parallélogramme, puis que c’est un losange.",sol=r"$\overrightarrow{AB}\begin{pmatrix}3\\1\end{pmatrix}$ et $\overrightarrow{DC}\begin{pmatrix}3\\1\end{pmatrix}$ : égaux, donc parallélogramme. $AB=\sqrt{10}$ et $AD=\sqrt{1^2+3^2}=\sqrt{10}$ : deux côtés consécutifs égaux, c’est un losange."),
],
bilan=dict(titre="Devoir bilan — Vecteurs (2)",duree=55,calc=True,exos=[
dict(intro=r"<p>Dans un repère orthonormé : $A(0\,;0)$, $B(4\,;2)$ et $C(3\,;4)$.</p>",qs=[
 dict(q=r"Calcule les coordonnées de $\overrightarrow{AB}$, $\overrightarrow{BC}$ et $\overrightarrow{AC}$.",pts=1.5,sol=r"$\overrightarrow{AB}\begin{pmatrix}4\\2\end{pmatrix}$, $\overrightarrow{BC}\begin{pmatrix}-1\\2\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}3\\4\end{pmatrix}$."),
 dict(q=r"Calcule $AB$, $BC$ et $AC$.",pts=1.5,sol=r"$AB=\sqrt{20}=2\sqrt5$ ; $BC=\sqrt5$ ; $AC=\sqrt{25}=5$."),
 dict(q=r"Démontre que le triangle $ABC$ est rectangle. En quel point ?",pts=2,sol=r"$AB^2+BC^2=20+5=25=AC^2$ : d’après la réciproque de Pythagore, $ABC$ est rectangle en $B$."),
 dict(q=r"Calcule les coordonnées de $D$ tel que $ABCD$ soit un parallélogramme. Quelle est sa nature précise ?",pts=1.5,sol=r"$\overrightarrow{AD}=\overrightarrow{BC}$ donc $D(-1\,;2)$. C’est un parallélogramme avec un angle droit en $B$ : un <b>rectangle</b>."),
 dict(q=r"Calcule les coordonnées du centre $K$ de $ABCD$.",pts=1.5,sol=r"$K$ milieu de $[AC]$ : $K(1{,}5\,;2)$."),
]),
dict(intro=r"<p>Colinéarité.</p>",qs=[
 dict(q=r"Parmi $\vec u\begin{pmatrix}4\\-6\end{pmatrix}$, $\vec v\begin{pmatrix}-2\\3\end{pmatrix}$, $\vec w\begin{pmatrix}3\\2\end{pmatrix}$, lesquels sont colinéaires ? Justifie.",pts=2,sol=r"$\det(\vec u,\vec v)=4\times3-(-2)\times(-6)=0$ : colinéaires ($\vec u=-2\vec v$). $\det(\vec u,\vec w)=4\times2-3\times(-6)=26\neq0$ : non."),
 dict(q=r"Les points $E(-1\,;2)$, $F(1\,;3)$ et $G(5\,;5)$ sont-ils alignés ?",pts=2,sol=r"$\overrightarrow{EF}\begin{pmatrix}2\\1\end{pmatrix}$, $\overrightarrow{EG}\begin{pmatrix}6\\3\end{pmatrix}$, $\det=6-6=0$ : alignés."),
 dict(q=r"Trouve $m$ pour que $H(m\,;0)$ soit sur la droite $(EF)$.",pts=2,sol=r"$\overrightarrow{EH}\begin{pmatrix}m+1\\-2\end{pmatrix}$ colinéaire à $\overrightarrow{EF}\begin{pmatrix}2\\1\end{pmatrix}$ : $(m+1)\times1-2\times(-2)=0\iff m=-5$."),
]),
dict(intro=r"<p>On donne $A(1\,;-2)$ et $B(4\,;0)$.</p>",qs=[
 dict(q=r"Calcule les coordonnées du point $M$ tel que $\overrightarrow{AM}=2\overrightarrow{AB}$.",pts=2,sol=r"$\overrightarrow{AB}\begin{pmatrix}3\\2\end{pmatrix}$, donc $x_M-1=6$ et $y_M+2=4$ : $M(7\,;2)$."),
 dict(q=r"Vérifie par le calcul que $B$ est le milieu de $[AM]$.",pts=2,sol=r"$\left(\frac{1+7}{2}\,;\frac{-2+2}{2}\right)=(4\,;0)$ : ce sont les coordonnées de $B$."),
 dict(q=r"$\vec u\begin{pmatrix}1\\1\end{pmatrix}$ et $\vec v\begin{pmatrix}1\\-1\end{pmatrix}$. Écris $\overrightarrow{AB}$ sous la forme $a\vec u+b\vec v$.",pts=2,sol=r"$a+b=3$ et $a-b=2$ : $a=2{,}5$, $b=0{,}5$. $\overrightarrow{AB}=2{,}5\,\vec u+0{,}5\,\vec v$."),
]),
]),
)
