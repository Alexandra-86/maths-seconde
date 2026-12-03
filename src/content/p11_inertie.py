CHUTE = r"""<div class="g" data-x="-1.5,2.5" data-y="-5.6,0.6" data-ox="-9" data-oy="-9" data-gx="0.5" data-gy="0.5" data-p="0,0,M0,t;0,-0.2,M1,l;0,-0.78,M2,l;0,-1.76,M3,l;0,-3.14,M4,l;0,-4.9,M5,l" data-v="0.5,-0.78,0.5,-2.2,v⃗2,0;1.1,-1.76,1.1,-3.72,v⃗3,0" data-alt="Chronophotographie d’une chute libre verticale : positions de plus en plus espacées vers le bas, vecteurs vitesse verticaux de plus en plus longs"></div>"""
DV = r"""<div class="g" data-x="-1,7" data-y="-1,4.5" data-ox="-9" data-oy="-9" data-v="0,0,3,0,v⃗i,0;0,0,4,2.5,v⃗i+1,1;3,0,4,2.5,Δv⃗,2" data-alt="Construction du vecteur variation de vitesse : différence entre deux vecteurs vitesse successifs"></div>"""

CH = dict(
id="pcinertie", part="mouvement",
title="Le principe d’inertie",
sub="Forces qui se compensent · immobilité et mouvement rectiligne uniforme · contraposée · variation de vitesse et forces · chute libre",
objectifs=[
 "Utiliser le modèle du point matériel.",
 "Énoncer le principe d’inertie et l’utiliser pour déduire la nature d’un mouvement ou les forces qui s’exercent.",
 "Utiliser la contraposée : si le mouvement n’est pas rectiligne uniforme, les forces ne se compensent pas.",
 "Relier la variation du vecteur vitesse entre deux instants voisins à la somme des forces (direction et sens).",
 "Étudier le cas de la chute libre verticale, avec ou sans vitesse initiale.",
],
fiche=r"""
<h3>1. Le principe d’inertie</h3>
<div class="box prop"><b>Principe d’inertie (première loi de Newton)</b>Dans le référentiel terrestre, si les forces qui s’exercent sur un système <b>se compensent</b> (ou s’il n’en subit aucune), alors ce système est <b>immobile</b> ou en <b>mouvement rectiligne uniforme</b>. Et réciproquement.</div>
<p>« Se compensent » signifie que leur somme vectorielle est nulle : $\vec F_1+\vec F_2+\dots=\vec0$. Pour deux forces : même direction, sens opposés, même valeur.</p>
<div class="box ex"><b>Exemples</b>
<ul><li>Un livre posé sur une table est immobile : son poids et l’action de la table se compensent.</li>
<li>Un palet glisse sur une glace parfaite (sans frottement) : poids et action de la glace se compensent, il continue en ligne droite à vitesse constante.</li>
<li>Une voiture roule en ligne droite à vitesse constante : la force motrice compense les frottements, et l’action de la route compense le poids.</li></ul></div>

<h3>2. La contraposée</h3>
<div class="box retenir"><b>À retenir</b>Si un système n’est <b>ni immobile, ni en mouvement rectiligne uniforme</b> (il accélère, ralentit ou tourne), alors les forces qui s’exercent sur lui <b>ne se compensent pas</b>.</div>
<p>Un satellite en orbite circulaire, même à vitesse constante, change de direction : les forces ne se compensent pas (il n’est soumis qu’à l’attraction de la Terre).</p>

<h3>3. Variation de la vitesse et forces</h3>
<div class="box prop"><b>Propriété</b>Entre deux instants voisins, la <b>variation du vecteur vitesse</b> $\Delta\vec v=\vec v_{i+1}-\vec v_i$ a la même direction et le même sens que la <b>somme des forces</b> exercées sur le système.</div>
""" + DV + r"""
<ul><li>Somme des forces dans le sens du mouvement : la vitesse augmente.</li><li>Dans le sens opposé : la vitesse diminue.</li><li>Perpendiculaire au mouvement : la trajectoire tourne.</li></ul>

<h3>4. La chute libre verticale</h3>
<div class="box def"><b>Chute libre</b>Un objet est en <b>chute libre</b> s’il n’est soumis qu’à son <b>poids</b> (on néglige l’action de l’air). La somme des forces est verticale vers le bas : le vecteur vitesse varie vers le bas.</div>
""" + CHUTE + r"""
<ul><li>Lâché sans vitesse initiale : il tombe de plus en plus vite (écarts croissants).</li><li>Lancé vers le haut : sa vitesse diminue pendant la montée ($\Delta\vec v$ opposé au mouvement), s’annule au sommet, puis il redescend de plus en plus vite.</li></ul>
""",
pieges=[
 r"« Mouvement rectiligne uniforme » ne veut pas dire « aucune force » : les forces peuvent se compenser.",
 r"Au sommet de la trajectoire d’une balle lancée vers le haut, la vitesse est nulle, mais le poids, lui, ne l’est pas : la balle n’est pas « en équilibre ».",
 r"Un mouvement circulaire uniforme n’est pas uniforme au sens du principe d’inertie : la direction de la vitesse change, donc les forces ne se compensent pas.",
 r"Le principe d’inertie s’applique dans le référentiel terrestre (ou géocentrique, héliocentrique), pas dans un bus qui freine.",
],
methodes=[
dict(t="Déduire la nature du mouvement à partir des forces", html=r"""
<div class="step"><span>1</span><div>Fais l’inventaire des forces (poids, action d’un support, d’un fil, frottements…).</div></div>
<div class="step"><span>2</span><div>Se compensent-elles ? Si oui : immobile ou mouvement rectiligne uniforme. Si non : la vitesse varie dans le sens de la somme des forces.</div></div>
"""),
dict(t="Déduire les forces à partir du mouvement", html=r"""
<div class="step"><span>1</span><div>Décris le mouvement dans le référentiel terrestre.</div></div>
<div class="step"><span>2</span><div>Immobile ou rectiligne uniforme : les forces se compensent, et on peut en déduire une force inconnue.</div></div>
<div class="box ex"><b>Exemple</b>Un parachutiste de poids $784$ N descend à vitesse constante en ligne droite : la force de l’air compense son poids, elle vaut $784$ N, verticale vers le haut.</div>
"""),
dict(t="Construire la variation du vecteur vitesse", html=r"""
<div class="step"><span>1</span><div>Trace $\vec v_i$ et $\vec v_{i+1}$ à partir d’un même point.</div></div>
<div class="step"><span>2</span><div>$\Delta\vec v$ va de l’extrémité de $\vec v_i$ à l’extrémité de $\vec v_{i+1}$.</div></div>
<div class="step"><span>3</span><div>La somme des forces a la même direction et le même sens que $\Delta\vec v$.</div></div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"D’après le principe d’inertie, si les forces exercées sur un objet se compensent, il est :",opts=["immobile ou en mouvement rectiligne uniforme","forcément immobile","en mouvement accéléré","en mouvement circulaire"],a=0,sol=r"C’est l’énoncé du principe d’inertie."),
dict(lvl=1,type="qcm",q=r"Un palet glisse sur une glace sans frottement. Son mouvement est :",opts=["rectiligne uniforme","rectiligne ralenti","rectiligne accéléré","circulaire"],a=0,sol=r"Le poids et l’action de la glace se compensent : il continue en ligne droite à vitesse constante."),
dict(lvl=1,type="vf",q=r"Un objet en mouvement rectiligne uniforme ne subit aucune force.",a=False,sol=r"Faux : il peut subir des forces qui se compensent (une voiture à vitesse constante, par exemple)."),
dict(lvl=1,type="qcm",q=r"Une voiture roule en ligne droite à vitesse constante. Les forces qui s’exercent sur elle :",opts=["se compensent","ne se compensent pas","sont toutes nulles"],a=0,sol=r"Mouvement rectiligne uniforme : d’après le principe d’inertie, les forces se compensent."),
dict(lvl=2,type="qcm",q=r"Un satellite décrit un cercle à vitesse constante autour de la Terre. Les forces qui s’exercent sur lui :",opts=["ne se compensent pas","se compensent","n’existent pas dans l’espace"],a=0,sol=r"Le mouvement n’est pas rectiligne : par la contraposée du principe d’inertie, les forces ne se compensent pas (seule l’attraction terrestre agit)."),
dict(lvl=2,type="qcm",q=r"Un objet lâché sans vitesse initiale est en chute libre. Alors :",opts=["il n’est soumis qu’à son poids et sa vitesse augmente","les forces se compensent et sa vitesse est constante","il n’est soumis à aucune force"],a=0,sol=r"En chute libre, seule agit le poids, vertical vers le bas : la vitesse augmente vers le bas."+CHUTE),
dict(lvl=2,type="qcm",q=r"Une balle est lancée verticalement vers le haut (frottements négligés). Pendant la montée :",opts=["sa vitesse diminue, car le poids est opposé au mouvement","sa vitesse est constante","sa vitesse augmente","aucune force ne s’exerce sur elle"],a=0,sol=r"$\Delta\vec v$ a le sens du poids (vers le bas), opposé au mouvement : la vitesse diminue."),
dict(lvl=2,type="qcm",q=r"Dans un bus qui freine brusquement, les passagers debout partent vers l’avant. Pourquoi ?",opts=["par inertie, leur corps tend à garder sa vitesse","le bus les pousse vers l’avant","leur poids augmente","une force les attire vers l’avant"],a=0,sol=r"Dans le référentiel terrestre, aucune force ne ralentit assez vite leur corps : il continue sur sa lancée, alors que le bus ralentit."),
dict(lvl=2,type="num",q=r"Un parachutiste de poids $800$ N descend en ligne droite à vitesse constante. Quelle est la valeur de la force exercée par l’air ?",a=800,unit="N",sol=r"Mouvement rectiligne uniforme : les forces se compensent, la force de l’air vaut $800$ N, verticale vers le haut."),
dict(lvl=3,type="qcm",q=r"Une voiture prend un virage à gauche à vitesse constante. La somme des forces qui s’exercent sur elle est dirigée :",opts=["vers l’intérieur du virage (vers la gauche)","vers l’avant","vers l’arrière","elle est nulle"],a=0,sol=r"La direction du vecteur vitesse tourne vers la gauche : $\Delta\vec v$, donc la somme des forces, est dirigée vers l’intérieur du virage."),
dict(lvl=3,type="qcm",q=r"Sur la chronophotographie d’une balle qui tombe, les écarts entre positions augmentent. On en déduit que :",opts=["les forces ne se compensent pas et leur somme est vers le bas","les forces se compensent","la somme des forces est vers le haut","la balle n’est soumise à aucune force"],a=0,sol=r"Mouvement accéléré vers le bas : par la contraposée, les forces ne se compensent pas, et leur somme a le sens de $\Delta\vec v$, vers le bas."),
dict(lvl=3,type="open",q=r"Explique, avec le principe d’inertie, pourquoi la ceinture de sécurité est indispensable lors d’un choc frontal.",sol=r"Lors du choc, la voiture s’arrête brutalement. Sans force pour le retenir, le corps du passager continue, par inertie, en ligne droite à la vitesse qu’il avait (il est projeté vers l’avant). La ceinture exerce sur lui une force opposée au mouvement qui le ralentit avec la voiture."),
],
bilan=dict(titre="Devoir bilan — Le principe d’inertie",duree=50,calc=True,exos=[
dict(intro=r"<p>Un joueur de curling lance une pierre sur la glace.</p>",qs=[
 dict(q=r"On suppose les frottements nuls. Après le lancer, quelles forces s’exercent sur la pierre ? Quel est son mouvement ? Justifie.",pts=2,sol=r"Le poids et l’action de la glace, qui se compensent. D’après le principe d’inertie, la pierre a un mouvement rectiligne uniforme."),
 dict(q=r"En réalité, la pierre ralentit puis s’arrête. Que peut-on en déduire ?",pts=2,sol=r"Le mouvement n’est pas uniforme : par la contraposée, les forces ne se compensent pas. Il existe une force de frottement, opposée au mouvement."),
 dict(q=r"Sur une chronophotographie ($\Delta t=0{,}5$ s), les écarts successifs sont $0{,}50$ m, $0{,}48$ m, $0{,}46$ m. Calcule les deux premières vitesses et indique le sens de $\Delta\vec v$.",pts=3,sol=r"$v_0=\dfrac{0{,}50}{0{,}5}=1{,}00$ m/s ; $v_1=\dfrac{0{,}48}{0{,}5}=0{,}96$ m/s. La vitesse diminue : $\Delta\vec v$ est opposé au mouvement, comme la force de frottement."),
]),
dict(intro=r"<p>Un parachutiste de masse $80$ kg saute d’un avion ($g=9{,}8$ N/kg). Phase 1 : sa vitesse augmente. Phase 2 : il descend à vitesse constante de $55$ m/s. Phase 3 : parachute ouvert, il descend à vitesse constante de $5$ m/s.</p>",qs=[
 dict(q=r"Pendant la phase 2, que vaut la force exercée par l’air ? Justifie.",pts=2,sol=r"Mouvement rectiligne uniforme : les forces se compensent. $F_{air}=P=80\times9{,}8=784$ N, verticale vers le haut."),
 dict(q=r"Pendant la phase 1, compare la force de l’air et le poids.",pts=2,sol=r"La vitesse augmente : les forces ne se compensent pas, leur somme est vers le bas. Le poids est plus grand que la force de l’air."),
 dict(q=r"Pendant la phase 3, que vaut la force de l’air ?",pts=1.5,sol=r"Encore $784$ N : la vitesse est constante, les forces se compensent (même si la vitesse est plus faible)."),
 dict(q=r"Convertis $55$ m/s en km/h.",pts=1.5,sol=r"$55\times3{,}6=198$ km/h."),
]),
dict(intro=r"<p>Une balle est lancée verticalement vers le haut. On néglige l’action de l’air.</p>",qs=[
 dict(q=r"Quelle(s) force(s) s’exerce(nt) sur la balle après le lancer ? Comment appelle-t-on ce mouvement ?",pts=2,sol=r"Seulement son poids : c’est une chute libre (avec vitesse initiale vers le haut)."),
 dict(q=r"Pendant la montée, comment évolue la vitesse ? Justifie avec $\Delta\vec v$.",pts=2,sol=r"$\Delta\vec v$ a le sens du poids, vers le bas, opposé au mouvement : la vitesse diminue."),
 dict(q=r"Au sommet, la vitesse est nulle. Peut-on dire que les forces se compensent ? Explique.",pts=2,sol=r"Non : le poids s’exerce toujours et rien ne le compense. La balle n’est immobile qu’un instant, puis redescend de plus en plus vite."),
]),
]),
)
