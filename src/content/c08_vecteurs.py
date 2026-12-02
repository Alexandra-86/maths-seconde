GV1 = r"""<div class="g" data-x="-1,8" data-y="-1,5" data-v="0,0,3,1,u⃗,0;3,1,4,4,v⃗,1;0,0,4,4,u⃗+v⃗,2" data-alt="Somme de deux vecteurs bout à bout"></div>"""
GPAR = r"""<div class="g" data-x="-1,7" data-y="-1,5" data-v="0,0,4,1,,0;0,0,1,3,,1;0,0,5,4,,2" data-p="0,0,A;4,1,B;5,4,C;1,3,D" data-f="(x>=1&&x<=5)?(3+(x-1)*0.25):NaN||3;(x>=4&&x<=5)?(1+(x-4)*3):NaN||3" data-alt="Règle du parallélogramme"></div>"""
GTRANS = r"""<div class="g" data-x="-1,9" data-y="-1,5" data-v="1,1,4,2,u⃗,0;5,0,8,1,,0;2,3,5,4,,0" data-p="1,1,A;4,2,A′" data-alt="Translation : toutes les flèches identiques"></div>"""
GKU = r"""<div class="g" data-x="-1,9" data-y="-3,3" data-v="0,0,2,1,u⃗,0;3,0,7,2,2u⃗,2;6,-1,4,-2,−u⃗,1" data-alt="u, 2u et -u"></div>"""
GEQ = r"""<div class="g" data-x="-1,9" data-y="-2,5" data-v="0,0,2,1,u⃗,0;3,2,5,3,a⃗,1;6,0,8,-1,b⃗,2;7,3,5,2,c⃗,3" data-alt="Quatre vecteurs u, a, b, c"></div>"""
GSUM = r"""<div class="g" data-x="-1,10" data-y="-1,7" data-v="0,0,3,1,u⃗,0;0,0,1,2,v⃗,0;5,0,9,3,1,1;5,4,7,3,2,1;0,4,2,7,3,1" data-alt="u, v et trois propositions"></div>"""
GTR = r"""<div class="g" data-x="-1,9" data-y="-2,5" data-v="4,-1,7,0,u⃗,0" data-p="1,2,A" data-alt="Point A et vecteur u"></div>"""
GBIL = r"""<div class="g" data-x="-1,9" data-y="-1,6" data-p="0,0,A;3,1,B;4,3,C;1,2,D" data-alt="Points A, B, C, D sur quadrillage"></div>"""

CH = dict(
id="vecteurs", part="geometrie", train="vecteurs",
title="Vecteurs (1) : translation, somme, Chasles",
sub="Translation · vecteurs égaux · somme et relation de Chasles · produit par un réel · milieu · projeté orthogonal",
transition=r"Les élèves de ta promotion n’ont pas découvert les vecteurs au collège : les consignes nationales demandent de les traiter en 2026-2027 « comme dans l’ancien programme » (translation, somme, Chasles, projeté orthogonal). Les coordonnées et la colinéarité sont dans le chapitre suivant, « Vecteurs (2) ».",
objectifs=[
 "Associer un vecteur à une translation ; connaître direction, sens et norme.",
 "Reconnaître et construire des vecteurs égaux ; faire le lien avec le parallélogramme.",
 "Construire la somme de deux vecteurs (bout à bout ou règle du parallélogramme) et une différence.",
 "Utiliser la relation de Chasles pour simplifier une somme de vecteurs.",
 "Construire $k\\vec u$ ; reconnaître des vecteurs colinéaires (même direction).",
 "Caractériser le milieu d’un segment par une égalité vectorielle ; démontrer une égalité vectorielle.",
 "Connaître le projeté orthogonal d’un point sur une droite ; démontrer $\\cos^2\\alpha+\\sin^2\\alpha=1$.",
],
fiche=r"""
<h3>1. Translation et vecteur</h3>
<p>Une <b>translation</b> fait glisser toute la figure : chaque point se déplace dans la même direction, le même sens, et de la même longueur. Sur un quadrillage, c’est « avancer de 3 carreaux vers la droite et monter de 1 », pour <b>tous</b> les points.</p>
""" + GTRANS + r"""
<div class="box def"><b>Définition</b>La translation qui envoie $A$ sur $A'$ est la translation de <b>vecteur</b> $\overrightarrow{AA'}$. Un vecteur est caractérisé par :
<ul><li>sa <b>direction</b> : celle de la droite $(AA')$ ;</li><li>son <b>sens</b> : de $A$ vers $A'$ ;</li><li>sa <b>norme</b> (longueur), notée $\|\overrightarrow{AA'}\|=AA'$.</li></ul>
Toutes les flèches bleues ci-dessus représentent le <b>même</b> vecteur $\vec u$ : un vecteur n’a pas de position fixe.</div>

<h3>2. Vecteurs égaux, parallélogramme</h3>
<div class="box prop"><b>Propriété</b>Deux vecteurs sont <b>égaux</b> s’ils ont même direction, même sens et même norme.
$$\overrightarrow{AB}=\overrightarrow{DC}\iff ABCD\text{ est un parallélogramme (éventuellement aplati)}$$
Attention à l’ordre des lettres : on suit le tour $A\to B\to C\to D$.</div>
<div class="box def"><b>Vocabulaire</b>$\overrightarrow{AA}=\vec0$ est le <b>vecteur nul</b>. $\overrightarrow{BA}$ est l’<b>opposé</b> de $\overrightarrow{AB}$ : même direction, même norme, sens contraire. On écrit $\overrightarrow{BA}=-\overrightarrow{AB}$.</div>

<h3>3. Somme de deux vecteurs</h3>
<div class="box retenir"><b>Relation de Chasles</b>$$\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$$ Faire la translation de vecteur $\overrightarrow{AB}$ puis celle de vecteur $\overrightarrow{BC}$, c’est faire celle de vecteur $\overrightarrow{AC}$. On met les vecteurs <b>bout à bout</b>.</div>
""" + GV1 + r"""
<div class="box prop"><b>Règle du parallélogramme</b>Si $ABCD$ est un parallélogramme, $\overrightarrow{AB}+\overrightarrow{AD}=\overrightarrow{AC}$ : la somme de deux vecteurs de même origine est la <b>diagonale</b>.</div>
""" + GPAR + r"""
<div class="box def"><b>Différence</b>$\vec u-\vec v=\vec u+(-\vec v)$ : on ajoute l’opposé. Exemple : $\overrightarrow{AB}-\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{CA}=\overrightarrow{CA}+\overrightarrow{AB}=\overrightarrow{CB}$.</div>

<h3>4. Produit d’un vecteur par un réel</h3>
<div class="box def"><b>Définition</b>Pour $k\neq0$ et $\vec u\neq\vec0$, le vecteur $k\vec u$ :
<ul><li>a la <b>même direction</b> que $\vec u$ ;</li><li>a le <b>même sens</b> si $k>0$, le sens <b>contraire</b> si $k<0$ ;</li><li>a pour norme $|k|\times\|\vec u\|$.</li></ul></div>
""" + GKU + r"""
<div class="box def"><b>Colinéarité</b>$\vec u$ et $\vec v$ sont <b>colinéaires</b> s’il existe un réel $k$ tel que $\vec v=k\vec u$ (on considère aussi que $\vec0$ est colinéaire à tout vecteur). Des vecteurs colinéaires ont la même direction : ils sont « parallèles ».</div>
<div class="box prop"><b>Milieu</b>$I$ est le milieu de $[AB]$ $$\iff\overrightarrow{AI}=\overrightarrow{IB}\iff\overrightarrow{AI}=\tfrac12\overrightarrow{AB}\iff\overrightarrow{IA}+\overrightarrow{IB}=\vec0$$</div>

<h3>5. Projeté orthogonal et trigonométrie</h3>
<div class="box def"><b>Définition</b>Le <b>projeté orthogonal</b> d’un point $M$ sur une droite $d$ est le point $H$ de $d$ tel que $(MH)\perp d$.</div>
<details class="demo"><summary>Démonstration : $H$ est le point de $d$ le plus proche de $M$</summary>
<p>Soit $N$ un autre point de $d$. Le triangle $MHN$ est rectangle en $H$, donc par Pythagore $MN^2=MH^2+HN^2>MH^2$ (car $HN>0$). Donc $MN>MH$.</p></details>
<div class="box retenir"><b>Trigonométrie (triangle rectangle)</b>$\cos\alpha=\dfrac{\text{adjacent}}{\text{hypoténuse}}$, $\sin\alpha=\dfrac{\text{opposé}}{\text{hypoténuse}}$, $\tan\alpha=\dfrac{\text{opposé}}{\text{adjacent}}$, et $\cos^2\alpha+\sin^2\alpha=1$.</div>
<details class="demo"><summary>Démonstration : $\cos^2\alpha+\sin^2\alpha=1$</summary>
<p>Dans un triangle $ABC$ rectangle en $C$, avec $\alpha=\widehat{A}$ : $\cos^2\alpha+\sin^2\alpha=\dfrac{AC^2}{AB^2}+\dfrac{BC^2}{AB^2}=\dfrac{AC^2+BC^2}{AB^2}=\dfrac{AB^2}{AB^2}=1$ par Pythagore.</p></details>
""",
pieges=[
 r"$\overrightarrow{AB}=\overrightarrow{DC}$ (et non $\overrightarrow{CD}$) traduit que $ABCD$ est un parallélogramme.",
 r"$\overrightarrow{AB}$ et $\overrightarrow{BA}$ ne sont pas égaux : ils sont <b>opposés</b>.",
 r"Dans Chasles, les lettres doivent « s’enchaîner » : $\overrightarrow{AB}+\overrightarrow{BC}$ oui ; pour $\overrightarrow{AB}+\overrightarrow{CB}$, on écrit d’abord $\overrightarrow{CB}=-\overrightarrow{BC}$… ou on change l’ordre de la somme.",
 r"$\|\vec u+\vec v\|$ n’est en général <b>pas</b> égal à $\|\vec u\|+\|\vec v\|$ : les longueurs ne s’additionnent pas (sauf si les vecteurs ont même direction et même sens).",
 r"$I$ milieu de $[AB]$ s’écrit $\overrightarrow{AI}=\overrightarrow{IB}$, pas $\overrightarrow{AI}=\overrightarrow{BI}$.",
 r"On ne multiplie pas deux vecteurs entre eux en Seconde : $\overrightarrow{AB}\times\overrightarrow{BC}$ n’a pas de sens.",
],
methodes=[
dict(t="Reconnaître des vecteurs égaux sur un quadrillage", html=r"""
<div class="step"><span>1</span><div>Pour chaque flèche, compte le déplacement de l’origine à l’extrémité : « $x$ carreaux à droite (ou à gauche), $y$ carreaux en haut (ou en bas) ».</div></div>
<div class="step"><span>2</span><div>Deux vecteurs sont égaux s’ils ont <b>exactement</b> le même déplacement (même sens compris).</div></div>
""" + GEQ + r"""
<p>$\vec u$ : 2 à droite, 1 en haut. $\vec a$ : 2 à droite, 1 en haut → $\vec a=\vec u$. $\vec b$ : 2 à droite, 1 en bas → direction différente. $\vec c$ : 2 à gauche, 1 en bas → $\vec c=-\vec u$ (opposé).</p>
"""),
dict(t="Construire une somme, une différence, un multiple", html=r"""
<p><b>Somme $\vec u+\vec v$</b> : trace $\vec u$, puis trace $\vec v$ <b>à partir de l’extrémité</b> de $\vec u$. La somme va de l’origine de $\vec u$ à l’extrémité de $\vec v$.</p>
<p><b>Différence $\vec u-\vec v$</b> : même chose avec $-\vec v$ (la flèche $\vec v$ retournée).</p>
<p><b>$k\vec u$</b> : sur un quadrillage, on multiplie les déplacements par $k$. Si $\vec u$ = « 2 à droite, 1 en haut », alors $3\vec u$ = « 6 à droite, 3 en haut » et $-\vec u$ = « 2 à gauche, 1 en bas ».</p>
""" + GKU),
dict(t="Simplifier avec la relation de Chasles", html=r"""
<div class="step"><span>1</span><div>Transforme les soustractions : $-\overrightarrow{AC}=\overrightarrow{CA}$.</div></div>
<div class="step"><span>2</span><div>Change l’ordre des termes (une somme de vecteurs se calcule dans n’importe quel ordre) pour que les lettres s’enchaînent.</div></div>
<div class="step"><span>3</span><div>Applique Chasles autant de fois que nécessaire.</div></div>
<div class="box ex"><b>Exemples</b>
<ul><li>$\overrightarrow{AB}-\overrightarrow{AC}+\overrightarrow{BC}=\overrightarrow{CA}+\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{CB}+\overrightarrow{BC}=\vec0$.</li>
<li>$2\overrightarrow{EF}+\overrightarrow{FG}-\overrightarrow{EF}=\overrightarrow{EF}+\overrightarrow{FG}=\overrightarrow{EG}$.</li></ul></div>
"""),
dict(t="Traduire une égalité vectorielle en figure", html=r"""
<div class="box ex"><b>Exemples</b>
<ul><li>$\overrightarrow{AD}=\overrightarrow{AB}+\overrightarrow{AC}$ : par la règle du parallélogramme, $ABDC$ est un parallélogramme ($D$ est le 4ᵉ sommet, en face de $A$).</li>
<li>$\overrightarrow{AE}=2\overrightarrow{AB}$ : $E$ est sur la demi-droite $[AB)$, deux fois plus loin : $B$ est le milieu de $[AE]$.</li>
<li>$\overrightarrow{AF}=-\overrightarrow{AB}$ : $F$ est le symétrique de $B$ par rapport à $A$.</li></ul></div>
"""),
dict(t="Démontrer une égalité vectorielle", html=r"""
<div class="step"><span>1</span><div>Pars d’un membre de l’égalité et « intercale » des points avec Chasles : $\overrightarrow{AB}=\overrightarrow{AI}+\overrightarrow{IB}$.</div></div>
<div class="step"><span>2</span><div>Utilise les hypothèses (milieu, parallélogramme) pour remplacer des vecteurs.</div></div>
<div class="box ex"><b>Exemple</b>$I$ est le milieu de $[BC]$. Montrer que $\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AI}$.<br>
$\overrightarrow{AB}+\overrightarrow{AC}=\overrightarrow{AI}+\overrightarrow{IB}+\overrightarrow{AI}+\overrightarrow{IC}=2\overrightarrow{AI}+(\overrightarrow{IB}+\overrightarrow{IC})=2\overrightarrow{AI}$, car $\overrightarrow{IB}+\overrightarrow{IC}=\vec0$.</div>
<div class="box ex"><b>Exemple : droite des milieux</b>$M$ milieu de $[AB]$, $N$ milieu de $[AC]$.
$\overrightarrow{MN}=\overrightarrow{MA}+\overrightarrow{AN}=\tfrac12\overrightarrow{BA}+\tfrac12\overrightarrow{AC}=\tfrac12(\overrightarrow{BA}+\overrightarrow{AC})=\tfrac12\overrightarrow{BC}$.
Donc $(MN)\parallel(BC)$ et $MN=\frac12BC$.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Sur ce quadrillage, quel vecteur est égal à $\vec u$ ?"+GEQ,opts=[r"$\vec a$",r"$\vec b$",r"$\vec c$","aucun"],a=0,hint=r"Compte les carreaux : à droite/gauche, puis en haut/bas.",sol=r"$\vec u$ et $\vec a$ : 2 carreaux à droite, 1 en haut. $\vec b$ descend ; $\vec c$ va dans le sens contraire ($\vec c=-\vec u$)."),
dict(lvl=1,type="qcm",q=r"Avec la même figure, que peut-on dire de $\vec c$ ?"+GEQ,opts=[r"$\vec c=-\vec u$",r"$\vec c=\vec u$",r"$\vec c=2\vec u$",r"$\vec c$ et $\vec u$ n’ont pas la même direction"],a=0,sol=r"$\vec c$ : 2 à gauche, 1 en bas. Même direction et même longueur que $\vec u$, mais sens contraire : c’est l’opposé."),
dict(lvl=1,type="vf",q=r"$\overrightarrow{AB}=\overrightarrow{BA}$",a=False,sol=r"Faux : ils ont la même direction et la même norme, mais des sens contraires. $\overrightarrow{BA}=-\overrightarrow{AB}$."),
dict(lvl=1,type="qcm",q=r"$ABCD$ est un parallélogramme. Quel vecteur est égal à $\overrightarrow{AB}$ ?",opts=[r"$\overrightarrow{DC}$",r"$\overrightarrow{CD}$",r"$\overrightarrow{BC}$",r"$\overrightarrow{AD}$"],a=0,sol=r"Dans le parallélogramme $ABCD$, les côtés $[AB]$ et $[DC]$ sont parallèles, de même longueur et « dans le même sens » : $\overrightarrow{AB}=\overrightarrow{DC}$."),
dict(lvl=1,type="num",q=r"Le point $A'$ est l’image de $A$ par la translation de vecteur $\vec u$. Lis les coordonnées de $A'$ sur le quadrillage."+GTR,fields=["$x_{A'}$","$y_{A'}$"],a=[4,3],hint=r"$\vec u$ : combien de carreaux à droite ? en haut ? Fais le même déplacement à partir de $A$.",sol=r"$\vec u$ = 3 carreaux à droite, 1 en haut. À partir de $A(1\,;2)$ : $A'(4\,;3)$."),
dict(lvl=1,type="qcm",q=r"$\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}=$",opts=[r"$\overrightarrow{AD}$",r"$\overrightarrow{DA}$",r"$\overrightarrow{AC}$",r"$\overrightarrow{BD}$"],a=0,sol=r"Chasles deux fois : $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$, puis $\overrightarrow{AC}+\overrightarrow{CD}=\overrightarrow{AD}$."),
dict(lvl=2,type="qcm",q=r"$\overrightarrow{AC}+\overrightarrow{CB}=$",opts=[r"$\overrightarrow{AB}$",r"$\overrightarrow{BA}$",r"$\overrightarrow{CC}$",r"$\overrightarrow{AC}$"],a=0,sol=r"Les lettres s’enchaînent ($C$ au milieu) : $\overrightarrow{AB}$."),
dict(lvl=2,type="qcm",q=r"$\overrightarrow{MA}+\overrightarrow{AN}-\overrightarrow{MN}=$",opts=[r"$\vec0$",r"$2\overrightarrow{MN}$",r"$\overrightarrow{AN}$",r"$\overrightarrow{NM}$"],a=0,sol=r"$\overrightarrow{MA}+\overrightarrow{AN}=\overrightarrow{MN}$, et $\overrightarrow{MN}-\overrightarrow{MN}=\vec0$."),
dict(lvl=2,type="qcm",q=r"Laquelle des flèches numérotées représente $\vec u+\vec v$ ?"+GSUM,opts=["la flèche 1","la flèche 2","la flèche 3"],a=0,hint=r"Mets $\vec v$ au bout de $\vec u$ : où arrives-tu en partant de l’origine ?",sol=r"$\vec u$ = 3 à droite, 1 en haut ; $\vec v$ = 1 à droite, 2 en haut. Au total : 4 à droite, 3 en haut, c’est la flèche 1. (La flèche 2 est $\vec u-\vec v$.)"),
dict(lvl=2,type="qcm",q=r"Le vecteur $-2\vec u$ a…",opts=[r"la même direction que $\vec u$, le sens contraire, une norme double",r"la même direction et le même sens que $\vec u$, une norme double",r"une direction différente de celle de $\vec u$",r"la même norme que $\vec u$"],a=0,sol=r"$k=-2$ : même direction (colinéaire), sens contraire car $k<0$, norme $|-2|\times\|\vec u\|=2\|\vec u\|$."),
dict(lvl=2,type="qcm",q=r"$I$ est le milieu de $[AB]$ si et seulement si :",opts=[r"$\overrightarrow{AI}=\overrightarrow{IB}$",r"$\overrightarrow{AI}=\overrightarrow{BI}$",r"$\overrightarrow{IA}=\overrightarrow{IB}$",r"$\overrightarrow{AB}=2\overrightarrow{BI}$"],a=0,sol=r"De $A$ à $I$ puis de $I$ à $B$ : même déplacement. ($\overrightarrow{IA}$ et $\overrightarrow{IB}$ sont opposés ; et $\overrightarrow{AB}=2\overrightarrow{IB}$, pas $2\overrightarrow{BI}$.)"),
dict(lvl=2,type="qcm",q=r"$2\overrightarrow{AB}+\overrightarrow{BC}-\overrightarrow{AB}=$",opts=[r"$\overrightarrow{AC}$",r"$\overrightarrow{AB}+\overrightarrow{AC}$",r"$3\overrightarrow{AC}$",r"$\overrightarrow{CA}$"],a=0,sol=r"$2\overrightarrow{AB}-\overrightarrow{AB}=\overrightarrow{AB}$, puis $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$."),
dict(lvl=2,type="qcm",q=r"$ABC$ est un triangle et $D$ est le point tel que $\overrightarrow{AD}=\overrightarrow{AB}+\overrightarrow{AC}$. Alors :",opts=[r"$ABDC$ est un parallélogramme",r"$ABCD$ est un parallélogramme",r"$D$ est le milieu de $[BC]$",r"$D=A$"],a=0,sol=r"Règle du parallélogramme : la somme de deux vecteurs de même origine $A$ est la diagonale issue de $A$. Le parallélogramme est $ABDC$ (on fait le tour $A\to B\to D\to C$)."),
dict(lvl=2,type="qcm",q=r"$\overrightarrow{AE}=2\overrightarrow{AB}$. Que peut-on dire du point $B$ ?",opts=[r"$B$ est le milieu de $[AE]$",r"$E$ est le milieu de $[AB]$",r"$A$ est le milieu de $[BE]$",r"$A$, $B$, $E$ ne sont pas alignés"],a=0,sol=r"$\overrightarrow{AB}=\frac12\overrightarrow{AE}$ : $B$ est à mi-chemin entre $A$ et $E$."),
dict(lvl=3,type="open",q=r"Démontre que pour tous points $A$, $B$, $C$, $D$ : $\overrightarrow{AB}+\overrightarrow{CD}=\overrightarrow{AD}+\overrightarrow{CB}$.",hint=r"Intercale $D$ dans $\overrightarrow{AB}$ et $B$ dans $\overrightarrow{CD}$.",sol=r"$\overrightarrow{AB}+\overrightarrow{CD}=(\overrightarrow{AD}+\overrightarrow{DB})+(\overrightarrow{CB}+\overrightarrow{BD})=\overrightarrow{AD}+\overrightarrow{CB}+(\overrightarrow{DB}+\overrightarrow{BD})=\overrightarrow{AD}+\overrightarrow{CB}$, car $\overrightarrow{DB}+\overrightarrow{BD}=\overrightarrow{DD}=\vec0$."),
dict(lvl=3,type="open",q=r"$ABCD$ est un parallélogramme et $I$ le milieu de $[AB]$. Démontre que $\overrightarrow{DI}=\overrightarrow{DA}+\frac12\overrightarrow{DC}$.",sol=r"$\overrightarrow{DI}=\overrightarrow{DA}+\overrightarrow{AI}$ (Chasles). $I$ milieu de $[AB]$ : $\overrightarrow{AI}=\frac12\overrightarrow{AB}$. $ABCD$ parallélogramme : $\overrightarrow{AB}=\overrightarrow{DC}$. Donc $\overrightarrow{DI}=\overrightarrow{DA}+\frac12\overrightarrow{DC}$."),
dict(lvl=3,type="open",q=r"$ABC$ est un triangle, $I$ le milieu de $[BC]$. Démontre que $\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AI}$.",sol=r"$\overrightarrow{AB}+\overrightarrow{AC}=\overrightarrow{AI}+\overrightarrow{IB}+\overrightarrow{AI}+\overrightarrow{IC}=2\overrightarrow{AI}+\vec0$, car $I$ milieu de $[BC]$ donne $\overrightarrow{IB}+\overrightarrow{IC}=\vec0$."),
dict(lvl=3,type="num",q=r"$\alpha$ est un angle aigu d’un triangle rectangle et $\cos\alpha=0{,}6$. Calcule $\sin\alpha$.",a=0.8,sol=r"$\sin^2\alpha=1-\cos^2\alpha=1-0{,}36=0{,}64$, et $\sin\alpha>0$, donc $\sin\alpha=0{,}8$."),
],
bilan=dict(titre="Devoir bilan — Vecteurs (1)",duree=55,calc=False,exos=[
dict(intro=r"<p>Recopie les points sur ton quadrillage.</p>"+GBIL,qs=[
 dict(q=r"Décris les déplacements correspondant à $\overrightarrow{AB}$ et à $\overrightarrow{DC}$. Que peux-tu en déduire pour le quadrilatère $ABCD$ ?",pts=2,sol=r"$\overrightarrow{AB}$ : 3 carreaux à droite, 1 en haut. $\overrightarrow{DC}$ : 3 à droite, 1 en haut. Donc $\overrightarrow{AB}=\overrightarrow{DC}$ : $ABCD$ est un parallélogramme."),
 dict(q=r"Place le point $E$, image de $C$ par la translation de vecteur $\overrightarrow{AB}$. Quelle est la nature de $ABEC$ ?",pts=2,sol=r"Depuis $C$ : 3 à droite, 1 en haut, donc $E$ est au point $(7\,;4)$ du quadrillage. $\overrightarrow{CE}=\overrightarrow{AB}$ donc $ABEC$ est un parallélogramme."),
 dict(q=r"Exprime $\overrightarrow{AE}$ en fonction de $\overrightarrow{AB}$ et $\overrightarrow{AD}$.",pts=2,sol=r"$\overrightarrow{AE}=\overrightarrow{AC}+\overrightarrow{CE}$. Or $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$ (parallélogramme $ABCD$) et $\overrightarrow{CE}=\overrightarrow{AB}$. Donc $\overrightarrow{AE}=2\overrightarrow{AB}+\overrightarrow{AD}$."),
]),
dict(intro=r"<p>Relation de Chasles.</p>",qs=[
 dict(q=r"Simplifie : $\vec u=\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CA}$ ; $\vec v=\overrightarrow{AB}-\overrightarrow{CB}+\overrightarrow{CD}$ ; $\vec w=2\overrightarrow{EF}+\overrightarrow{FG}-\overrightarrow{EF}$.",pts=3,sol=r"$\vec u=\overrightarrow{AA}=\vec0$. $\vec v=\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}=\overrightarrow{AD}$. $\vec w=\overrightarrow{EF}+\overrightarrow{FG}=\overrightarrow{EG}$."),
 dict(q=r"Démontre que $\overrightarrow{AB}+\overrightarrow{CD}=\overrightarrow{AD}+\overrightarrow{CB}$.",pts=2,sol=r"$\overrightarrow{AB}+\overrightarrow{CD}=\overrightarrow{AD}+\overrightarrow{DB}+\overrightarrow{CB}+\overrightarrow{BD}=\overrightarrow{AD}+\overrightarrow{CB}+\vec0$."),
 dict(q=r"$ABC$ est un triangle et $I$ le milieu de $[BC]$. Démontre que $\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AI}$.",pts=2,sol=r"$\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AI}+\overrightarrow{IB}+\overrightarrow{IC}=2\overrightarrow{AI}$ car $\overrightarrow{IB}+\overrightarrow{IC}=\vec0$."),
]),
dict(intro=r"<p>$ABC$ est un triangle. $M$ est le milieu de $[AB]$ et $N$ le milieu de $[AC]$.</p>",qs=[
 dict(q=r"Explique comment construire le point $D$ tel que $\overrightarrow{AD}=2\overrightarrow{AB}-\overrightarrow{AC}$.",pts=2,sol=r"$\overrightarrow{AD}=2\overrightarrow{AB}+\overrightarrow{CA}$ : à partir de $A$, on trace $2\overrightarrow{AB}$ (deux fois $\overrightarrow{AB}$, on arrive au symétrique $A'$ de $A$ par rapport à $B$), puis on ajoute $\overrightarrow{CA}$ au bout (même déplacement que de $C$ vers $A$)."),
 dict(q=r"Démontre que $\overrightarrow{MN}=\frac12\overrightarrow{BC}$.",pts=2,sol=r"$\overrightarrow{MN}=\overrightarrow{MA}+\overrightarrow{AN}=\frac12\overrightarrow{BA}+\frac12\overrightarrow{AC}=\frac12(\overrightarrow{BA}+\overrightarrow{AC})=\frac12\overrightarrow{BC}$."),
 dict(q=r"Qu’en déduis-tu pour les droites $(MN)$ et $(BC)$, et pour les longueurs $MN$ et $BC$ ?",pts=1.5,sol=r"$\overrightarrow{MN}$ et $\overrightarrow{BC}$ sont colinéaires : $(MN)\parallel(BC)$. Et $MN=\frac12BC$."),
 dict(q=r"Dans un triangle rectangle, un angle aigu $\alpha$ vérifie $\cos\alpha=0{,}6$. Calcule $\sin\alpha$ en justifiant.",pts=1.5,sol=r"$\cos^2\alpha+\sin^2\alpha=1$ donc $\sin^2\alpha=1-0{,}36=0{,}64$ ; $\sin\alpha>0$ donc $\sin\alpha=0{,}8$."),
]),
]),
)
