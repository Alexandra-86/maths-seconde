from _pc import svg

ETATS = svg(440, 330, r"""
<defs><marker id="per" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--red)"/></marker>
<marker id="peb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--blue)"/></marker></defs>
<g font-size="17" font-weight="700" text-anchor="middle" fill="var(--ink)">
<rect x="30" y="230" width="110" height="44" rx="10" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/><text x="85" y="258">SOLIDE</text>
<rect x="300" y="230" width="110" height="44" rx="10" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/><text x="355" y="258">LIQUIDE</text>
<rect x="165" y="22" width="110" height="44" rx="10" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/><text x="220" y="50">GAZ</text></g>
<g stroke-width="2.4" fill="none">
<path d="M145,240 Q220,210 295,240" stroke="var(--red)" marker-end="url(#per)"/><path d="M295,266 Q220,296 145,266" stroke="var(--blue)" marker-end="url(#peb)"/>
<path d="M330,225 Q330,120 280,60" stroke="var(--red)" marker-end="url(#per)"/><path d="M262,72 Q300,140 305,225" stroke="var(--blue)" marker-end="url(#peb)"/>
<path d="M100,225 Q110,120 160,60" stroke="var(--red)" marker-end="url(#per)"/><path d="M178,72 Q140,140 125,225" stroke="var(--blue)" marker-end="url(#peb)"/></g>
<g font-size="15" font-weight="600" text-anchor="middle" paint-order="stroke" stroke="var(--card)" stroke-width="4">
<text x="220" y="216" fill="var(--red)">fusion</text><text x="220" y="304" fill="var(--blue)">solidification</text>
<text x="392" y="128" fill="var(--red)">vaporisation</text><text x="392" y="150" fill="var(--blue)">liquéfaction</text>
<text x="52" y="128" fill="var(--red)">sublimation</text><text x="52" y="150" fill="var(--blue)">condensation</text></g>
<g font-size="12.5" fill="var(--mut)"><text x="220" y="326" text-anchor="middle">en rouge : le corps reçoit de l’énergie · en bleu : il en cède</text></g>
""", "Les six changements d’état. En rouge, ceux où le corps reçoit de l’énergie : fusion (solide vers liquide), vaporisation (liquide vers gaz), sublimation (solide vers gaz). En bleu, ceux où il en cède : solidification, liquéfaction, condensation.", 440)

CH = dict(
id="pcphysique", part="matiere",
title="Transformations physiques : les changements d’état",
sub="Fusion, vaporisation, sublimation et leurs inverses · équation d’un changement d’état · endothermique, exothermique · Q = m × L",
objectifs=[
 "Nommer les six changements d’état et citer des exemples de la vie courante et de l’environnement.",
 "Écrire l’équation d’un changement d’état avec les états physiques (s), (l), (g).",
 "Distinguer fusion et dissolution.",
 "Identifier le sens du transfert thermique et dire si un changement d’état est endothermique ou exothermique.",
 "Utiliser la relation $Q=m\\times L$ entre l’énergie transférée et l’énergie massique de changement d’état.",
],
fiche=r"""
<h3>1. Les changements d’état</h3>
<p>Lors d’une <b>transformation physique</b>, l’espèce chimique reste la même : seul son état (solide, liquide, gaz) change. Les molécules ne sont ni cassées ni créées.</p>
""" + ETATS + r"""
<div class="box ex"><b>Dans la vie courante</b>Neige qui fond (fusion) ; eau qui gèle (solidification) ; linge qui sèche, eau qui bout (vaporisation) ; buée sur un miroir, rosée (liquéfaction) ; givre sur une vitre (condensation) ; glace carbonique qui « fume » (sublimation).</div>

<h3>2. Écrire l’équation d’un changement d’état</h3>
<div class="box def"><b>Écriture</b>On écrit la formule de l’espèce avec son état physique : (s) solide, (l) liquide, (g) gaz. Exemple, la fusion de l’eau :
$$\mathrm{H_2O(s)}\longrightarrow\mathrm{H_2O(l)}$$ La formule ne change pas : c’est bien une transformation physique.</div>
<div class="box piege"><b>Fusion ou dissolution ?</b>La <b>fusion</b> concerne une seule espèce qui passe de l’état solide à l’état liquide (le beurre fond dans la poêle). La <b>dissolution</b> concerne deux espèces : un soluté se disperse dans un solvant (le sucre se dissout dans le café, il ne « fond » pas).</div>

<h3>3. Changements d’état et énergie</h3>
<div class="box prop"><b>Sens du transfert</b>
<ul><li>Pour passer vers un état plus « désordonné » (solide → liquide → gaz), le corps doit <b>recevoir</b> de l’énergie : <b>fusion, vaporisation, sublimation</b> sont <b>endothermiques</b>.</li>
<li>Les changements inverses <b>libèrent</b> de l’énergie vers l’extérieur : <b>solidification, liquéfaction, condensation</b> sont <b>exothermiques</b>.</li></ul></div>
<div class="box retenir"><b>Énergie massique de changement d’état</b>L’énergie transférée lors du changement d’état d’une masse $m$ d’une espèce est
$$Q=m\times L$$ $Q$ en joules (J), $m$ en kg, $L$ en J/kg. Pour l’eau : $L_{\text{fusion}}=3{,}34\times10^5$ J/kg et $L_{\text{vaporisation}}=2{,}26\times10^6$ J/kg.</div>
<p>Exemple : fondre 1 kg de glace demande $334$ kJ, autant qu’il en faut pour chauffer ce litre d’eau de 0 °C à 80 °C ! C’est pour cela que les glaçons refroidissent si bien une boisson.</p>
""",
pieges=[
 r"La liquéfaction est le passage gaz → liquide ; la condensation (en physique-chimie) est le passage gaz → solide.",
 r"Le sucre ne fond pas dans l’eau, il se dissout : c’est une dissolution, pas une fusion.",
 r"Dans $Q=m\times L$, la masse est en <b>kg</b> si $L$ est en J/kg : $200$ g $=0{,}200$ kg.",
 r"« Endothermique » : le système <b>reçoit</b> de l’énergie (il en prend à son environnement, qui se refroidit).",
],
methodes=[
dict(t="Nommer un changement d’état et écrire son équation", html=r"""
<div class="step"><span>1</span><div>Repère l’état initial et l’état final.</div></div>
<div class="step"><span>2</span><div>Nomme le changement grâce au schéma.</div></div>
<div class="step"><span>3</span><div>Écris l’équation avec la même formule des deux côtés et les états physiques.</div></div>
<div class="box ex"><b>Exemple</b>La buée sur le miroir : la vapeur d’eau devient liquide, c’est une liquéfaction : $\mathrm{H_2O(g)}\longrightarrow\mathrm{H_2O(l)}$. Elle est exothermique.</div>
"""),
dict(t="Calculer une énergie de changement d’état", html=r"""
<div class="step"><span>1</span><div>Choisis la bonne énergie massique (fusion ou vaporisation).</div></div>
<div class="step"><span>2</span><div>Convertis la masse en kg et applique $Q=m\times L$.</div></div>
<div class="step"><span>3</span><div>Indique le sens : reçue (endothermique) ou cédée (exothermique).</div></div>
<div class="box ex"><b>Exemple</b>Faire fondre $200$ g de glace : $Q=0{,}200\times3{,}34\times10^5=6{,}68\times10^4$ J $=66{,}8$ kJ, reçue par la glace.</div>
"""),
dict(t="Retrouver une masse ou une énergie massique", html=r"""
<p>On isole la grandeur cherchée : $m=\dfrac{Q}{L}$ ou $L=\dfrac{Q}{m}$.</p>
<div class="box ex"><b>Exemple</b>Avec $1\,000$ kJ, on fait fondre $m=\dfrac{1{,}000\times10^6}{3{,}34\times10^5}\approx2{,}99$ kg de glace.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Le passage de l’état solide à l’état liquide s’appelle :",opts=["la fusion","la solidification","la vaporisation","la dissolution"],a=0,sol=r"Solide → liquide : fusion."),
dict(lvl=1,type="qcm",q=r"Le passage de l’état gazeux à l’état liquide s’appelle :",opts=["la liquéfaction","la vaporisation","la condensation","la sublimation"],a=0,sol=r"Gaz → liquide : liquéfaction (la condensation est gaz → solide)."),
dict(lvl=1,type="qcm",q=r"Équation de la vaporisation de l’eau :",opts=[r"$\mathrm{H_2O(l)}\longrightarrow\mathrm{H_2O(g)}$",r"$\mathrm{H_2O(g)}\longrightarrow\mathrm{H_2O(l)}$",r"$\mathrm{H_2O(s)}\longrightarrow\mathrm{H_2O(l)}$",r"$\mathrm{H_2O(l)}\longrightarrow\mathrm{H_2}+\mathrm{O}$"],a=0,sol=r"Vaporisation : liquide → gaz. La formule ne change pas."),
dict(lvl=1,type="vf",q=r"« Le sucre fond dans le café » est une phrase correcte en physique-chimie.",a=False,sol=r"Faux : le sucre se <b>dissout</b> dans le café (dissolution). Fondre, c’est passer de solide à liquide pour une seule espèce."),
dict(lvl=1,type="qcm",q=r"La fusion de la glace est :",opts=["endothermique","exothermique","ni l’un ni l’autre"],a=0,sol=r"La glace doit recevoir de l’énergie pour fondre."),
dict(lvl=2,type="num",q=r"Quelle énergie faut-il fournir pour faire fondre $200$ g de glace à 0 °C ? ($L_{fus}=334$ kJ/kg)",a=66.8,unit="kJ",sol=r"$Q=m\times L=0{,}200\times334=66{,}8$ kJ."),
dict(lvl=2,type="num",q=r"Quelle énergie libère la liquéfaction de $50$ g de vapeur d’eau ? ($L_{vap}=2\,260$ kJ/kg)",a=113,unit="kJ",sol=r"$Q=0{,}050\times2\,260=113$ kJ, cédés à l’environnement (c’est pour cela qu’une brûlure par la vapeur est grave)."),
dict(lvl=2,type="qcm",q=r"Pourquoi la transpiration nous rafraîchit-elle ?",opts=["la vaporisation de la sueur prend de l’énergie à la peau","la sueur est froide","la liquéfaction de la sueur libère de l’énergie","la sueur se solidifie"],a=0,sol=r"La vaporisation est endothermique : l’énergie nécessaire est prise au corps, qui se refroidit."),
dict(lvl=2,type="qcm",q=r"En hiver, du givre se forme sur une vitre : de la vapeur d’eau devient directement solide. C’est :",opts=["une condensation, exothermique","une solidification, endothermique","une sublimation, endothermique","une liquéfaction, exothermique"],a=0,sol=r"Gaz → solide : condensation. Elle libère de l’énergie (exothermique)."),
dict(lvl=2,type="num",q=r"Quelle masse de glace à 0 °C peut-on faire fondre avec $1\,000$ kJ ? ($L_{fus}=334$ kJ/kg)",a=2.99,tol=0.02,unit="kg",sol=r"$m=\dfrac{Q}{L}=\dfrac{1\,000}{334}\approx2{,}99$ kg."),
dict(lvl=3,type="num",q=r"Il faut $150$ kJ pour faire fondre $0{,}45$ kg d’un solide. Calcule son énergie massique de fusion.",a=333,tol=1.5,unit="kJ/kg",sol=r"$L=\dfrac{Q}{m}=\dfrac{150}{0{,}45}\approx333$ kJ/kg (c’est très proche de celle de l’eau)."),
dict(lvl=3,type="qcm",q=r"Un glaçon fond dans un verre d’eau. Que se passe-t-il pour l’eau liquide du verre ?",opts=["elle se refroidit, car elle cède de l’énergie au glaçon","elle se réchauffe, car le glaçon lui donne de l’énergie","sa température ne change pas"],a=0,sol=r"La fusion est endothermique : le glaçon prend l’énergie dont il a besoin à l’eau du verre, qui se refroidit."),
dict(lvl=3,type="open",q=r"Explique pourquoi des glaçons à 0 °C refroidissent beaucoup mieux une boisson que la même masse d’eau liquide à 0 °C.",sol=r"En fondant, les glaçons absorbent en plus l’énergie de fusion ($334$ kJ par kg), prise à la boisson. L’eau liquide à 0 °C n’absorbe que l’énergie nécessaire pour se réchauffer, bien plus faible."),
],
bilan=dict(titre="Devoir bilan — Les changements d’état",duree=50,calc=True,exos=[
dict(intro=r"<p>Situations de la vie courante.</p>",qs=[
 dict(q=r"Nomme le changement d’état : a) la neige fond ; b) de la buée apparaît sur un miroir ; c) une flaque sèche ; d) un antimite solide « disparaît » dans l’armoire ; e) du givre se forme.",pts=2.5,sol=r"a) fusion ; b) liquéfaction ; c) vaporisation ; d) sublimation ; e) condensation. (0,5 point chacun)"),
 dict(q=r"Écris l’équation de la solidification de l’eau et celle de la sublimation du diiode $\mathrm{I_2}$.",pts=1.5,sol=r"$\mathrm{H_2O(l)}\longrightarrow\mathrm{H_2O(s)}$ ; $\mathrm{I_2(s)}\longrightarrow\mathrm{I_2(g)}$."),
 dict(q=r"Classe les cinq changements de la question 1 en endothermiques et exothermiques.",pts=1.5,sol=r"Endothermiques : a, c, d (fusion, vaporisation, sublimation). Exothermiques : b, e (liquéfaction, condensation)."),
 dict(q=r"Explique la différence entre fusion et dissolution avec un exemple de chaque.",pts=1.5,sol=r"Fusion : une seule espèce passe de solide à liquide (le beurre fond). Dissolution : un soluté se disperse dans un solvant (le sel se dissout dans l’eau)."),
]),
dict(intro=r"<p>Données : $L_{fus}(\text{eau})=3{,}34\times10^5$ J/kg.</p>",qs=[
 dict(q=r"Calcule l’énergie nécessaire pour faire fondre $100$ g de glaçons à 0 °C.",pts=2,sol=r"$Q=0{,}100\times3{,}34\times10^5=3{,}34\times10^4$ J $=33{,}4$ kJ."),
 dict(q=r"Cette énergie est-elle reçue ou cédée par les glaçons ? Comment qualifie-t-on la fusion ?",pts=2,sol=r"Reçue par les glaçons : la fusion est endothermique."),
 dict(q=r"Quelle énergie un congélateur doit-il retirer à $1{,}5$ kg d’eau liquide à 0 °C pour la transformer en glace ?",pts=2,sol=r"$Q=1{,}5\times3{,}34\times10^5=5{,}0\times10^5$ J (501 kJ)."),
 dict(q=r"Pour la solidification, l’énergie est-elle reçue ou cédée par l’eau ?",pts=1,sol=r"Cédée : la solidification est exothermique (le congélateur évacue cette énergie)."),
]),
dict(intro=r"<p>Pendant un effort, un sportif élimine $0{,}50$ kg d’eau par transpiration, qui s’évapore sur sa peau. À 37 °C, $L_{vap}=2{,}4\times10^6$ J/kg.</p>",qs=[
 dict(q=r"Calcule l’énergie nécessaire à la vaporisation de cette eau.",pts=2,sol=r"$Q=0{,}50\times2{,}4\times10^6=1{,}2\times10^6$ J."),
 dict(q=r"D’où provient cette énergie ? Quel est l’effet sur le corps ?",pts=2,sol=r"Elle est prise au corps (à la peau) : le corps se refroidit. La transpiration régule la température."),
 dict(q=r"Pourquoi a-t-on froid avec un tee-shirt mouillé quand il y a du vent ?",pts=2,sol=r"Le vent accélère la vaporisation de l’eau du tee-shirt ; cette vaporisation, endothermique, prend de l’énergie au corps, qui se refroidit."),
]),
]),
)
