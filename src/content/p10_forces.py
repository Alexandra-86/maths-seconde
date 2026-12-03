from _pc import svg, vec

_M = ('<defs><marker id="{id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
      '<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker></defs>')
TABLE = svg(420, 250, _M.format(id="fr", c="var(--red)") + _M.format(id="fb", c="var(--blue)").replace("<defs>", "").replace("</defs>", "") + r"""
<rect x="40" y="150" width="340" height="16" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/>
<rect x="160" y="90" width="100" height="60" rx="4" fill="#d9c7a8" stroke="var(--ink)" stroke-width="2"/>
<circle cx="210" cy="120" r="4" fill="var(--ink)"/>
<line x1="210" y1="120" x2="210" y2="215" stroke="var(--red)" stroke-width="3.5" marker-end="url(#fr)"/>
<line x1="210" y1="150" x2="210" y2="52" stroke="var(--blue)" stroke-width="3.5" marker-end="url(#fb)"/>
<text x="198" y="128" text-anchor="end" fill="var(--ink)" font-size="14" font-weight="700">G</text>
""" + vec(222, 210, "P", "var(--red)", rest=" (poids)") + vec(222, 64, "R", "var(--blue)", rest=" (action de la table)"), "Un livre posé sur une table : son poids P vertical vers le bas appliqué au centre G, et l’action R de la table, verticale vers le haut", 420)
FIL = svg(300, 270, _M.format(id="fr2", c="var(--red)") + _M.format(id="fb2", c="var(--blue)").replace("<defs>", "").replace("</defs>", "") + r"""
<rect x="70" y="14" width="160" height="12" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/>
<line x1="150" y1="26" x2="150" y2="120" stroke="var(--ink)" stroke-width="2"/>
<circle cx="150" cy="145" r="25" fill="#c9d6ea" stroke="var(--ink)" stroke-width="2"/><circle cx="150" cy="145" r="3.5" fill="var(--ink)"/>
<line x1="150" y1="145" x2="150" y2="240" stroke="var(--red)" stroke-width="3.5" marker-end="url(#fr2)"/>
<line x1="150" y1="120" x2="150" y2="50" stroke="var(--blue)" stroke-width="3.5" marker-end="url(#fb2)"/>
""" + vec(162, 236, "P", "var(--red)") + vec(162, 70, "T", "var(--blue)", rest=" (tension)"), "Une boule suspendue à un fil : poids vertical vers le bas, tension du fil verticale vers le haut le long du fil", 300)

CH = dict(
id="pcforces", part="mouvement",
title="Modéliser une action : les forces",
sub="Actions de contact et à distance · force (vecteur) · actions réciproques · gravitation · poids · support et fil",
objectifs=[
 "Modéliser une action mécanique par une force : point d’application, direction, sens, valeur en newtons (N).",
 "Distinguer actions de contact et actions à distance ; établir un diagramme objet-interactions.",
 "Utiliser le principe des actions réciproques (troisième loi de Newton).",
 "Calculer la force d’attraction gravitationnelle $F=G\\frac{m_A m_B}{d^2}$.",
 "Calculer un poids $P=m\\times g$ et relier le poids à la force gravitationnelle exercée par une planète.",
 "Représenter le poids, l’action d’un support et celle d’un fil, avec une échelle.",
],
fiche=r"""
<h3>1. Actions mécaniques et forces</h3>
<p>Une <b>action mécanique</b> peut mettre en mouvement, modifier un mouvement ou déformer un objet. Elle peut être <b>de contact</b> (la main qui pousse, le sol, un fil, l’air) ou <b>à distance</b> (attraction gravitationnelle, action d’un aimant).</p>
<div class="box def"><b>Force</b>On modélise une action mécanique par une <b>force</b>, représentée par un <b>vecteur</b> $\vec F$ :
<ul><li>un <b>point d’application</b> (le centre de l’objet pour une action à distance, le point de contact sinon) ;</li><li>une <b>direction</b> et un <b>sens</b> ;</li><li>une <b>valeur</b> (norme) en <b>newtons</b> (N), représentée par la longueur de la flèche selon une échelle.</li></ul></div>
<p>Le <b>diagramme objet-interactions</b> (DOI) recense les objets qui agissent sur le système, en distinguant contact (trait plein) et distance (pointillés).</p>

<h3>2. Le principe des actions réciproques</h3>
<div class="box prop"><b>Troisième loi de Newton</b>Si un objet A exerce une force sur un objet B, alors B exerce sur A une force de même direction, de même valeur et de sens opposé :
$$\vec F_{A/B}=-\vec F_{B/A}$$ La Terre attire une pomme, et la pomme attire la Terre avec une force de même valeur !</div>

<h3>3. L’interaction gravitationnelle</h3>
<div class="box def"><b>Loi de la gravitation universelle</b>Deux corps de masses $m_A$ et $m_B$, dont les centres sont distants de $d$, s’attirent avec des forces de valeur
$$F=G\times\frac{m_A\times m_B}{d^2}$$ $G=6{,}67\times10^{-11}$ N·m²·kg$^{-2}$, masses en kg, $d$ en m. Les forces sont dirigées selon la droite qui joint les centres, et attractives.</div>
<p>Si la distance double, la force est divisée par $2^2=4$.</p>

<h3>4. Le poids</h3>
<div class="box def"><b>Poids</b>Le poids d’un objet de masse $m$ est l’attraction exercée par la planète sur laquelle il se trouve :
$$P=m\times g$$ $P$ en N, $m$ en kg, $g$ en N/kg (intensité de la pesanteur). Sur Terre $g\approx9{,}8$ N/kg ; sur la Lune $g\approx1{,}6$ N/kg. Direction verticale, vers le bas (vers le centre de la planète), appliqué au centre de gravité.</div>
<div class="box retenir"><b>Poids et gravitation</b>À la surface d’une planète de masse $M$ et de rayon $R$, le poids est la force gravitationnelle : $m\,g=G\dfrac{M\,m}{R^2}$, donc $g=G\dfrac{M}{R^2}$. Pour la Terre : $g=6{,}67\times10^{-11}\times\dfrac{5{,}97\times10^{24}}{(6{,}37\times10^6)^2}\approx9{,}8$ N/kg.</div>
<div class="box piege"><b>Masse ≠ poids</b>La masse (en kg) est la même partout ; le poids (en N) dépend de la planète.</div>

<h3>5. Actions d’un support et d’un fil</h3>
""" + TABLE + r"""
<p>Un <b>support</b> exerce une action perpendiculaire à sa surface s’il n’y a pas de frottement (ici verticale vers le haut). Un <b>fil</b> tendu exerce une action dirigée le long du fil, vers le point d’attache (la tension).</p>
""" + FIL,
pieges=[
 r"La masse s’exprime en kg et le poids en N : on ne dit pas « je pèse 50 kilos » en physique, mais « ma masse est de 50 kg ».",
 r"Dans $F=G\frac{m_Am_B}{d^2}$, $d$ est la distance entre les <b>centres</b>, en mètres : pour un satellite, $d=R_{\text{Terre}}+h$.",
 r"Les deux forces des actions réciproques s’exercent sur deux objets <b>différents</b> : elles ne se compensent pas entre elles.",
 r"Sur la calculatrice, mets le dénominateur entre parenthèses : $(6{,}97\times10^6)^2$.",
],
methodes=[
dict(t="Calculer un poids", html=r"""
<div class="box ex"><b>Exemple</b>Un astronaute de masse $80$ kg avec son équipement. Sur Terre : $P=80\times9{,}8=784$ N. Sur la Lune : $P=80\times1{,}6=128$ N. Sa masse reste $80$ kg.</div>
"""),
dict(t="Calculer une force gravitationnelle", html=r"""
<div class="step"><span>1</span><div>Écris la formule et convertis : masses en kg, distance en m (entre les centres).</div></div>
<div class="step"><span>2</span><div>Calcule avec des parenthèses autour de $d^2$.</div></div>
<div class="step"><span>3</span><div>Donne le résultat en N, en écriture scientifique avec 2 ou 3 chiffres significatifs.</div></div>
<div class="box ex"><b>Exemple : Terre et Lune</b>$F=6{,}67\times10^{-11}\times\dfrac{5{,}97\times10^{24}\times7{,}35\times10^{22}}{(3{,}84\times10^{8})^2}\approx1{,}98\times10^{20}$ N.</div>
"""),
dict(t="Représenter une force", html=r"""
<div class="step"><span>1</span><div>Choisis le point d’application (centre ou point de contact).</div></div>
<div class="step"><span>2</span><div>Trace la direction et le sens.</div></div>
<div class="step"><span>3</span><div>Calcule la longueur avec l’échelle : $F=20$ N avec 1 cm pour 5 N donne 4 cm.</div></div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"L’unité de force est :",opts=["le newton (N)","le kilogramme (kg)","le joule (J)","le N/kg"],a=0,sol=r"Les forces s’expriment en newtons."),
dict(lvl=1,type="num",q=r"Calcule le poids sur Terre d’un objet de masse $2{,}5$ kg ($g=9{,}8$ N/kg).",a=24.5,unit="N",sol=r"$P=m\times g=2{,}5\times9{,}8=24{,}5$ N."),
dict(lvl=1,type="qcm",q=r"Sur la Lune, la masse d’un astronaute :",opts=["est la même que sur Terre","est 6 fois plus petite","est nulle","est 6 fois plus grande"],a=0,sol=r"La masse (quantité de matière) ne change pas. C’est son poids qui est environ 6 fois plus petit."),
dict(lvl=1,type="qcm",q=r"Laquelle de ces actions est une action à distance ?",opts=["l’attraction de la Terre sur une pomme","l’action du sol sur un pied","la tension d’un fil","le frottement de l’air"],a=0,sol=r"L’attraction gravitationnelle agit sans contact."),
dict(lvl=2,type="num",q=r"Calcule le poids sur la Lune d’un astronaute de masse $70$ kg ($g_{Lune}=1{,}6$ N/kg).",a=112,unit="N",sol=r"$P=70\times1{,}6=112$ N."),
dict(lvl=2,type="qcm",q=r"La Terre attire une pomme avec une force de $1$ N. La pomme attire la Terre avec une force :",opts=["de 1 N, de sens opposé","nulle, car la pomme est trop petite","beaucoup plus petite que 1 N","de 1 N, dans le même sens"],a=0,sol=r"Principe des actions réciproques : même valeur, même direction, sens opposé. (La Terre ne bouge presque pas car sa masse est énorme.)"),
dict(lvl=2,type="qcm",q=r"Si la distance entre deux corps double, la force gravitationnelle entre eux est :",opts=["divisée par 4","divisée par 2","multipliée par 2","inchangée"],a=0,sol=r"$F$ est proportionnelle à $\frac{1}{d^2}$ : $(2d)^2=4d^2$."),
dict(lvl=2,type="qcm",q=r"Une boule est suspendue à un fil. La force exercée par le fil sur la boule est :",opts=["verticale, vers le haut, le long du fil","verticale, vers le bas","horizontale","nulle"],a=0,sol=r"Un fil tire l’objet vers son point d’attache, le long du fil."+FIL),
dict(lvl=2,type="num",q=r"Avec l’échelle 1 cm pour 5 N, quelle longueur pour représenter une force de $20$ N ?",a=4,unit="cm",sol=r"$\dfrac{20}{5}=4$ cm."),
dict(lvl=3,type="qcm",q=r"Valeur de la force d’attraction entre la Terre ($5{,}97\times10^{24}$ kg) et la Lune ($7{,}35\times10^{22}$ kg), distantes de $3{,}84\times10^8$ m ? ($G=6{,}67\times10^{-11}$ SI)",opts=[r"$1{,}98\times10^{20}$ N",r"$7{,}6\times10^{28}$ N",r"$5{,}1\times10^{11}$ N",r"$1{,}98\times10^{12}$ N"],a=0,sol=r"$F=6{,}67\times10^{-11}\times\dfrac{5{,}97\times10^{24}\times7{,}35\times10^{22}}{(3{,}84\times10^8)^2}\approx1{,}98\times10^{20}$ N."),
dict(lvl=3,type="num",q=r"Calcule l’intensité de la pesanteur à la surface de Mars : $M=6{,}42\times10^{23}$ kg, $R=3{,}39\times10^6$ m, $G=6{,}67\times10^{-11}$ SI.",a=3.73,tol=0.05,unit="N/kg",sol=r"$g=G\dfrac{M}{R^2}=6{,}67\times10^{-11}\times\dfrac{6{,}42\times10^{23}}{(3{,}39\times10^6)^2}\approx3{,}7$ N/kg."),
dict(lvl=3,type="open",q=r"Un livre est posé sur une table. Établis le diagramme objet-interactions du livre et représente les forces qui s’exercent sur lui.",sol=r"Le livre interagit avec la Terre (action à distance : le poids $\vec P$, vertical vers le bas, appliqué en G) et avec la table (action de contact : $\vec R$, verticale vers le haut, à la surface de contact). Comme le livre est immobile, les deux flèches ont la même longueur."+TABLE),
],
bilan=dict(titre="Devoir bilan — Les forces",duree=55,calc=True,exos=[
dict(intro=r"<p>Un astronaute a une masse de $80$ kg avec son équipement. $g_{Terre}=9{,}8$ N/kg ; $g_{Lune}=1{,}6$ N/kg.</p>",qs=[
 dict(q=r"Calcule son poids sur Terre.",pts=2,sol=r"$P=80\times9{,}8=784$ N."),
 dict(q=r"Calcule son poids et sa masse sur la Lune.",pts=2,sol=r"$P=80\times1{,}6=128$ N ; sa masse reste $80$ kg."),
 dict(q=r"Décris la représentation de son poids sur Terre avec l’échelle 1 cm pour 200 N.",pts=2,sol=r"Flèche appliquée au centre de gravité, verticale, vers le bas, de longueur $\dfrac{784}{200}\approx3{,}9$ cm."),
]),
dict(intro=r"<p>Un satellite de $1\,000$ kg tourne à l’altitude $h=600$ km. $R_T=6\,370$ km ; $M_T=5{,}97\times10^{24}$ kg ; $G=6{,}67\times10^{-11}$ N·m²·kg$^{-2}$.</p>",qs=[
 dict(q=r"Écris l’expression de la force exercée par la Terre sur le satellite.",pts=2,sol=r"$F=G\dfrac{M_T\times m}{(R_T+h)^2}$."),
 dict(q=r"Calcule sa valeur.",pts=2,sol=r"$d=6\,970$ km $=6{,}97\times10^6$ m. $F=6{,}67\times10^{-11}\times\dfrac{5{,}97\times10^{24}\times1\,000}{(6{,}97\times10^6)^2}\approx8{,}2\times10^3$ N."),
 dict(q=r"Que vaut la force exercée par le satellite sur la Terre ? Quelle loi utilises-tu ?",pts=2,sol=r"Même valeur ($8{,}2\times10^3$ N), même direction, sens opposé : principe des actions réciproques."),
 dict(q=r"Compare à son poids s’il était posé au sol ($g=9{,}8$ N/kg). Commente.",pts=2,sol=r"Au sol : $P=9\,800$ N. En altitude, l’attraction est plus faible car la distance au centre de la Terre est plus grande."),
]),
dict(intro=r"<p>Une boule de masse $0{,}50$ kg est suspendue, immobile, à un fil attaché au plafond.</p>",qs=[
 dict(q=r"Établis le diagramme objet-interactions de la boule.",pts=2,sol=r"La boule interagit avec la Terre (à distance) et avec le fil (contact)."),
 dict(q=r"Calcule le poids de la boule et décris les deux forces qui s’exercent sur elle.",pts=2,sol=r"$P=0{,}50\times9{,}8=4{,}9$ N, vertical vers le bas, appliqué au centre. Tension $\vec T$ du fil, verticale vers le haut, le long du fil."),
 dict(q=r"La boule étant immobile, on admet que les deux forces se compensent. Que vaut $T$ ?",pts=2,sol=r"$T=P=4{,}9$ N (même direction, sens opposés, même valeur)."),
]),
]),
)
