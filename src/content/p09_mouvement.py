UNIF = r"""<div class="g" data-x="-0.4,2.9" data-y="-0.5,0.5" data-r="0.3" data-ox="-9" data-gx="0.2" data-gy="0.25" data-p="0,0,M0;0.6,0,M1;1.2,0,M2;1.8,0,M3;2.4,0,M4" data-alt="Chronophotographie : positions régulièrement espacées de 0,6 m (graduations en mètres)"></div><p class="cap">Graduations en mètres.</p>"""
ACC = r"""<div class="g" data-x="-0.5,3.7" data-y="-0.5,0.5" data-r="0.3" data-ox="-9" data-gx="0.2" data-gy="0.25" data-p="0,0,M0,l;0.2,0,M1;0.8,0,M2;1.8,0,M3;3.2,0,M4" data-alt="Chronophotographie : positions de plus en plus espacées (graduations en mètres)"></div><p class="cap">Graduations en mètres.</p>"""
CIRC = r"""<div class="g" data-x="-3,3.4" data-y="-2.8,3" data-ox="-9" data-oy="-9" data-f="Math.sqrt(4-x*x)||3;-Math.sqrt(4-x*x)||3" data-p="2.0,0.0,M0;1.732,1.0,M1,l;1.0,1.732,M2;0.0,2.0,M3;-1.0,1.732,M4,l;-1.732,1.0,M5;-2.0,0.0,M6;-1.732,-1.0,M7;-1.0,-1.732,M8;0,-2.0,M9;1.0,-1.732,M10;1.732,-1.0,M11" data-v="2,0,2,1.4,v⃗0,1;0,2,-1.4,2,v⃗3,1" data-alt="Mouvement circulaire uniforme : positions régulières sur un cercle, vecteurs vitesse tangents"></div>"""
BALLE = r"""<div class="g" data-x="-0.15,2.3" data-y="-0.35,0.35" data-ox="-9" data-gx="0.1" data-gy="0.1" data-xl="x (m)" data-p="0,0,M0;0.1,0,M1;0.3,0,M2;0.6,0,M3;1.0,0,M4;1.5,0,M5;2.1,0,M6" data-alt="Chronophotographie d’une balle : positions à 0 ; 0,1 ; 0,3 ; 0,6 ; 1,0 ; 1,5 ; 2,1 m"></div>"""

CH = dict(
id="pcmouvement", part="mouvement",
title="Décrire un mouvement",
sub="Système, référentiel · relativité du mouvement · trajectoire · vitesse moyenne · vecteur vitesse · chronophotographie",
objectifs=[
 "Choisir un système et un référentiel (terrestre, géocentrique, héliocentrique) ; expliquer que la description d’un mouvement dépend du référentiel.",
 "Modéliser un système par un point ; décrire une trajectoire (rectiligne, circulaire, curviligne).",
 "Calculer une vitesse moyenne $v=\\frac{d}{\\Delta t}$ et convertir m/s et km/h.",
 "Construire le vecteur vitesse en un point d’une chronophotographie à partir du vecteur déplacement $\\overrightarrow{MM'}$.",
 "Caractériser un mouvement rectiligne uniforme, accéléré ou ralenti, et un mouvement circulaire.",
 "Lire un programme Python qui calcule des vitesses à partir de positions.",
],
fiche=r"""
<h3>1. Système et référentiel</h3>
<div class="box def"><b>Définitions</b>
<ul><li>Le <b>système</b> est l’objet dont on étudie le mouvement. On le modélise souvent par un <b>point</b> (son centre).</li>
<li>Le <b>référentiel</b> est l’objet de référence par rapport auquel on décrit le mouvement, muni d’un repère d’espace et d’une horloge.</li></ul></div>
<div class="box retenir"><b>Référentiels usuels</b>
<ul><li><b>terrestre</b> : le sol, un bâtiment (mouvements sur Terre) ;</li>
<li><b>géocentrique</b> : le centre de la Terre et des étoiles lointaines (mouvement de la Lune, des satellites) ;</li>
<li><b>héliocentrique</b> : le centre du Soleil et des étoiles lointaines (mouvement des planètes).</li></ul></div>
<div class="box prop"><b>Relativité du mouvement</b>Le mouvement dépend du référentiel choisi. Un passager assis dans un train est <b>immobile</b> dans le référentiel du train, mais <b>en mouvement</b> dans le référentiel terrestre.</div>

<h3>2. Trajectoire</h3>
<p>La <b>trajectoire</b> est l’ensemble des positions occupées par le point au cours du temps : une droite (mouvement <b>rectiligne</b>), un cercle (<b>circulaire</b>), une courbe quelconque (<b>curviligne</b>). On l’obtient par une <b>chronophotographie</b> : positions successives à intervalles de temps égaux $\Delta t$.</p>

<h3>3. Vitesse</h3>
<div class="box def"><b>Vitesse moyenne</b>$$v=\frac{d}{\Delta t}$$ $d$ : distance parcourue (m), $\Delta t$ : durée (s), $v$ en m/s. Pour passer des km/h aux m/s, on divise par 3,6.</div>
<div class="box def"><b>Vecteur vitesse</b>Entre deux positions voisines $M_i$ et $M_{i+1}$ séparées de $\Delta t$, on approche le vecteur vitesse en $M_i$ par
$$\vec v_i\approx\frac{\overrightarrow{M_iM_{i+1}}}{\Delta t}$$
<ul><li><b>direction</b> : celle de $(M_iM_{i+1})$, tangente à la trajectoire ;</li><li><b>sens</b> : celui du mouvement ;</li><li><b>norme</b> : $v_i=\dfrac{M_iM_{i+1}}{\Delta t}$ ;</li><li><b>origine</b> : le point $M_i$. On le dessine avec une échelle (par exemple 1 cm pour 1 m/s).</li></ul></div>

<h3>4. Types de mouvements</h3>
<p><b>Rectiligne uniforme</b> : positions alignées et régulièrement espacées ; le vecteur vitesse est constant. Ici $\Delta t=0{,}2$ s et $v=\dfrac{0{,}6}{0{,}2}=3$ m/s partout.</p>""" + UNIF + r"""
<p><b>Rectiligne accéléré</b> : positions alignées de plus en plus espacées (la vitesse augmente). <b>Ralenti</b> : de moins en moins espacées.</p>""" + ACC + r"""
<p><b>Circulaire uniforme</b> : positions régulièrement espacées sur un cercle. La norme de la vitesse est constante, mais sa <b>direction change</b> : le vecteur vitesse n’est pas constant.</p>""" + CIRC + r"""

<h3>5. Avec Python</h3>
<pre><code># positions (m) et intervalle de temps (s)
x = [0, 0.2, 0.8, 1.8, 3.2]
dt = 0.2
for i in range(len(x) - 1):
    # vitesse approchée au point Mi
    v = (x[i+1] - x[i]) / dt
    print("v", i, "=", v, "m/s")</code></pre>
""",
pieges=[
 r"On ne peut pas dire qu’un objet « bouge » ou « ne bouge pas » sans préciser le référentiel.",
 r"Dans $v=\frac d{\Delta t}$, la distance est en mètres et la durée en secondes pour obtenir des m/s. $1$ m/s $=3{,}6$ km/h.",
 r"Mouvement circulaire uniforme : la valeur de la vitesse est constante, mais le <b>vecteur</b> vitesse change (sa direction tourne).",
 r"Pour le vecteur vitesse en $M_i$, on utilise le segment $[M_iM_{i+1}]$ et on place l’origine de la flèche en $M_i$.",
],
methodes=[
dict(t="Décrire un mouvement dans un référentiel", html=r"""
<div class="step"><span>1</span><div>Précise le système et le référentiel.</div></div>
<div class="step"><span>2</span><div>Décris la trajectoire (rectiligne, circulaire, curviligne).</div></div>
<div class="step"><span>3</span><div>Décris l’évolution de la vitesse (uniforme, accéléré, ralenti).</div></div>
<div class="box ex"><b>Exemple</b>Dans le référentiel terrestre, une valise posée dans un train qui roule à vitesse constante en ligne droite a un mouvement rectiligne uniforme. Dans le référentiel du train, elle est immobile.</div>
"""),
dict(t="Exploiter une chronophotographie", html=r"""
<div class="step"><span>1</span><div>Regarde l’alignement des points (trajectoire) et l’évolution des écarts (vitesse).</div></div>
<div class="step"><span>2</span><div>Mesure $M_iM_{i+1}$ (avec l’échelle de la figure) et calcule $v_i=\dfrac{M_iM_{i+1}}{\Delta t}$.</div></div>
<div class="step"><span>3</span><div>Trace le vecteur : origine $M_i$, direction $(M_iM_{i+1})$, sens du mouvement, longueur selon l’échelle.</div></div>
""" + ACC + r"""
<div class="box ex"><b>Exemple</b>$\Delta t=0{,}2$ s. En $M_2$ : $M_2M_3=1{,}8-0{,}8=1{,}0$ m, donc $v_2=\dfrac{1{,}0}{0{,}2}=5$ m/s. Avec l’échelle 1 cm pour 1 m/s, la flèche mesure 5 cm.</div>
"""),
dict(t="Calculer et convertir une vitesse moyenne", html=r"""
<div class="box ex"><b>Exemple</b>Un télésiège parcourt $1{,}2$ km en $8{,}0$ min. $d=1\,200$ m, $\Delta t=480$ s. $v=\dfrac{1\,200}{480}=2{,}5$ m/s, soit $2{,}5\times3{,}6=9{,}0$ km/h.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Pour étudier le mouvement d’une voiture sur une route, on choisit le référentiel :",opts=["terrestre","géocentrique","héliocentrique","de la voiture"],a=0,sol=r"Pour un mouvement sur Terre, on utilise le sol : référentiel terrestre."),
dict(lvl=1,type="qcm",q=r"Pour étudier le mouvement de la Lune autour de la Terre, on choisit le référentiel :",opts=["géocentrique","terrestre","héliocentrique"],a=0,sol=r"Référentiel lié au centre de la Terre : géocentrique."),
dict(lvl=1,type="num",q=r"Un coureur parcourt $100$ m en $12{,}5$ s. Vitesse moyenne ?",a=8,unit="m/s",sol=r"$v=\dfrac{100}{12{,}5}=8{,}0$ m/s."),
dict(lvl=1,type="num",q=r"Convertis $90$ km/h en m/s.",a=25,unit="m/s",sol=r"$\dfrac{90}{3{,}6}=25$ m/s."),
dict(lvl=1,type="qcm",q=r"Un passager est assis dans un train qui roule. Il est :",opts=["immobile dans le référentiel du train, en mouvement dans le référentiel terrestre","immobile dans tous les référentiels","en mouvement dans tous les référentiels","en mouvement dans le référentiel du train"],a=0,sol=r"Le mouvement dépend du référentiel : c’est la relativité du mouvement."),
dict(lvl=2,type="qcm",q=r"Quel est le mouvement du point sur cette chronophotographie ?"+UNIF,opts=["rectiligne uniforme","rectiligne accéléré","rectiligne ralenti","circulaire"],a=0,sol=r"Points alignés et régulièrement espacés : rectiligne uniforme."),
dict(lvl=2,type="qcm",q=r"Et sur celle-ci ?"+ACC,opts=["rectiligne accéléré","rectiligne uniforme","rectiligne ralenti","circulaire uniforme"],a=0,sol=r"Points alignés, de plus en plus espacés pour une même durée : la vitesse augmente."),
dict(lvl=2,type="num",q=r"Avec cette chronophotographie ($\Delta t=0{,}2$ s), calcule la vitesse approchée au point $M_2$ (utilise $M_2M_3$)."+ACC,a=5,unit="m/s",sol=r"$M_2M_3=1{,}8-0{,}8=1{,}0$ m ; $v_2=\dfrac{1{,}0}{0{,}2}=5{,}0$ m/s."),
dict(lvl=2,type="qcm",q=r"Dans un mouvement circulaire uniforme :",opts=["la valeur de la vitesse est constante mais le vecteur vitesse change de direction","le vecteur vitesse est constant","la vitesse augmente","la trajectoire est une droite"],a=0,sol=r"Le vecteur vitesse reste tangent au cercle : sa direction tourne."+CIRC),
dict(lvl=2,type="qcm",q=r"En un point de la trajectoire, le vecteur vitesse est :",opts=["tangent à la trajectoire, dans le sens du mouvement","perpendiculaire à la trajectoire","toujours vertical","dirigé vers le centre de la Terre"],a=0,sol=r"Sa direction est celle du déplacement entre deux positions voisines : tangente à la trajectoire."),
dict(lvl=3,type="num",q=r"""Que vaut <code>v</code> quand <code>i</code> vaut 1 ?<pre><code>x = [0, 0.5, 1.0, 1.5]
dt = 0.1
for i in range(len(x) - 1):
    v = (x[i+1] - x[i]) / dt</code></pre>""",a=5,unit="m/s",sol=r"$v=\dfrac{1{,}0-0{,}5}{0{,}1}=5$ m/s (le mouvement est uniforme : on obtient 5 m/s à chaque point)."),
dict(lvl=3,type="num",q=r"On représente les vitesses avec l’échelle 1 cm pour 2 m/s. Quelle longueur doit avoir la flèche d’une vitesse de 5 m/s ?",a=2.5,unit="cm",sol=r"$\dfrac{5}{2}=2{,}5$ cm."),
dict(lvl=3,type="open",q=r"On dit que « le Soleil se lève à l’est ». Explique en quoi cette phrase dépend du référentiel choisi.",sol=r"Dans le référentiel terrestre, le Soleil semble tourner autour de la Terre (il « se lève »). Dans le référentiel héliocentrique, le Soleil est fixe et c’est la Terre qui tourne sur elle-même : la phrase décrit un mouvement apparent, lié au choix du référentiel terrestre."),
],
bilan=dict(titre="Devoir bilan — Décrire un mouvement",duree=50,calc=True,exos=[
dict(intro=r"<p>Un skieur est assis sur un télésiège qui monte en ligne droite à vitesse constante.</p>",qs=[
 dict(q=r"Décris le mouvement du skieur dans le référentiel du télésiège, puis dans le référentiel terrestre.",pts=2,sol=r"Dans le référentiel du télésiège : immobile. Dans le référentiel terrestre : mouvement rectiligne uniforme."),
 dict(q=r"Qu’est-ce que le référentiel héliocentrique ? Quel mouvement y étudie-t-on ?",pts=2,sol=r"Référentiel lié au centre du Soleil et à des étoiles lointaines ; on y étudie le mouvement des planètes, dont la Terre (trajectoire quasi circulaire)."),
 dict(q=r"Le télésiège parcourt $1{,}2$ km en $8{,}0$ min. Calcule sa vitesse moyenne en m/s puis en km/h.",pts=2,sol=r"$v=\dfrac{1\,200}{480}=2{,}5$ m/s, soit $9{,}0$ km/h."),
]),
dict(intro=r"<p>Chronophotographie d’une balle qui roule ($\Delta t=0{,}10$ s entre deux positions).</p>"+BALLE,qs=[
 dict(q=r"Quelle est la nature du mouvement ? Justifie.",pts=1.5,sol=r"Rectiligne (points alignés) et accéléré (les écarts augmentent : 0,1 ; 0,2 ; 0,3 ; 0,4 ; 0,5 ; 0,6 m)."),
 dict(q=r"Calcule les vitesses approchées aux points $M_1$ et $M_4$.",pts=2,sol=r"$v_1=\dfrac{M_1M_2}{\Delta t}=\dfrac{0{,}2}{0{,}10}=2{,}0$ m/s ; $v_4=\dfrac{M_4M_5}{\Delta t}=\dfrac{0{,}5}{0{,}10}=5{,}0$ m/s."),
 dict(q=r"Représente ces deux vecteurs vitesse avec l’échelle 1 cm pour 1 m/s (décris-les).",pts=2.5,sol=r"Origines en $M_1$ et $M_4$, horizontaux, orientés vers la droite (sens du mouvement), de longueurs 2,0 cm et 5,0 cm."),
 dict(q=r"Calcule la vitesse moyenne entre $M_0$ et $M_6$.",pts=2,sol=r"$d=2{,}1$ m en $6\times0{,}10=0{,}60$ s : $v=\dfrac{2{,}1}{0{,}60}=3{,}5$ m/s."),
]),
dict(intro=r"""<p>On traite les positions de la balle avec ce programme :</p><pre><code>x = [0, 0.1, 0.3, 0.6, 1.0, 1.5, 2.1]
dt = 0.1
for i in range(len(x) - 1):
    v = (x[i+1] - x[i]) / dt
    print(i, v)</code></pre>""",qs=[
 dict(q=r"Que calcule ce programme ?",pts=2,sol=r"Les vitesses approchées en chaque point $M_i$ : distance entre deux positions successives divisée par $\Delta t$."),
 dict(q=r"Quelle valeur affiche-t-il pour $i=2$ ?",pts=2,sol=r"$\dfrac{0{,}6-0{,}3}{0{,}1}=3{,}0$ m/s (Python peut afficher 2.9999999999999996, à cause des arrondis des nombres à virgule)."),
 dict(q=r"Comment reconnaîtrait-on un mouvement uniforme dans l’affichage ?",pts=2,sol=r"Toutes les vitesses affichées seraient égales."),
]),
]),
)
