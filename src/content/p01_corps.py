from _pc import ccm

PALIER = r"""<div class="g" data-x="-1.2,13" data-y="-10,24" data-gy="2" data-xl="t (min)" data-yl="θ (°C)" data-f="(x>=0&&x<4)?20-5*x:(x>=4&&x<9)?0:(x>=9)?-2*(x-9):NaN|eau pure|0|6.5;(x>=0&&x<4.4)?20-5*x:(x>=4.4)?-2-1.2*(x-4.4):NaN|eau salée|1|7.5" data-alt="Courbes de refroidissement de l’eau pure (palier à 0 °C) et de l’eau salée (pas de palier)"></div>"""
FUSION = r"""<div class="g" data-x="-1.2,14" data-y="-12,130" data-gy="10" data-xl="t (min)" data-yl="θ (°C)" data-f="(x>=0&&x<4)?20+15*x:(x>=4&&x<10)?80:(x>=10)?80+10*(x-10):NaN|solide X|0" data-alt="Courbe d’échauffement d’un solide X avec un palier à 80 °C"></div>"""
CCM1 = ccm([("M", [0.25, 0.55, 0.8]), ("A", [0.55]), ("B", [0.8]), ("C", [0.4])], "Chromatogramme : M a trois taches, à la hauteur de A, de B et une troisième ; C n’est pas dans M")
TESTS = r"""<table class="stack"><tr><th>Espèce</th><th>Test</th><th>Résultat si l’espèce est présente</th></tr>
<tr><td>eau $\mathrm{H_2O}$</td><td>sulfate de cuivre anhydre (poudre blanche)</td><td>il devient <b>bleu</b></td></tr>
<tr><td>dioxygène $\mathrm{O_2}$</td><td>bûchette incandescente</td><td>elle se <b>rallume</b></td></tr>
<tr><td>dihydrogène $\mathrm{H_2}$</td><td>flamme approchée du tube</td><td>petite <b>détonation</b> (« aboiement »)</td></tr>
<tr><td>dioxyde de carbone $\mathrm{CO_2}$</td><td>eau de chaux</td><td>elle se <b>trouble</b> (blanchit)</td></tr></table>"""
RHO = r"""<table><tr><th>Espèce</th><th>$\rho$ (g/mL)</th></tr><tr><td>eau</td><td>1,00</td></tr><tr><td>éthanol</td><td>0,79</td></tr><tr><td>huile d’olive</td><td>0,92</td></tr><tr><td>glycérol</td><td>1,26</td></tr><tr><td>fer</td><td>7,9</td></tr><tr><td>air</td><td>0,0012 (soit 1,2 g/L)</td></tr></table>"""

CH = dict(
id="pccorps", part="matiere",
title="Corps purs, mélanges et identification",
sub="Corps pur, mélange · températures de changement d’état · masse volumique · tests chimiques · CCM · composition de l’air",
objectifs=[
 "Distinguer un corps pur d’un mélange, un mélange homogène d’un mélange hétérogène.",
 "Identifier une espèce chimique par sa température de changement d’état (palier), sa masse volumique ou un test chimique.",
 "Calculer et utiliser une masse volumique $\\rho=\\frac mV$, en changeant d’unité si besoin.",
 "Connaître les tests de l’eau, du dioxygène, du dihydrogène et du dioxyde de carbone.",
 "Réaliser et interpréter une chromatographie sur couche mince (CCM).",
 "Calculer une composition en masse (pourcentage) ; connaître la composition de l’air et l’ordre de grandeur de sa masse volumique.",
],
fiche=r"""
<h3>1. Corps pur ou mélange ?</h3>
<div class="box def"><b>Définitions</b>
<ul><li>Une <b>espèce chimique</b> est un ensemble d’entités identiques (molécules, atomes ou ions) : l’eau, le dioxygène, le chlorure de sodium…</li>
<li>Un <b>corps pur</b> ne contient qu’une seule espèce chimique (eau distillée).</li>
<li>Un <b>mélange</b> en contient plusieurs. Il est <b>homogène</b> si on ne distingue qu’une seule phase à l’œil nu (eau salée, air, eau du robinet), <b>hétérogène</b> sinon (eau + huile, jus d’orange avec pulpe).</li></ul></div>

<h3>2. Identifier par un changement d’état</h3>
<div class="box prop"><b>Propriété</b>Pendant un changement d’état, la température d’un <b>corps pur</b> reste <b>constante</b> : on observe un <b>palier</b>. Pour un mélange, il n’y a pas de palier. La température du palier caractérise l’espèce (eau : fusion à 0 °C, ébullition à 100 °C sous pression normale).</div>
""" + PALIER + r"""

<h3>3. Identifier par la masse volumique</h3>
<div class="box def"><b>Définition</b>La <b>masse volumique</b> d’une espèce est la masse d’un échantillon divisée par son volume :
$$\rho=\frac{m}{V}$$ Unités courantes : g/mL $=$ g/cm³ $=$ kg/L. Et $1$ g/mL $=1\,000$ kg/m³.</div>
""" + RHO + r"""
<p>Pour mesurer $\rho$ : on pèse un volume connu de liquide (avec une éprouvette ou une fiole jaugée sur une balance tarée), puis on divise.</p>

<h3>4. Identifier par un test chimique</h3>
""" + TESTS + r"""

<h3>5. La chromatographie sur couche mince (CCM)</h3>
<p>On dépose des gouttes des échantillons sur la ligne de dépôt d’une plaque, puis on la place dans un solvant (l’éluant) qui monte par capillarité et entraîne les espèces plus ou moins haut.</p>
""" + CCM1 + r"""
<div class="box retenir"><b>Interpréter un chromatogramme</b>
<ul><li>Deux taches <b>à la même hauteur</b> correspondent à la <b>même espèce</b>.</li>
<li>Un corps pur donne <b>une seule</b> tache ; un mélange en donne en général plusieurs.</li>
<li>Ici : M contient l’espèce A, l’espèce B et une troisième espèce inconnue. Il ne contient pas C.</li></ul></div>

<h3>6. Composition d’un mélange</h3>
<div class="box def"><b>Composition en masse</b>Le pourcentage en masse d’une espèce dans un mélange est $$\frac{m_{\text{espèce}}}{m_{\text{mélange}}}\times100$$</div>
<div class="box retenir"><b>L’air</b>C’est un mélange homogène de gaz. En volume : environ <b>78 % de diazote</b> $\mathrm{N_2}$, <b>21 % de dioxygène</b> $\mathrm{O_2}$ et 1 % d’autres gaz (argon, dioxyde de carbone…). Sa masse volumique vaut environ <b>1,2 g/L</b>.</div>
""",
pieges=[
 r"L’eau du robinet n’est pas un corps pur : elle contient des ions dissous (c’est un mélange homogène).",
 r"Homogène ne veut pas dire « pur » : l’eau salée est homogène, mais c’est un mélange.",
 r"Attention aux unités de $\rho$ : $1$ g/mL $=1\,000$ g/L $=1\,000$ kg/m³.",
 r"Une seule mesure (par exemple $\rho$) ne suffit pas toujours à identifier une espèce : deux espèces peuvent avoir presque la même masse volumique. On confirme avec une deuxième propriété.",
 r"Dans une CCM, on compare les <b>hauteurs</b> des taches, pas leur taille.",
],
methodes=[
dict(t="Identifier une espèce avec sa masse volumique", html=r"""
<div class="step"><span>1</span><div>Écris la formule : $\rho=\dfrac mV$.</div></div>
<div class="step"><span>2</span><div>Vérifie les unités (masse en g, volume en mL pour obtenir des g/mL) et calcule.</div></div>
<div class="step"><span>3</span><div>Compare au tableau de données et conclus par une phrase.</div></div>
<div class="box ex"><b>Exemple</b>Un liquide incolore de volume $V=50{,}0$ mL a une masse $m=39{,}5$ g. $\rho=\dfrac{39{,}5}{50{,}0}=0{,}790$ g/mL. D’après le tableau, il s’agit probablement d’éthanol.</div>
"""),
dict(t="Exploiter une courbe de changement d’état", html=r"""
<div class="step"><span>1</span><div>Cherche un <b>palier</b> (partie horizontale) : s’il y en a un, c’est un corps pur.</div></div>
<div class="step"><span>2</span><div>Lis la température du palier sur l’axe vertical : c’est la température de changement d’état.</div></div>
<div class="step"><span>3</span><div>Compare à des valeurs de référence pour identifier l’espèce.</div></div>
""" + FUSION + r"""
<p>Ici : palier à 80 °C entre 4 et 10 min. X est un corps pur qui fond à 80 °C (c’est la température de fusion du naphtalène).</p>
"""),
dict(t="Interpréter une CCM", html=r"""
<div class="step"><span>1</span><div>Compte les taches de l’échantillon à analyser : nombre minimal d’espèces qu’il contient.</div></div>
<div class="step"><span>2</span><div>Pour chaque tache, cherche une référence dont la tache est <b>à la même hauteur</b>.</div></div>
<div class="step"><span>3</span><div>Conclus : « l’échantillon contient A et B, mais pas C ».</div></div>
"""),
dict(t="Calculer avec la composition de l’air", html=r"""
<div class="box ex"><b>Exemple</b>Une salle mesure $8$ m × $7$ m × $3$ m, soit $V=168$ m³ $=168\,000$ L.
<ul><li>Volume de dioxygène : $0{,}21\times168=35{,}3$ m³ environ.</li>
<li>Masse d’air : $m=\rho\times V=1{,}2\times168\,000=201\,600$ g, soit environ $200$ kg !</li></ul></div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"L’eau du robinet est :",opts=["un mélange homogène","un corps pur","un mélange hétérogène"],a=0,sol=r"Elle contient de l’eau et des ions dissous (calcium, magnésium…) : c’est un mélange, et on ne distingue qu’une seule phase."),
dict(lvl=1,type="qcm",q=r"Quel test met en évidence le dioxyde de carbone ?",opts=["L’eau de chaux se trouble","Le sulfate de cuivre anhydre devient bleu","Une bûchette incandescente se rallume","Une petite détonation se produit"],a=0,sol=r"Eau de chaux troublée : $\mathrm{CO_2}$. Sulfate de cuivre bleu : eau. Bûchette rallumée : $\mathrm{O_2}$. Détonation : $\mathrm{H_2}$."),
dict(lvl=1,type="qcm",q=r"On verse un liquide sur du sulfate de cuivre anhydre, qui devient bleu. On peut affirmer que le liquide :",opts=["contient de l’eau","est de l’eau pure","ne contient pas d’eau","contient du dioxygène"],a=0,sol=r"Le test montre la présence d’eau, mais pas que c’est de l’eau pure (de l’eau salée donne le même résultat)."),
dict(lvl=1,type="num",q=r"Un liquide a une masse $m=39{,}5$ g pour un volume $V=50{,}0$ mL. Calcule sa masse volumique.",a=0.79,unit="g/mL",sol=r"$\rho=\dfrac mV=\dfrac{39{,}5}{50{,}0}=0{,}790$ g/mL."),
dict(lvl=2,type="qcm",q=r"Un liquide a une masse de $63{,}0$ g pour $50{,}0$ mL. De quoi s’agit-il ?"+RHO,opts=["de glycérol","d’eau","d’éthanol","d’huile d’olive"],a=0,sol=r"$\rho=\dfrac{63{,}0}{50{,}0}=1{,}26$ g/mL : c’est la valeur du glycérol."),
dict(lvl=2,type="num",q=r"Quelle est la masse de $2{,}0$ L d’air ? (masse volumique de l’air : $1{,}2$ g/L)",a=2.4,unit="g",sol=r"$m=\rho\times V=1{,}2\times2{,}0=2{,}4$ g."),
dict(lvl=2,type="num",q=r"La masse volumique du fer est $7{,}9$ g/cm³. Exprime-la en kg/m³.",a=7900,unit="kg/m³",hint=r"$1$ m³ $=1\,000\,000$ cm³ et $1$ kg $=1\,000$ g.",sol=r"$7{,}9$ g/cm³ $=7{,}9\times\dfrac{10^{-3}\text{ kg}}{10^{-6}\text{ m}^3}=7{,}9\times10^3$ kg/m³ $=7\,900$ kg/m³."),
dict(lvl=2,type="qcm",q=r"Laquelle de ces deux courbes de refroidissement correspond à un corps pur ?"+PALIER,opts=["la courbe « eau pure », car elle présente un palier","la courbe « eau salée », car elle descend plus bas","les deux"],a=0,sol=r"Seul un corps pur présente un palier (température constante) pendant le changement d’état. L’eau salée, mélange, n’en a pas."),
dict(lvl=2,type="qcm",q=r"D’après ce chromatogramme, quelles espèces l’échantillon M contient-il ?"+CCM1,opts=["A et B (et une autre espèce)","A, B et C","seulement C","on ne peut rien dire"],a=0,sol=r"Les taches de M sont à la hauteur de celles de A et de B ; la troisième tache ne correspond à aucune référence. Aucune tache de M n’est à la hauteur de C."),
dict(lvl=2,type="num",q=r"Un sirop de $500$ g contient $150$ g de sucre. Quel est le pourcentage en masse de sucre ?",a=30,unit="%",sol=r"$\dfrac{150}{500}\times100=30\,\%$."),
dict(lvl=3,type="num",q=r"Quel volume de dioxygène contient une pièce de $50$ m³ d’air ?",a=10.5,unit="m³",sol=r"L’air contient environ $21\,\%$ de dioxygène en volume : $0{,}21\times50=10{,}5$ m³."),
dict(lvl=3,type="num",q=r"Une salle de classe mesure $8$ m × $7$ m × $3$ m. Quelle masse d’air contient-elle (en kg) ? ($\rho_{air}=1{,}2$ g/L)",a=201.6,tol=1,unit="kg",hint=r"Calcule le volume en m³, puis en L ($1$ m³ $=1\,000$ L).",sol=r"$V=168$ m³ $=168\,000$ L ; $m=1{,}2\times168\,000=201\,600$ g, soit environ $202$ kg."),
dict(lvl=3,type="open",q=r"Propose un protocole pour vérifier qu’un liquide incolore est de l’eau pure.",sol=r"1) Test au sulfate de cuivre anhydre : il bleuit s’il y a de l’eau. 2) Mesure d’une propriété caractéristique : on chauffe le liquide et on suit sa température ; un <b>palier à 100 °C</b> pendant l’ébullition montre que c’est un corps pur, l’eau. (On peut aussi vérifier que $\rho=1{,}00$ g/mL.)"),
],
bilan=dict(titre="Devoir bilan — Corps purs, mélanges et identification",duree=55,calc=True,exos=[
dict(intro=r"<p>On dispose d’un liquide incolore inconnu. Un volume $V=30{,}0$ mL a une masse $m=23{,}7$ g.</p>"+RHO,qs=[
 dict(q=r"Calcule la masse volumique du liquide.",pts=2,sol=r"$\rho=\dfrac mV=\dfrac{23{,}7}{30{,}0}=0{,}790$ g/mL."),
 dict(q=r"Quel liquide du tableau peut-il être ?",pts=1.5,sol=r"L’éthanol ($0{,}79$ g/mL)."),
 dict(q=r"On verse quelques gouttes du liquide sur du sulfate de cuivre anhydre : il reste blanc. Que peut-on conclure ?",pts=1.5,sol=r"Le liquide ne contient pas d’eau."),
 dict(q=r"La masse volumique suffit-elle à identifier le liquide avec certitude ? Que proposer ?",pts=1,sol=r"Non : d’autres espèces ont une masse volumique proche (l’acétone, par exemple). On mesure une autre propriété, comme la température d’ébullition (78 °C pour l’éthanol)."),
]),
dict(intro=r"<p>On chauffe un solide X et on relève sa température.</p>"+FUSION+r"<table><tr><th>Espèce</th><th>Température de fusion</th></tr><tr><td>acide stéarique</td><td>69 °C</td></tr><tr><td>naphtalène</td><td>80 °C</td></tr><tr><td>acide benzoïque</td><td>122 °C</td></tr></table>",qs=[
 dict(q=r"X est-il un corps pur ou un mélange ? Justifie.",pts=1.5,sol=r"La courbe présente un palier : la température reste constante pendant la fusion. X est un corps pur."),
 dict(q=r"Lis la température de fusion de X et la durée de la fusion.",pts=1.5,sol=r"Palier à 80 °C, de 4 min à 10 min : la fusion dure 6 min."),
 dict(q=r"Identifie X.",pts=2,sol=r"Température de fusion 80 °C : c’est le naphtalène."),
 dict(q=r"Décris l’allure qu’aurait la courbe pour un mélange (cire de bougie, par exemple).",pts=2,sol=r"Pas de palier : la température continue d’augmenter pendant toute la fusion, qui se fait sur un intervalle de températures."),
]),
dict(intro=r"<p>CCM d’une huile essentielle M et de trois espèces de référence A, B, C.</p>"+CCM1,qs=[
 dict(q=r"Combien d’espèces M contient-elle au minimum ? Lesquelles sont identifiées ?",pts=2,sol=r"Trois taches : au moins 3 espèces. Deux sont identifiées : A et B (mêmes hauteurs)."),
 dict(q=r"M contient-elle l’espèce C ? Justifie.",pts=1.5,sol=r"Non : aucune tache de M n’est à la hauteur de celle de C."),
 dict(q=r"Calcule le volume de dioxygène et la masse d’air contenus dans une bouteille de $2{,}0$ L d’air.",pts=2,sol=r"$V(\mathrm{O_2})=0{,}21\times2{,}0=0{,}42$ L. $m=1{,}2\times2{,}0=2{,}4$ g."),
 dict(q=r"Un bijou de $8{,}0$ g contient $6{,}0$ g d’or. Pourcentage en masse d’or ?",pts=1.5,sol=r"$\dfrac{6{,}0}{8{,}0}\times100=75\,\%$ (c’est de l’or 18 carats)."),
]),
]),
)
