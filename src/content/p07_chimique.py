from _pc import svg

REFLUX = svg(300, 330, r"""
<rect x="70" y="270" width="160" height="40" rx="8" fill="var(--soft)" stroke="var(--ink)" stroke-width="2"/>
<text x="150" y="295" text-anchor="middle" font-size="13" fill="var(--ink)">chauffe-ballon</text>
<path d="M126,186 L126,206 A40,40 0 1 0 174,206 L174,186" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>
<path d="M114,235 A38,38 0 0 0 186,235 Z" fill="#cfe3ff" opacity=".8"/>
<circle cx="138" cy="250" r="3" fill="var(--mut)"/><circle cx="160" cy="244" r="3" fill="var(--mut)"/>
<rect x="132" y="30" width="36" height="156" rx="8" fill="var(--card)" stroke="var(--ink)" stroke-width="2"/>
<path d="M150,30 L150,186" stroke="var(--ink)" stroke-width="1.5"/>
<path d="M140,50 q10,10 0,20 q10,10 0,20 q10,10 0,20 q10,10 0,20 q10,10 0,20" fill="none" stroke="var(--blue)" stroke-width="1.5"/>
<line x1="168" y1="160" x2="214" y2="160" stroke="var(--blue)" stroke-width="3"/><path d="M178,153 L168,160 L178,167" fill="none" stroke="var(--blue)" stroke-width="2.4"/>
<line x1="168" y1="56" x2="214" y2="56" stroke="var(--blue)" stroke-width="3"/><path d="M204,49 L214,56 L204,63" fill="none" stroke="var(--blue)" stroke-width="2.4"/>
<g font-size="13" fill="var(--ink)" paint-order="stroke" stroke="var(--card)" stroke-width="4">
<text x="218" y="164" fill="var(--blue)">entrée d’eau</text><text x="218" y="60" fill="var(--blue)">sortie d’eau</text>
<text x="128" y="110" text-anchor="end">réfrigérant</text><text x="128" y="126" text-anchor="end">à eau</text>
<text x="20" y="226">ballon</text><text x="20" y="242">+ mélange</text><text x="20" y="258">+ pierre ponce</text></g>
""", "Montage de chauffage à reflux : ballon chauffé par un chauffe-ballon, surmonté d’un réfrigérant à eau (entrée d’eau en bas, sortie en haut)", 300)
REACT = "".join(f'<div class="box ex"><b>{t}</b>$${e}$$</div>' for t, e in [
 ("Combustion du carbone", r"\ce{C(s) + O2(g) -> CO2(g)}"),
 ("Combustion du méthane", r"\ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(g)}"),
 ("Corrosion du zinc par l’acide chlorhydrique", r"\ce{Zn(s) + 2H+(aq) -> Zn^2+(aq) + H2(g)}"),
 ("Action d’un acide sur le calcaire", r"\begin{aligned}&\ce{CaCO3(s) + 2H+(aq)}\\ &\ce{-> Ca^2+(aq) + CO2(g) + H2O(l)}\end{aligned}"),
 ("Acide chlorhydrique + soude (hydroxyde de sodium)", r"\ce{H+(aq) + HO-(aq) -> H2O(l)}"),
])

CH = dict(
id="pcchimique", part="matiere",
title="Transformations chimiques",
sub="Réactifs, produits, espèces spectatrices · équation ajustée · réactif limitant · exo/endothermique · synthèse",
objectifs=[
 "Décrire une transformation chimique par son état initial et son état final ; identifier réactifs, produits et espèces spectatrices.",
 "Écrire et ajuster une équation de réaction (conservation des éléments et des charges).",
 "Connaître les équations des combustions du carbone et du méthane, de la corrosion d’un métal par un acide, de l’action d’un acide sur le calcaire et de la réaction entre acide chlorhydrique et soude.",
 "Utiliser la stœchiométrie pour trouver le réactif limitant et la composition de l’état final.",
 "Dire si une transformation est endothermique ou exothermique à partir d’un suivi de température.",
 "Décrire une synthèse au laboratoire (montage à reflux) et comparer le produit à l’espèce naturelle par CCM.",
],
fiche=r"""
<h3>1. Modéliser une transformation chimique</h3>
<div class="box def"><b>Vocabulaire</b>
<ul><li>Au cours d’une transformation chimique, des espèces disparaissent (les <b>réactifs</b>) et d’autres apparaissent (les <b>produits</b>).</li>
<li>Une <b>espèce spectatrice</b> est présente mais ne participe pas : elle n’apparaît pas dans l’équation (le diazote de l’air lors d’une combustion, les ions $\mathrm{Na^+}$ et $\mathrm{Cl^-}$ lors de la réaction entre acide chlorhydrique et soude).</li>
<li>On modélise la transformation par une <b>réaction chimique</b>, écrite sous forme d’<b>équation</b> : réactifs → produits.</li></ul></div>
<div class="box prop"><b>Lois de conservation</b>Au cours d’une réaction chimique, les <b>éléments chimiques</b> et les <b>charges électriques</b> se conservent : il doit y avoir autant d’atomes de chaque élément et la même charge totale de chaque côté. On ajuste l’équation avec des <b>coefficients stœchiométriques</b> placés devant les formules (on ne change jamais les formules).</div>

<h3>2. Les réactions à connaître</h3>
""" + REACT + r"""

<h3>3. Réactif limitant</h3>
<div class="box def"><b>Définitions</b>Le <b>réactif limitant</b> est celui qui est entièrement consommé à la fin de la transformation (c’est lui qui l’arrête). L’autre réactif est en <b>excès</b> : il en reste dans l’état final. Si les deux réactifs disparaissent ensemble, ils étaient dans les <b>proportions stœchiométriques</b>.</div>
<div class="box retenir"><b>Méthode</b>Pour une réaction $a\,\mathrm{A}+b\,\mathrm{B}\to\dots$, on compare $\dfrac{n(\mathrm A)}{a}$ et $\dfrac{n(\mathrm B)}{b}$ : le plus petit des deux correspond au réactif limitant.</div>
<div class="box ex"><b>Exemple</b>$\ce{CH4 + 2O2 -> CO2 + 2H2O}$ avec 1 mol de méthane et 3 mol de dioxygène. $\dfrac{1}{1}=1$ et $\dfrac{3}{2}=1{,}5$ : le méthane est limitant. Il consomme 2 mol de $\mathrm{O_2}$ ; dans l’état final : 1 mol de $\mathrm{O_2}$ restant, 1 mol de $\mathrm{CO_2}$, 2 mol d’eau.</div>

<h3>4. Transformations exothermiques et endothermiques</h3>
<div class="box prop"><b>Propriété</b>Une transformation chimique s’accompagne d’un transfert d’énergie avec l’extérieur. Si la température du milieu <b>augmente</b>, la transformation <b>libère</b> de l’énergie : elle est <b>exothermique</b> (combustions, acide + soude). Si la température <b>diminue</b>, elle est <b>endothermique</b> (acide citrique + bicarbonate de soude). Plus il y a de réactif limitant, plus l’énergie échangée est grande.</div>

<h3>5. Synthèse d’une espèce présente dans la nature</h3>
<p>On peut fabriquer au laboratoire une espèce qui existe dans la nature (un arôme, comme l’acétate d’isoamyle de la banane). On chauffe le mélange de réactifs avec un <b>montage à reflux</b> :</p>
""" + REFLUX + r"""
<ul><li>le <b>chauffage</b> accélère la transformation ;</li><li>le <b>réfrigérant</b> liquéfie les vapeurs, qui retombent dans le ballon : <b>aucune matière n’est perdue</b> ;</li><li>la pierre ponce régularise l’ébullition.</li></ul>
<p>On vérifie ensuite par une <b>CCM</b> que le produit synthétisé et l’espèce naturelle donnent une tache à la même hauteur : c’est la même espèce. L’espèce synthétisée a exactement les mêmes propriétés que l’espèce naturelle.</p>
""",
pieges=[
 r"Pour ajuster une équation, on change les <b>coefficients</b>, jamais les indices des formules : $\mathrm{H_2O}$ reste $\mathrm{H_2O}$.",
 r"N’oublie pas de vérifier les <b>charges</b> quand il y a des ions : dans $\ce{Zn + 2H+ -> Zn^2+ + H2}$, il y a $+2$ de chaque côté.",
 r"Le réactif limitant n’est pas forcément celui dont on a la plus petite quantité : il faut tenir compte des coefficients.",
 r"Les espèces spectatrices n’apparaissent pas dans l’équation, mais elles sont bien présentes dans le mélange.",
],
methodes=[
dict(t="Ajuster une équation", html=r"""
<div class="step"><span>1</span><div>Compte les atomes de chaque élément de chaque côté.</div></div>
<div class="step"><span>2</span><div>Ajuste d’abord les éléments qui n’apparaissent que dans une espèce de chaque côté (souvent C, puis H), et l’oxygène en dernier.</div></div>
<div class="step"><span>3</span><div>Vérifie les charges s’il y a des ions.</div></div>
<div class="box ex"><b>Exemple</b>$\ce{CH4 + O2 -> CO2 + H2O}$. C : 1 = 1. H : 4 à gauche, il faut 2 $\mathrm{H_2O}$. O : à droite $2+2=4$, il faut 2 $\mathrm{O_2}$. Résultat : $\ce{CH4 + 2O2 -> CO2 + 2H2O}$.</div>
"""),
dict(t="Trouver le réactif limitant et l’état final", html=r"""
<div class="step"><span>1</span><div>Écris l’équation ajustée.</div></div>
<div class="step"><span>2</span><div>Calcule $\dfrac{n_i}{\text{coefficient}}$ pour chaque réactif : le plus petit indique le limitant.</div></div>
<div class="step"><span>3</span><div>Le limitant disparaît ; calcule ce qu’il consomme de l’autre réactif et ce qu’il forme de produits, avec les coefficients.</div></div>
<div class="box ex"><b>Exemple</b>$\ce{2H2 + O2 -> 2H2O}$, avec 4 mol de $\mathrm{H_2}$ et 3 mol de $\mathrm{O_2}$. $\frac42=2$ et $\frac31=3$ : $\mathrm{H_2}$ limitant. Il consomme 2 mol de $\mathrm{O_2}$ et forme 4 mol d’eau. État final : 4 mol d’eau et 1 mol de $\mathrm{O_2}$.</div>
"""),
dict(t="Utiliser l’état final", html=r"""
<p>Si un réactif est encore présent à la fin, c’est l’<b>autre</b> qui était limitant.</p>
<div class="box ex"><b>Exemple</b>On verse de l’acide chlorhydrique sur du zinc ; à la fin, il reste du zinc solide et l’effervescence s’est arrêtée. Le zinc est en excès : ce sont les ions $\mathrm{H^+}$ (l’acide) qui étaient limitants.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Lors de la combustion du carbone, les réactifs sont :",opts=[r"le carbone et le dioxygène",r"le dioxyde de carbone",r"le carbone et le dioxyde de carbone",r"le dioxygène et le diazote"],a=0,sol=r"$\ce{C + O2 -> CO2}$ : C et $\mathrm{O_2}$ sont consommés."),
dict(lvl=1,type="num",q=r"Quel coefficient faut-il devant $\mathrm{O_2}$ ? $\mathrm{CH_4}+\ldots\,\mathrm{O_2}\longrightarrow\mathrm{CO_2}+2\,\mathrm{H_2O}$",a=2,sol=r"À droite : $2+2\times1=4$ atomes O, donc 2 $\mathrm{O_2}$."),
dict(lvl=1,type="qcm",q=r"Lors de la réaction entre l’acide chlorhydrique ($\mathrm{H^+}$ + $\mathrm{Cl^-}$) et la soude ($\mathrm{Na^+}$ + $\mathrm{HO^-}$), les espèces spectatrices sont :",opts=[r"$\mathrm{Na^+}$ et $\mathrm{Cl^-}$",r"$\mathrm{H^+}$ et $\mathrm{HO^-}$",r"l’eau",r"il n’y en a pas"],a=0,sol=r"L’équation est $\ce{H+ + HO- -> H2O}$ : $\mathrm{Na^+}$ et $\mathrm{Cl^-}$ ne réagissent pas."),
dict(lvl=1,type="vf",q=r"Au cours d’une transformation chimique, les éléments chimiques sont conservés.",a=True,sol=r"Vrai : les atomes se réarrangent, mais les noyaux ne changent pas."),
dict(lvl=2,type="num",q=r"Quel coefficient faut-il devant Al ? $\ldots\,\mathrm{Al}+3\,\mathrm{O_2}\longrightarrow2\,\mathrm{Al_2O_3}$",a=4,sol=r"À droite : $2\times2=4$ atomes Al. Donc $\ce{4Al + 3O2 -> 2Al2O3}$ (O : 6 = 6)."),
dict(lvl=2,type="qcm",q=r"On verse du vinaigre (acide) sur du calcaire : une effervescence apparaît. Comment identifier le gaz ?",opts=["l’eau de chaux se trouble","une bûchette incandescente se rallume","une petite détonation se produit","le sulfate de cuivre bleuit"],a=0,sol=r"Le gaz est du dioxyde de carbone : $\ce{CaCO3 + 2H+ -> Ca^2+ + CO2 + H2O}$."),
dict(lvl=2,type="qcm",q=r"Le zinc réagit avec l’acide chlorhydrique en produisant un gaz. Lequel, et comment le tester ?",opts=["du dihydrogène : petite détonation avec une flamme","du dioxygène : bûchette rallumée","du dioxyde de carbone : eau de chaux troublée","de la vapeur d’eau : sulfate de cuivre bleu"],a=0,sol=r"$\ce{Zn + 2H+ -> Zn^2+ + H2}$ : du dihydrogène."),
dict(lvl=2,type="qcm",q=r"$\ce{CH4 + 2O2 -> CO2 + 2H2O}$. On fait réagir 1 mol de méthane avec 3 mol de dioxygène. Le réactif limitant est :",opts=["le méthane","le dioxygène","aucun (proportions stœchiométriques)"],a=0,sol=r"$\frac11=1<\frac32=1{,}5$ : le méthane est limitant."),
dict(lvl=2,type="num",q=r"Dans la situation précédente, quelle quantité de dioxygène reste-t-il à la fin ?",a=1,unit="mol",sol=r"1 mol de $\mathrm{CH_4}$ consomme 2 mol de $\mathrm{O_2}$ : il reste $3-2=1$ mol."),
dict(lvl=2,type="qcm",q=r"Pendant une transformation, la température du mélange passe de 20 °C à 32 °C. La transformation est :",opts=["exothermique","endothermique","physique"],a=0,sol=r"La température augmente : la transformation libère de l’énergie."),
dict(lvl=2,type="qcm",q=r"Quel est le rôle du réfrigérant dans un montage à reflux ?",opts=["liquéfier les vapeurs pour qu’elles retombent dans le ballon","refroidir le mélange pour ralentir la réaction","chauffer le mélange","filtrer le produit"],a=0,sol=r"Les vapeurs sont liquéfiées et retombent : on chauffe longtemps sans perdre de matière."),
dict(lvl=3,type="num",q=r"$\ce{2H2 + O2 -> 2H2O}$. On fait réagir 4 mol de $\mathrm{H_2}$ et 3 mol de $\mathrm{O_2}$. Quelle quantité d’eau se forme ?",a=4,unit="mol",sol=r"$\frac42=2<\frac31=3$ : $\mathrm{H_2}$ limitant. 4 mol de $\mathrm{H_2}$ forment 4 mol d’eau (et consomment 2 mol de $\mathrm{O_2}$)."),
dict(lvl=3,type="qcm",q=r"On plonge du zinc dans de l’acide chlorhydrique. À la fin, l’effervescence s’arrête alors qu’il reste du zinc. Le réactif limitant est :",opts=[r"l’acide (les ions $\mathrm{H^+}$)",r"le zinc",r"le dihydrogène",r"les ions chlorure"],a=0,sol=r"Le zinc est encore présent : il était en excès. C’est l’acide qui a été entièrement consommé."),
dict(lvl=3,type="open",q=r"Le magnésium $\mathrm{Mg}$ réagit avec l’acide chlorhydrique ($\mathrm{H^+}$ + $\mathrm{Cl^-}$) : il se forme des ions $\mathrm{Mg^{2+}}$ et du dihydrogène. Écris l’équation ajustée et donne l’espèce spectatrice.",sol=r"$\ce{Mg(s) + 2H+(aq) -> Mg^2+(aq) + H2(g)}$. Vérification : Mg 1 = 1, H 2 = 2, charges $+2=+2$. Les ions chlorure $\mathrm{Cl^-}$ sont spectateurs."),
],
bilan=dict(titre="Devoir bilan — Transformations chimiques",duree=55,calc=True,exos=[
dict(intro=r"<p>Le méthane $\mathrm{CH_4}$ brûle dans le dioxygène en formant du dioxyde de carbone et de l’eau.</p>",qs=[
 dict(q=r"Cite les réactifs et les produits, et un test d’identification pour chaque produit.",pts=1.5,sol=r"Réactifs : $\mathrm{CH_4}$, $\mathrm{O_2}$. Produits : $\mathrm{CO_2}$ (eau de chaux troublée) et $\mathrm{H_2O}$ (sulfate de cuivre anhydre bleuit)."),
 dict(q=r"Écris l’équation ajustée de la réaction.",pts=2,sol=r"$\ce{CH4 + 2O2 -> CO2 + 2H2O}$."),
 dict(q=r"On fait réagir 2,0 mol de méthane avec 3,0 mol de dioxygène. Quel est le réactif limitant ?",pts=2,sol=r"$\frac{2{,}0}{1}=2{,}0$ et $\frac{3{,}0}{2}=1{,}5$ : le dioxygène est limitant."),
 dict(q=r"Donne la composition de l’état final.",pts=1.5,sol=r"3,0 mol de $\mathrm{O_2}$ consomment 1,5 mol de $\mathrm{CH_4}$ : il reste 0,5 mol de $\mathrm{CH_4}$. Il se forme 1,5 mol de $\mathrm{CO_2}$ et 3,0 mol d’eau."),
]),
dict(intro=r"<p>On verse de l’acide chlorhydrique sur du calcaire $\mathrm{CaCO_3}$.</p>",qs=[
 dict(q=r"Écris l’équation ajustée de la réaction (il se forme des ions calcium, du dioxyde de carbone et de l’eau).",pts=2,sol=r"$\ce{CaCO3(s) + 2H+(aq) -> Ca^2+(aq) + CO2(g) + H2O(l)}$."),
 dict(q=r"Quel gaz se dégage ? Comment le mettre en évidence ?",pts=2,sol=r"Du dioxyde de carbone : il trouble l’eau de chaux."),
 dict(q=r"À la fin, il reste un morceau de calcaire. Quel était le réactif limitant ? Que faire pour le faire disparaître ?",pts=2,sol=r"L’acide était limitant (le calcaire est en excès). Il faut ajouter de l’acide."),
]),
dict(intro=r"<p>On mélange de l’acide chlorhydrique et de la soude : la température passe de 20 °C à 27 °C.</p>",qs=[
 dict(q=r"La transformation est-elle endothermique ou exothermique ? Écris son équation et donne les espèces spectatrices.",pts=2,sol=r"Exothermique (la température augmente). $\ce{H+ + HO- -> H2O}$ ; $\mathrm{Na^+}$ et $\mathrm{Cl^-}$ sont spectateurs."),
 dict(q=r"On recommence avec deux fois plus de chaque réactif (même volume total). Que prévois-tu pour l’élévation de température ?",pts=1.5,sol=r"Elle sera plus grande : avec plus de réactif limitant, la transformation libère davantage d’énergie."),
 dict(q=r"Pour synthétiser un arôme, on utilise un montage à reflux. Explique le rôle du chauffage et du réfrigérant.",pts=2,sol=r"Le chauffage accélère la transformation ; le réfrigérant liquéfie les vapeurs qui retombent dans le ballon, ce qui évite les pertes de matière."),
 dict(q=r"Sur une CCM, le produit synthétisé donne une tache à la même hauteur que l’arôme naturel, et une deuxième tache plus basse. Interprète.",pts=1.5,sol=r"On a bien synthétisé l’espèce naturelle (même hauteur), mais le produit n’est pas pur : la deuxième tache correspond à une autre espèce (un reste de réactif par exemple)."),
]),
]),
)
