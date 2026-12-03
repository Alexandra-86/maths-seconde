from _pc import svg

L1 = r"""<div class="lens" data-f="2" data-oa="-6" data-ab="2" data-x="-8,7" data-y="-3,3"></div>"""
L1_SANS = r"""<div class="lens" data-f="2" data-oa="-6" data-ab="2" data-x="-8,7" data-y="-3,3" data-img="0" data-rays="0"></div>"""
L2 = r"""<div class="lens" data-f="2" data-oa="-3" data-ab="1" data-x="-5,8" data-y="-3,2"></div>"""

_M = ('<defs><marker id="fo" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
      '<path d="M0,0 L10,5 L0,10 z" fill="var(--amber)"/></marker></defs>')


def _foyer():
    b = _M
    b += '<line x1="10" x2="410" y1="110" y2="110" stroke="var(--ink)" stroke-width="1.4" stroke-dasharray="8 4"/>'
    b += '<line x1="200" x2="200" y1="20" y2="200" stroke="var(--ink)" stroke-width="2.4"/>'
    b += '<path d="M191,31 L200,20 L209,31 M191,189 L200,200 L209,189" fill="none" stroke="var(--ink)" stroke-width="2.4"/>'
    for y in (50, 80, 140, 170):
        b += f'<line x1="20" y1="{y}" x2="110" y2="{y}" stroke="var(--amber)" stroke-width="2" marker-end="url(#fo)"/>'
        b += f'<line x1="110" y1="{y}" x2="200" y2="{y}" stroke="var(--amber)" stroke-width="2"/>'
        # passe par F' (320,110) puis continue
        x2 = 400
        y2 = y + (110 - y) * (x2 - 200) / 120
        b += f'<line x1="200" y1="{y}" x2="{x2}" y2="{y2:.1f}" stroke="var(--amber)" stroke-width="2"/>'
    for x, t in ((80, "F"), (320, "F′"), (200, "O")):
        b += f'<line x1="{x}" x2="{x}" y1="104" y2="116" stroke="var(--ink)" stroke-width="2"/>'
        b += f'<text x="{x - (12 if t == "O" else 0)}" y="134" text-anchor="middle" font-size="17" font-weight="600" fill="var(--ink)" paint-order="stroke" stroke="var(--card)" stroke-width="4">{t}</text>'
    b += '<text x="260" y="228" text-anchor="middle" font-size="14" fill="var(--blue)" font-weight="600">f′ = OF′</text>'
    b += '<path d="M200,214 H320" stroke="var(--blue)" stroke-width="1.6"/><path d="M200,209v10M320,209v10" stroke="var(--blue)" stroke-width="1.6"/>'
    return svg(420, 236, b, "Des rayons parallèles à l’axe optique convergent au foyer image F′ après la lentille", 420)


FOYER = _foyer()


def _oeil():
    b = ('<ellipse cx="190" cy="120" rx="150" ry="95" fill="#f4f7fb" stroke="var(--ink)" stroke-width="2"/>'
         '<path d="M60,58 Q4,120 60,182" fill="#eef3fa" stroke="var(--mut)" stroke-width="2.5"/>'
         '<ellipse cx="95" cy="120" rx="14" ry="42" fill="#cfe0f5" stroke="var(--blue)" stroke-width="2"/>'
         '<line x1="80" x2="80" y1="60" y2="96" stroke="var(--ink)" stroke-width="5"/><line x1="80" x2="80" y1="144" y2="180" stroke="var(--ink)" stroke-width="5"/>'
         '<path d="M330,70 Q350,120 330,170" fill="none" stroke="var(--red)" stroke-width="5"/>')
    lab = [(40, 40, "cornée", "var(--mut)"), (64, 222, "iris (pupille)", "var(--ink)"), (130, 40, "cristallin", "var(--blue)"), (300, 40, "rétine", "var(--red)")]
    for x, y, t, c in lab:
        b += f'<text x="{x}" y="{y}" font-size="15" font-weight="600" fill="{c}">{t}</text>'
    b += '<path d="M150,46 L104,86 M318,46 L336,80 M72,48 L52,80 M90,208 L80,182" stroke="var(--mut)" stroke-width="1.2"/>'
    eye = svg(400, 240, b, "Schéma simplifié de l’œil : cornée, iris, cristallin, rétine", 400)
    m = ('<rect x="10" y="20" width="380" height="120" rx="8" fill="#f4f7fb" stroke="var(--mut)"/>'
         '<line x1="20" x2="380" y1="80" y2="80" stroke="var(--ink)" stroke-dasharray="7 4"/>'
         '<rect x="76" y="34" width="8" height="30" fill="var(--ink)"/><rect x="76" y="96" width="8" height="30" fill="var(--ink)"/>'
         '<line x1="120" x2="120" y1="36" y2="124" stroke="var(--blue)" stroke-width="2.4"/><path d="M112,46 L120,36 L128,46 M112,114 L120,124 L128,114" fill="none" stroke="var(--blue)" stroke-width="2.4"/>'
         '<line x1="330" x2="330" y1="30" y2="130" stroke="var(--red)" stroke-width="5"/>'
         '<text x="80" y="158" text-anchor="middle" font-size="14" font-weight="600" fill="var(--ink)">diaphragme</text>'
         '<text x="120" y="176" text-anchor="middle" font-size="14" font-weight="600" fill="var(--blue)">lentille</text>'
         '<text x="330" y="158" text-anchor="middle" font-size="14" font-weight="600" fill="var(--red)">écran</text>')
    mod = svg(400, 184, m, "Modèle de l’œil réduit : diaphragme, lentille convergente, écran", 400)
    return eye, mod


OEIL, MODELE = _oeil()

CH = dict(
id="pclentilles", part="ondes",
title="Lentilles convergentes et vision",
sub="Foyers et distance focale · construction de l’image · grandissement · modèle de l’œil · accommodation",
objectifs=[
 "Caractériser les foyers F et F′ et la distance focale $f'$ d’une lentille mince convergente.",
 "Construire graphiquement l’image réelle d’un objet réel avec les rayons particuliers.",
 "Déterminer la position, la taille et le sens d’une image.",
 "Définir et calculer un grandissement : $\\gamma=\\dfrac{\\overline{A'B'}}{\\overline{AB}}=\\dfrac{\\overline{OA'}}{\\overline{OA}}$.",
 "Modéliser l’œil (diaphragme, lentille, écran) et expliquer l’accommodation.",
],
fiche=r"""
<h3>1. La lentille mince convergente</h3>
<p>Une lentille convergente est plus épaisse au centre qu’au bord. On la représente par un trait vertical terminé par deux flèches. Son centre est le <b>centre optique</b> O ; la droite perpendiculaire passant par O est l’<b>axe optique</b>.</p>
""" + FOYER + r"""
<div class="box def"><b>Foyers et distance focale</b>Les rayons parallèles à l’axe optique convergent en un point de l’axe : le <b>foyer image</b> F′. Le <b>foyer objet</b> F est symétrique de F′ par rapport à O. La <b>distance focale</b> est $f'=OF'$ (en m). Plus $f'$ est petite, plus la lentille est convergente.</div>

<h3>2. Les trois rayons particuliers</h3>
<div class="box prop"><b>À connaître par cœur</b>
<ul><li>Un rayon passant par le centre optique O <b>n’est pas dévié</b>.</li>
<li>Un rayon arrivant <b>parallèle à l’axe</b> ressort en passant par le foyer image <b>F′</b>.</li>
<li>Un rayon passant par le foyer objet <b>F</b> ressort <b>parallèle à l’axe</b>.</li></ul></div>

<h3>3. Construire l’image d’un objet</h3>
<p>Un objet AB (A sur l’axe) placé avant F donne une <b>image réelle</b> A′B′, renversée, que l’on peut observer sur un écran. On trace deux des trois rayons issus de B : ils se coupent en B′, et A′ est sur l’axe, à la verticale de B′.</p>
""" + L1 + r"""
<p>Ici (1 carreau = 1 cm) : $f'=2$ cm, $\overline{OA}=-6$ cm, $AB=2$ cm. On lit $\overline{OA'}=3$ cm et $\overline{A'B'}=-1$ cm : l’image est réelle, renversée et deux fois plus petite.</p>
<div class="box def"><b>Grandissement</b>$$\gamma=\frac{\overline{A'B'}}{\overline{AB}}=\frac{\overline{OA'}}{\overline{OA}}$$ Les distances sont <b>algébriques</b> : comptées positivement dans le sens de la lumière (vers la droite) et vers le haut. Ici $\gamma=\dfrac{-1}{2}=\dfrac{3}{-6}=-0{,}5$.
<ul><li>$\gamma<0$ : image renversée ; $\gamma>0$ : image droite.</li><li>$|\gamma|>1$ : image agrandie ; $|\gamma|<1$ : image réduite.</li></ul></div>
<div class="box retenir"><b>Objet très éloigné</b>Un objet à l’infini (le Soleil, un paysage) donne une image dans le plan du foyer image F′. C’est ainsi qu’on mesure facilement $f'$.</div>

<h3>4. L’œil et son modèle</h3>
""" + OEIL + r"""
<div class="box def"><b>Modèle de l’œil réduit</b>
<ul><li>l’iris (qui délimite la pupille) → un <b>diaphragme</b> ;</li><li>le cristallin (et la cornée) → une <b>lentille convergente</b> ;</li><li>la rétine → un <b>écran</b>, où se forme l’image (réelle et renversée ; le cerveau la redresse).</li></ul></div>
""" + MODELE + r"""
<div class="box prop"><b>Accommodation</b>La distance cristallin-rétine est fixe (environ 17 mm). Pour voir net un objet proche, le cristallin se bombe : il devient <b>plus convergent</b> (sa distance focale diminue). C’est l’<b>accommodation</b>.</div>
""",
pieges=[
 r"Le rayon parallèle à l’axe passe par $F'$ (après la lentille), et celui qui passe par $F$ (avant la lentille) ressort parallèle. Ne les inverse pas.",
 r"Les grandeurs du grandissement sont algébriques : un objet à gauche de O a $\overline{OA}<0$ ; une image renversée a $\overline{A'B'}<0$.",
 r"Si l’objet est entre F et O, il n’y a pas d’image réelle sur l’écran : on voit une image virtuelle à travers la lentille (c’est la loupe).",
 r"Pour l’échelle d’un schéma, convertis toujours en carreaux puis reconvertis en cm.",
],
methodes=[
dict(t="Construire une image pas à pas", html=r"""
<div class="step"><span>1</span><div>Trace l’axe, la lentille, place O, F et F′ (à la distance $f'$ de part et d’autre de O), puis l’objet AB.</div></div>
<div class="step"><span>2</span><div>Depuis B, trace le rayon qui passe par O (tout droit).</div></div>
<div class="step"><span>3</span><div>Depuis B, trace le rayon parallèle à l’axe ; après la lentille, il passe par F′.</div></div>
<div class="step"><span>4</span><div>Les deux rayons se coupent en B′. A′ est le point de l’axe à la verticale de B′.</div></div>
""" + L2 + r"""
<p>Avec $f'=2$ cm, $\overline{OA}=-3$ cm, $AB=1$ cm : $\overline{OA'}=6$ cm, $\overline{A'B'}=-2$ cm, $\gamma=-2$ (image renversée, deux fois plus grande).</p>
"""),
dict(t="Calculer une taille d’image", html=r"""
<div class="box ex"><b>Exemple</b>$\overline{OA}=-30$ cm, $\overline{OA'}=15$ cm, $AB=4$ cm. $\gamma=\dfrac{15}{-30}=-0{,}5$, donc $\overline{A'B'}=\gamma\times\overline{AB}=-0{,}5\times4=-2$ cm : image de 2 cm, renversée.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Un rayon lumineux qui passe par le centre optique O d’une lentille :",opts=["n’est pas dévié","ressort par F′","ressort parallèle à l’axe","est réfléchi"],a=0,sol=r"C’est le premier rayon particulier."),
dict(lvl=1,type="qcm",q=r"Un rayon arrivant parallèlement à l’axe optique ressort :",opts=["en passant par le foyer image F′","en passant par le foyer objet F","sans être dévié","parallèle à l’axe"],a=0,sol=r"Les rayons parallèles à l’axe convergent en F′."),
dict(lvl=1,type="num",q=r"On forme l’image nette du Soleil sur un écran placé à $12$ cm d’une lentille. Quelle est sa distance focale, en cm ?",a=12,unit="cm",sol=r"Un objet très éloigné donne une image dans le plan focal image : $f'=12$ cm."),
dict(lvl=1,type="qcm",q=r"Dans le modèle de l’œil réduit, la rétine est représentée par :",opts=["un écran","une lentille","un diaphragme","un miroir"],a=0,sol=r"L’image se forme sur la rétine, modélisée par un écran."),
dict(lvl=2,type="num",q=r"Sur ce schéma (1 carreau = 1 cm), calcule le grandissement $\gamma$."+L1,a=-0.5,unit="",sol=r"$\overline{A'B'}=-1$ cm et $\overline{AB}=2$ cm : $\gamma=\dfrac{-1}{2}=-0{,}5$. (Ou $\dfrac{\overline{OA'}}{\overline{OA}}=\dfrac{3}{-6}$.)"),
dict(lvl=2,type="qcm",q=r"Une image renversée correspond à un grandissement :",opts=["négatif","positif","égal à 1","supérieur à 1"],a=0,sol=r"$\overline{A'B'}$ et $\overline{AB}$ sont de signes contraires : $\gamma<0$."),
dict(lvl=2,type="num",q=r"$\overline{OA}=-30$ cm, $\overline{OA'}=15$ cm et l’objet mesure $4$ cm. Quelle est la taille de l’image, en cm ?",a=2,unit="cm",sol=r"$\gamma=\dfrac{15}{-30}=-0{,}5$ ; $|\overline{A'B'}|=0{,}5\times4=2$ cm (image renversée)."),
dict(lvl=2,type="vf",q=r"Une lentille convergente donne toujours une image réelle que l’on peut recueillir sur un écran.",a=False,sol=r"Faux : si l’objet est placé entre F et O, il n’y a pas d’image réelle (effet loupe)."),
dict(lvl=2,type="qcm",q=r"Un objet très éloigné donne une image :",opts=["dans le plan du foyer image F′","sur la lentille","au foyer objet F","à l’infini"],a=0,sol=r"Les rayons venant de très loin sont presque parallèles : ils convergent dans le plan focal image."),
dict(lvl=3,type="num",q=r"Sur ce schéma (1 carreau = 1 cm), à quelle distance de la lentille se trouve l’image, en cm ?"+L2,a=6,unit="cm",sol=r"Les rayons issus de B se coupent en B′, à 6 carreaux à droite de O : $\overline{OA'}=6$ cm."),
dict(lvl=3,type="qcm",q=r"Quand on regarde un objet de plus en plus proche, le cristallin :",opts=["devient plus convergent (distance focale plus petite)","devient moins convergent","s’éloigne de la rétine","ne change pas"],a=0,sol=r"La distance cristallin-rétine étant fixe, le cristallin se bombe pour garder l’image nette : c’est l’accommodation."),
dict(lvl=3,type="open",q=r"Explique comment déterminer rapidement la distance focale d’une lentille avec une fenêtre éloignée et une feuille blanche.",sol=r"La fenêtre, éloignée, se comporte comme un objet à l’infini : son image se forme dans le plan focal image. On déplace la feuille derrière la lentille jusqu’à obtenir une image nette : la distance lentille-feuille est la distance focale $f'$."),
],
bilan=dict(titre="Devoir bilan — Lentilles et vision",duree=55,calc=True,exos=[
dict(intro=r"<p>Un objet AB de hauteur $2$ cm est placé à $6$ cm d’une lentille convergente de distance focale $f'=2$ cm (1 carreau = 1 cm).</p>"+L1_SANS,qs=[
 dict(q=r"Où sont placés F et F′ ? Rappelle la définition de F′.",pts=2,sol=r"À 2 cm de part et d’autre de O. F′ est le point où convergent les rayons arrivant parallèles à l’axe."),
 dict(q=r"Décris les deux rayons issus de B que tu traces pour construire l’image.",pts=2,sol=r"Le rayon passant par O (non dévié) et le rayon parallèle à l’axe (qui ressort par F′)."+L1),
 dict(q=r"Donne la position $\overline{OA'}$, la taille et le sens de l’image.",pts=2,sol=r"$\overline{OA'}=3$ cm ; $\overline{A'B'}=-1$ cm : image réelle, renversée, de 1 cm."),
 dict(q=r"Calcule le grandissement de deux façons.",pts=2,sol=r"$\gamma=\dfrac{\overline{A'B'}}{\overline{AB}}=\dfrac{-1}{2}=-0{,}5$ et $\gamma=\dfrac{\overline{OA'}}{\overline{OA}}=\dfrac{3}{-6}=-0{,}5$."),
]),
dict(intro=r"<p>L’objectif d’un appareil photo est modélisé par une lentille convergente de distance focale $f'=50$ mm. On photographie un arbre de $10$ m de haut situé à $100$ m.</p>",qs=[
 dict(q=r"L’arbre est très éloigné. Où se forme son image ? À quelle distance de l’objectif faut-il placer le capteur ?",pts=2,sol=r"Dans le plan focal image : le capteur est à environ $50$ mm de l’objectif."),
 dict(q=r"On prend $\overline{OA}=-100$ m et $\overline{OA'}=0{,}050$ m. Calcule le grandissement.",pts=2,sol=r"$\gamma=\dfrac{0{,}050}{-100}=-5{,}0\times10^{-4}$."),
 dict(q=r"En déduire la hauteur de l’image de l’arbre sur le capteur, en mm.",pts=2,sol=r"$|\overline{A'B'}|=5{,}0\times10^{-4}\times10=5{,}0\times10^{-3}$ m $=5{,}0$ mm (image renversée)."),
]),
dict(intro=r"<p>Un œil est modélisé par un diaphragme, une lentille et un écran distant de $17$ mm de la lentille.</p>",qs=[
 dict(q=r"Associe chaque élément du modèle à une partie de l’œil.",pts=2,sol=r"Diaphragme ↔ iris ; lentille ↔ cristallin (et cornée) ; écran ↔ rétine."),
 dict(q=r"Pour un objet à l’infini, quelle doit être la distance focale de la lentille pour que l’image soit nette ? Justifie.",pts=2,sol=r"$f'=17$ mm : l’image d’un objet à l’infini se forme au foyer image, qui doit donc être sur la rétine."),
 dict(q=r"L’objet se rapproche. Comment l’œil garde-t-il une image nette ?",pts=2,sol=r"La distance lentille-rétine ne change pas : le cristallin se bombe et devient plus convergent (sa distance focale diminue). C’est l’accommodation."),
]),
]),
)
