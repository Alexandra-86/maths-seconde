import math
from _pc import svg


def refr(i1, n1, n2, refl=True, lab1="air", lab2="eau", show_i2=True, label=None):
    """Schéma de réfraction (et réflexion) à une interface horizontale."""
    cx, cy, L, r = 180, 150, 125, 38
    a1 = math.radians(i1)
    s2 = n1 * math.sin(a1) / n2
    a2 = math.asin(s2)
    ix, iy = cx - L * math.sin(a1), cy - L * math.cos(a1)
    tx, ty = cx + L * math.sin(a2), cy + L * math.cos(a2)
    rx, ry = cx + L * math.sin(a1), cy - L * math.cos(a1)
    m = ('<defs><marker id="ra{k}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" fill="var(--red)"/></marker></defs>').format(k=i1)
    b = m
    b += f'<rect x="0" y="0" width="360" height="{cy}" fill="var(--card)"/><rect x="0" y="{cy}" width="360" height="{300-cy}" fill="#dbe8f6"/>'
    b += f'<line x1="0" x2="360" y1="{cy}" y2="{cy}" stroke="var(--ink)" stroke-width="2"/>'
    b += f'<line x1="{cx}" x2="{cx}" y1="12" y2="288" stroke="var(--mut)" stroke-width="1.5" stroke-dasharray="6 5"/>'
    b += f'<text x="{cx+6}" y="24" font-size="13" fill="var(--mut)">normale</text>'
    b += f'<text x="10" y="{cy-10}" font-size="15" font-weight="600" fill="var(--ink)">{lab1} (n = {f"{n1:.2f}".replace(".", ",")})</text>'
    b += f'<text x="10" y="{cy+24}" font-size="15" font-weight="600" fill="var(--ink)">{lab2} (n = {f"{n2:.2f}".replace(".", ",")})</text>'
    # rayons : incident (flèche au milieu), réfracté, réfléchi
    mx, my = (ix + cx) / 2, (iy + cy) / 2
    b += f'<line x1="{ix:.1f}" y1="{iy:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="var(--red)" stroke-width="3" marker-end="url(#ra{i1})"/>'
    b += f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{cx}" y2="{cy}" stroke="var(--red)" stroke-width="3"/>'
    tmx, tmy = (cx + tx) / 2, (cy + ty) / 2
    b += f'<line x1="{cx}" y1="{cy}" x2="{tmx:.1f}" y2="{tmy:.1f}" stroke="var(--red)" stroke-width="3" marker-end="url(#ra{i1})"/>'
    b += f'<line x1="{tmx:.1f}" y1="{tmy:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="var(--red)" stroke-width="3"/>'
    if refl:
        b += f'<line x1="{cx}" y1="{cy}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="var(--red)" stroke-width="1.8" stroke-dasharray="7 4" opacity=".8"/>'
    # angles
    p2 = (cx - r * math.sin(a1), cy - r * math.cos(a1))
    b += f'<path d="M{cx},{cy-r} A{r},{r} 0 0 0 {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="var(--blue)" stroke-width="2"/>'
    q = (cx - (r + 16) * math.sin(a1 / 2), cy - (r + 16) * math.cos(a1 / 2) + 5)
    b += f'<text x="{q[0]:.1f}" y="{q[1]:.1f}" text-anchor="middle" font-size="16" font-weight="700" fill="var(--blue)">i<tspan font-size="11" dy="4">1</tspan></text>'
    if show_i2:
        p4 = (cx + r * math.sin(a2), cy + r * math.cos(a2))
        b += f'<path d="M{cx},{cy+r} A{r},{r} 0 0 0 {p4[0]:.1f},{p4[1]:.1f}" fill="none" stroke="var(--teal)" stroke-width="2"/>'
        q = (cx + (r + 16) * math.sin(a2 / 2), cy + (r + 16) * math.cos(a2 / 2) + 5)
        b += f'<text x="{q[0]:.1f}" y="{q[1]:.1f}" text-anchor="middle" font-size="16" font-weight="700" fill="var(--teal)">i<tspan font-size="11" dy="4">2</tspan></text>'
    if refl:
        p5 = (cx + r * math.sin(a1), cy - r * math.cos(a1))
        b += f'<path d="M{cx},{cy-r} A{r},{r} 0 0 1 {p5[0]:.1f},{p5[1]:.1f}" fill="none" stroke="var(--amber)" stroke-width="2"/>'
        q = (cx + (r + 14) * math.sin(a1 / 2), cy - (r + 14) * math.cos(a1 / 2) + 5)
        b += f'<text x="{q[0]:.1f}" y="{q[1]:.1f}" text-anchor="middle" font-size="16" font-weight="700" fill="var(--amber)">r</text>'
    return svg(360, 300, b, label or f"Réfraction de la lumière passant de l’{lab1} à l’{lab2} : le rayon se rapproche de la normale", 380)


REFR = refr(50, 1.00, 1.33)
REFR_EX = refr(40, 1.00, 1.50, refl=False, lab2="verre", show_i2=True, label="Rayon laser passant de l’air au verre")

SPEC_CONT = r"""<div class="spec" data-t="cont"></div>"""
SPEC_FROID = r"""<div class="spec" data-t="cont" data-lo="560" data-alt="spectre continu d’un corps moins chaud : il manque le bleu et le violet"></div>"""
SPEC_H = r"""<div class="spec" data-t="em" data-l="410,434,486,656" data-alt="spectre de raies de l’hydrogène"></div>"""
SPEC_NA = r"""<div class="spec" data-t="em" data-l="589" data-alt="spectre de raies du sodium"></div>"""
SPEC_HG = r"""<div class="spec" data-t="em" data-l="405,436,546,578" data-alt="spectre de raies d’un gaz inconnu"></div>"""
REF_RAIES = r"""<table><tr><th>Élément</th><th>Raies principales (nm)</th></tr><tr><td>hydrogène</td><td>410 ; 434 ; 486 ; 656</td></tr><tr><td>sodium</td><td>589</td></tr><tr><td>mercure</td><td>405 ; 436 ; 546 ; 578</td></tr></table>"""

CH = dict(
id="pclumiere", part="ondes",
title="La lumière : propagation, spectres, réfraction",
sub="Propagation rectiligne · vitesse de la lumière · longueur d’onde et couleur · spectres continus et de raies · réflexion · réfraction · dispersion",
objectifs=[
 "Connaître la propagation rectiligne de la lumière et sa vitesse dans le vide : $c=3{,}00\\times10^8$ m/s.",
 "Relier la couleur d’une radiation à sa longueur d’onde dans le vide ; connaître le domaine visible (400 – 800 nm).",
 "Distinguer spectre continu d’origine thermique et spectre de raies ; identifier un élément par ses raies.",
 "Utiliser les lois de Snell-Descartes de la réflexion et de la réfraction : $n_1\\sin i_1=n_2\\sin i_2$.",
 "Expliquer la dispersion de la lumière blanche par un prisme.",
],
fiche=r"""
<h3>1. Propagation de la lumière</h3>
<p>Dans un milieu <b>transparent et homogène</b>, la lumière se propage en <b>ligne droite</b>. On la représente par un <b>rayon lumineux</b> (une droite fléchée). Contrairement au son, elle se propage aussi dans le <b>vide</b>.</p>
<div class="box def"><b>Vitesse de la lumière</b>Dans le vide (et pratiquement dans l’air) : $$c=3{,}00\times10^8\ \text{m/s}$$ soit 300 000 km par seconde. La lumière du Soleil met environ 8 min 20 s pour nous parvenir.</div>

<h3>2. Lumière blanche et lumières colorées</h3>
<p>Un prisme décompose la lumière blanche : elle est un mélange de toutes les couleurs. On obtient un <b>spectre continu</b>.</p>
""" + SPEC_CONT + r"""
<div class="box def"><b>Radiation monochromatique</b>Une lumière d’une seule couleur (laser) est <b>monochromatique</b>. Elle est caractérisée par sa <b>longueur d’onde dans le vide</b> $\lambda$, en nanomètres (1 nm $=10^{-9}$ m).</div>
<div class="box retenir"><b>Domaine visible</b>De <b>400 nm</b> (violet) à <b>800 nm</b> (rouge) : violet ≈ 400–450, bleu ≈ 450–500, vert ≈ 500–570, jaune ≈ 570–590, orange ≈ 590–620, rouge ≈ 620–800. En dessous de 400 nm : <b>ultraviolets</b> (UV). Au-dessus de 800 nm : <b>infrarouges</b> (IR).</div>

<h3>3. Spectres d’émission</h3>
<p><b>Spectre continu d’origine thermique</b> : un corps chaud (filament, Soleil, braise) émet un spectre continu. Plus il est chaud, plus son spectre s’étend vers le <b>bleu et le violet</b>.</p>
<p>Corps moins chaud :</p>""" + SPEC_FROID + r"""
<p><b>Spectre de raies</b> : un gaz à basse pression excité (lampe à vapeur, néon) émet seulement certaines radiations : des raies colorées sur fond noir. Chaque élément chimique a ses raies : c’est sa <b>signature</b>.</p>
<p>Hydrogène :</p>""" + SPEC_H + r"""
<p>Sodium (lampadaires orangés) :</p>""" + SPEC_NA + r"""

<h3>4. Réflexion et réfraction</h3>
<p>Quand la lumière arrive sur la surface de séparation de deux milieux, une partie est <b>réfléchie</b> et une partie est <b>réfractée</b> (elle change de direction en traversant). Les angles se mesurent par rapport à la <b>normale</b> (perpendiculaire à la surface).</p>
""" + REFR + r"""
<div class="box prop"><b>Lois de Snell-Descartes</b>
<ul><li>Les rayons incident, réfléchi et réfracté sont dans un même plan avec la normale.</li>
<li><b>Réflexion</b> : $r=i_1$.</li>
<li><b>Réfraction</b> : $n_1\times\sin i_1=n_2\times\sin i_2$.</li></ul></div>
<div class="box def"><b>Indice de réfraction</b>$n=\dfrac{c}{v}$ où $v$ est la vitesse de la lumière dans le milieu ; $n\geqslant1$, sans unité. Air : $1{,}00$ ; eau : $1{,}33$ ; verre : environ $1{,}50$.</div>
<p>En passant dans un milieu plus réfringent ($n_2>n_1$), le rayon se <b>rapproche de la normale</b> ($i_2<i_1$).</p>

<h3>5. Dispersion par un prisme</h3>
<p>L’indice d’un milieu dépend légèrement de la longueur d’onde : le violet est plus dévié que le rouge. Chaque couleur ressort dans une direction différente : la lumière blanche est <b>dispersée</b>. C’est aussi l’origine de l’arc-en-ciel (gouttes d’eau).</p>
""",
pieges=[
 r"Les angles se mesurent par rapport à la <b>normale</b>, pas par rapport à la surface.",
 r"Calculatrice en mode <b>degrés</b> ! Pour trouver $i_2$ : $\sin i_2=\dfrac{n_1\sin i_1}{n_2}$ puis touche $\sin^{-1}$ (ou arcsin).",
 r"Spectre continu = corps chaud (solide, liquide, gaz dense) ; spectre de raies = gaz à basse pression.",
 r"1 nm $=10^{-9}$ m : 600 nm $=6{,}00\times10^{-7}$ m.",
],
methodes=[
dict(t="Calculer un angle de réfraction", html=r"""
<div class="box ex"><b>Exemple</b>Un rayon passe de l’air ($n_1=1{,}00$) à l’eau ($n_2=1{,}33$) avec $i_1=45°$.
$\sin i_2=\dfrac{1{,}00\times\sin45°}{1{,}33}\approx0{,}532$, donc $i_2\approx32{,}1°$. Le rayon se rapproche de la normale.</div>
"""),
dict(t="Déterminer un indice de réfraction", html=r"""
<div class="step"><span>1</span><div>Mesure $i_1$ et $i_2$ (par rapport à la normale).</div></div>
<div class="step"><span>2</span><div>$n_2=\dfrac{n_1\sin i_1}{\sin i_2}$. Exemple : $i_1=40°$, $i_2=25{,}4°$ : $n_2=\dfrac{\sin40°}{\sin25{,}4°}\approx1{,}50$.</div></div>
<div class="step"><span>3</span><div>Avec plusieurs mesures, trace $\sin i_1$ en fonction de $\sin i_2$ : on obtient une droite passant par l’origine de coefficient directeur $\dfrac{n_2}{n_1}$.</div></div>
""" + REFR_EX),
dict(t="Identifier un élément avec son spectre", html=r"""
<p>On compare les longueurs d’onde des raies avec celles d’un tableau de référence : toutes les raies doivent correspondre.</p>
""" + REF_RAIES),
],
exos=[
dict(lvl=1,type="qcm",q=r"La vitesse de la lumière dans le vide vaut :",opts=[r"$3{,}00\times10^8$ m/s",r"$340$ m/s",r"$3{,}00\times10^5$ m/s",r"$1\,500$ m/s"],a=0,sol=r"$c=3{,}00\times10^8$ m/s (soit $3{,}00\times10^5$ km/s)."),
dict(lvl=1,type="qcm",q=r"Une radiation de longueur d’onde $470$ nm est de couleur :",opts=["bleue","rouge","verte","invisible (infrarouge)"],a=0,sol=r"$450$–$500$ nm : bleu."),
dict(lvl=1,type="vf",q=r"La lumière blanche est une lumière monochromatique.",a=False,sol=r"Faux : elle est polychromatique (un mélange de toutes les couleurs)."),
dict(lvl=1,type="qcm",q=r"D’après la loi de la réflexion :",opts=["l’angle de réflexion est égal à l’angle d’incidence","l’angle de réflexion est le double de l’angle d’incidence","le rayon réfléchi est confondu avec la normale"],a=0,sol=r"$r=i_1$, angles mesurés par rapport à la normale."),
dict(lvl=1,type="qcm",q=r"Une radiation de longueur d’onde $1\,000$ nm :",opts=["n’est pas visible : c’est un infrarouge","est rouge","est violette","est un ultraviolet"],a=0,sol=r"Au-delà de 800 nm : infrarouge."),
dict(lvl=2,type="num",q=r"Le Soleil est à $1{,}50\times10^{11}$ m de la Terre. Combien de secondes met sa lumière pour nous parvenir ?",a=500,unit="s",sol=r"$\Delta t=\dfrac{d}{c}=\dfrac{1{,}50\times10^{11}}{3{,}00\times10^8}=500$ s, soit 8 min 20 s."),
dict(lvl=2,type="qcm",q=r"Voici le spectre d’un gaz inconnu. De quel élément s’agit-il ?"+SPEC_HG+REF_RAIES,opts=["mercure","hydrogène","sodium"],a=0,sol=r"Raies à 405, 436, 546 et 578 nm : ce sont celles du mercure."),
dict(lvl=2,type="qcm",q=r"Quand on chauffe de plus en plus un filament, son spectre :",opts=["s’enrichit en bleu et violet","s’enrichit en rouge seulement","devient un spectre de raies","ne change pas"],a=0,sol=r"Plus un corps est chaud, plus son spectre continu s’étend vers les courtes longueurs d’onde (bleu, violet)."),
dict(lvl=2,type="num",q=r"Un rayon passe de l’air ($n=1{,}00$) dans l’eau ($n=1{,}33$) avec un angle d’incidence de $45°$. Calcule l’angle de réfraction (en degrés).",a=32.1,tol=0.3,unit="°",sol=r"$\sin i_2=\dfrac{\sin45°}{1{,}33}\approx0{,}532$ ; $i_2\approx32{,}1°$."),
dict(lvl=2,type="qcm",q=r"En passant de l’air dans l’eau, un rayon lumineux oblique :",opts=["se rapproche de la normale","s’écarte de la normale","n’est pas dévié","est entièrement réfléchi"],a=0,sol=r"$n_{eau}>n_{air}$ donc $i_2<i_1$ : il se rapproche de la normale."),
dict(lvl=3,type="num",q=r"Un laser passe de l’air dans un bloc de verre : $i_1=40°$ et on mesure $i_2=25{,}4°$. Calcule l’indice du verre.",a=1.50,tol=0.01,sol=r"$n=\dfrac{\sin40°}{\sin25{,}4°}\approx\dfrac{0{,}643}{0{,}429}\approx1{,}50$."),
dict(lvl=3,type="qcm",q=r"Pourquoi un prisme décompose-t-il la lumière blanche ?",opts=["l’indice du verre dépend de la longueur d’onde","le verre colore la lumière","le prisme réfléchit chaque couleur","la lumière ralentit pareillement pour toutes les couleurs"],a=0,sol=r"Chaque radiation a un indice un peu différent, donc un angle de réfraction différent : les couleurs se séparent (dispersion)."),
dict(lvl=3,type="open",q=r"Bételgeuse paraît rouge-orangé, Rigel paraît bleutée. Laquelle de ces étoiles a la surface la plus chaude ? Justifie.",sol=r"Rigel : plus un corps est chaud, plus son spectre continu s’étend vers le bleu et le violet. Une étoile bleutée est donc plus chaude qu’une étoile rouge-orangé."),
],
bilan=dict(titre="Devoir bilan — La lumière",duree=55,calc=True,exos=[
dict(intro=r"<p>On observe avec un spectroscope la lumière d’une lampe à vapeur.</p>"+SPEC_H+REF_RAIES,qs=[
 dict(q=r"Ce spectre est-il continu ou de raies ? Quel type de source le produit ?",pts=2,sol=r"Spectre de raies d’émission, produit par un gaz à basse pression excité."),
 dict(q=r"Identifie le gaz contenu dans la lampe.",pts=1.5,sol=r"Raies à 410, 434, 486 et 656 nm : hydrogène."),
 dict(q=r"Quelle est la couleur de la raie à $656$ nm ? Convertis cette longueur d’onde en mètres.",pts=2,sol=r"Rouge. $656$ nm $=6{,}56\times10^{-7}$ m."),
 dict(q=r"On remplace la lampe par une ampoule à filament. Décris le spectre obtenu.",pts=1.5,sol=r"Un spectre continu (toutes les couleurs, du violet au rouge), d’origine thermique."),
]),
dict(intro=r"<p>Un faisceau laser passe de l’air ($n_1=1{,}00$) dans un demi-cylindre de plexiglas. Pour $i_1=50°$, on mesure $i_2=30{,}7°$. Une partie de la lumière est aussi réfléchie.</p>",qs=[
 dict(q=r"Fais un schéma : surface, normale, rayons incident, réfléchi et réfracté, angles $i_1$, $r$ et $i_2$.",pts=2,sol=r"Voir le schéma : angles mesurés à partir de la normale ; le rayon réfracté se rapproche de la normale."+refr(50, 1.00, 1.50, lab2="plexiglas", label="Schéma de la réfraction air-plexiglas")),
 dict(q=r"Que vaut l’angle de réflexion ? Énonce la loi utilisée.",pts=1.5,sol=r"$r=i_1=50°$ (loi de la réflexion)."),
 dict(q=r"Écris la loi de Snell-Descartes pour la réfraction et calcule l’indice $n_2$ du plexiglas.",pts=2.5,sol=r"$n_1\sin i_1=n_2\sin i_2$ donc $n_2=\dfrac{1{,}00\times\sin50°}{\sin30{,}7°}\approx\dfrac{0{,}766}{0{,}511}\approx1{,}50$."),
 dict(q=r"Calcule l’angle de réfraction pour $i_1=30°$.",pts=2,sol=r"$\sin i_2=\dfrac{\sin30°}{1{,}50}=\dfrac{0{,}5}{1{,}5}\approx0{,}333$ ; $i_2\approx19{,}5°$."),
]),
dict(intro=r"<p>Des astronomes envoient une impulsion laser vers un réflecteur posé sur la Lune. L’impulsion revient sur Terre $2{,}56$ s après son émission. $c=3{,}00\times10^8$ m/s.</p>",qs=[
 dict(q=r"Pourquoi la distance Terre-Lune ne vaut-elle pas $c\times2{,}56$ ?",pts=1,sol=r"La lumière fait l’aller-retour : $c\times2{,}56$ est le double de la distance."),
 dict(q=r"Calcule la distance Terre-Lune.",pts=2,sol=r"$d=\dfrac{3{,}00\times10^8\times2{,}56}{2}=3{,}84\times10^8$ m."),
 dict(q=r"Pourrait-on faire la même mesure avec un son ? Justifie.",pts=2,sol=r"Non : entre la Terre et la Lune, c’est le vide, où le son ne se propage pas."),
]),
]),
)
