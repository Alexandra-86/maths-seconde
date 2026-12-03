DATA = r"""<table class="stack"><tr><th>Atome</th><th>H</th><th>C</th><th>N</th><th>O</th><th>Na</th><th>Cl</th></tr>
<tr><td>Masse (kg)</td><td>$1{,}67\times10^{-27}$</td><td>$1{,}99\times10^{-26}$</td><td>$2{,}33\times10^{-26}$</td><td>$2{,}66\times10^{-26}$</td><td>$3{,}82\times10^{-26}$</td><td>$5{,}89\times10^{-26}$</td></tr></table>
<p style="font-size:14.5px;color:var(--mut)">Constante d’Avogadro : $N_A=6{,}02\times10^{23}$ mol$^{-1}$.</p>"""

CH = dict(
id="pcmole", part="matiere",
title="La quantité de matière : la mole",
sub="Compter les entités · constante d’Avogadro · masse d’une entité · nombre d’entités dans un échantillon",
objectifs=[
 "Définir la mole comme un « paquet » de $6{,}02\\times10^{23}$ entités (constante d’Avogadro).",
 "Calculer une quantité de matière $n=\\frac{N}{N_A}$ et un nombre d’entités $N=n\\times N_A$.",
 "Calculer la masse d’une entité à partir de sa formule brute et des masses des atomes.",
 "Déterminer le nombre d’entités et la quantité de matière contenus dans un échantillon de masse donnée.",
 "Manipuler les puissances de 10 et l’écriture scientifique ; garder les unités cohérentes (kg).",
],
fiche=r"""
<h3>1. Pourquoi une nouvelle unité ?</h3>
<p>Les entités chimiques (atomes, molécules, ions) sont minuscules : un verre d’eau contient environ $7\times10^{24}$ molécules ! Pour éviter ces nombres gigantesques, les chimistes les comptent par « paquets ».</p>
<div class="box def"><b>Définition</b>Une <b>mole</b> (symbole mol) est un paquet de $6{,}02\times10^{23}$ entités identiques. Ce nombre est la <b>constante d’Avogadro</b> : $N_A=6{,}02\times10^{23}$ mol$^{-1}$.<br>La <b>quantité de matière</b> $n$ d’une espèce est le nombre de moles d’entités qu’elle contient.</div>
<div class="box retenir"><b>Relation fondamentale</b>$$n=\frac{N}{N_A}\qquad\Longleftrightarrow\qquad N=n\times N_A$$ $N$ : nombre d’entités (sans unité) ; $n$ en mol ; $N_A$ en mol$^{-1}$.</div>
<p>Comme pour une douzaine d’œufs (12 œufs) : 2 douzaines = 24 œufs. Ici, 2 moles $=2\times6{,}02\times10^{23}=1{,}20\times10^{24}$ entités.</p>

<h3>2. Masse d’une entité</h3>
<p>On additionne les masses des atomes qui la composent, en lisant la <b>formule brute</b> (les indices donnent le nombre d’atomes de chaque élément).</p>
""" + DATA + r"""
<div class="box ex"><b>Exemple : la molécule d’eau $\mathrm{H_2O}$</b>
$m(\mathrm{H_2O})=2\times m(\mathrm H)+m(\mathrm O)=2\times1{,}67\times10^{-27}+2{,}66\times10^{-26}=2{,}99\times10^{-26}$ kg.</div>

<h3>3. Nombre d’entités et quantité de matière dans un échantillon</h3>
<div class="box retenir"><b>Méthode en deux étapes</b>
$$N=\frac{m_{\text{échantillon}}}{m_{\text{entité}}}\qquad\text{puis}\qquad n=\frac{N}{N_A}$$ Les deux masses doivent être dans la <b>même unité</b> (en général le kg).</div>
<div class="box ex"><b>Exemple : un verre de 200 g d’eau</b>
$N=\dfrac{0{,}200}{2{,}99\times10^{-26}}=6{,}69\times10^{24}$ molécules, puis $n=\dfrac{6{,}69\times10^{24}}{6{,}02\times10^{23}}=11{,}1$ mol.</div>
<p class="hand" style="font-size:21px;color:var(--red)">Pour aller plus loin (en Première) : on utilisera la masse molaire $M$, masse d’une mole, avec $n=\frac mM$.</p>
""",
pieges=[
 r"Convertis la masse de l’échantillon en <b>kg</b> si la masse de l’entité est en kg : $200$ g $=0{,}200$ kg.",
 r"Dans $\mathrm{H_2O}$, il y a <b>2</b> atomes d’hydrogène : on multiplie $m(\mathrm H)$ par 2.",
 r"Une mole d’eau et une mole de sucre contiennent le <b>même nombre</b> de molécules, mais n’ont pas la même masse.",
 r"Calculatrice : tape $6{,}02\times10^{23}$ avec la touche « $\times10^x$ » (ou EE / EXP), pas avec « $\times10$ puis $\wedge23$ » sans parenthèses.",
],
methodes=[
dict(t="Passer du nombre d’entités à la quantité de matière", html=r"""
<div class="box ex"><b>Exemples</b>
<ul><li>$N=1{,}204\times10^{24}$ molécules : $n=\dfrac{1{,}204\times10^{24}}{6{,}02\times10^{23}}=2{,}00$ mol.</li>
<li>$n=0{,}50$ mol d’atomes : $N=0{,}50\times6{,}02\times10^{23}=3{,}01\times10^{23}$ atomes.</li></ul></div>
"""),
dict(t="Calculer la masse d’une entité", html=r"""
<div class="step"><span>1</span><div>Lis la formule brute : $\mathrm{CO_2}$ contient 1 C et 2 O.</div></div>
<div class="step"><span>2</span><div>Additionne : $m(\mathrm{CO_2})=1{,}99\times10^{-26}+2\times2{,}66\times10^{-26}=7{,}31\times10^{-26}$ kg.</div></div>
"""),
dict(t="Trouver la quantité de matière dans un échantillon", html=r"""
<div class="step"><span>1</span><div>Calcule la masse d’une entité.</div></div>
<div class="step"><span>2</span><div>Convertis la masse de l’échantillon en kg et calcule $N=\dfrac{m}{m_{\text{entité}}}$.</div></div>
<div class="step"><span>3</span><div>Calcule $n=\dfrac{N}{N_A}$ et conclus avec l’unité.</div></div>
<div class="box ex"><b>Exemple : un morceau de sucre de 6,0 g</b> (saccharose $\mathrm{C_{12}H_{22}O_{11}}$, $m_{\text{entité}}=5{,}68\times10^{-25}$ kg)<br>
$N=\dfrac{6{,}0\times10^{-3}}{5{,}68\times10^{-25}}=1{,}06\times10^{22}$ molécules ; $n=\dfrac{1{,}06\times10^{22}}{6{,}02\times10^{23}}=1{,}8\times10^{-2}$ mol.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Une mole d’entités contient :",opts=[r"$6{,}02\times10^{23}$ entités",r"$6{,}02\times10^{-23}$ entités",r"$1$ entité",r"$1\,000$ entités"],a=0,sol=r"C’est la définition : $N_A=6{,}02\times10^{23}$ entités par mole."),
dict(lvl=1,type="num",q=r"Un échantillon contient $N=1{,}204\times10^{24}$ molécules. Quantité de matière ?",a=2,unit="mol",sol=r"$n=\dfrac{N}{N_A}=\dfrac{1{,}204\times10^{24}}{6{,}02\times10^{23}}=2{,}00$ mol."),
dict(lvl=1,type="qcm",q=r"Combien d’atomes y a-t-il dans $0{,}50$ mol de fer ?",opts=[r"$3{,}01\times10^{23}$",r"$1{,}20\times10^{24}$",r"$6{,}02\times10^{23}$",r"$0{,}50$"],a=0,sol=r"$N=n\times N_A=0{,}50\times6{,}02\times10^{23}=3{,}01\times10^{23}$."),
dict(lvl=1,type="qcm",q=r"Masse d’une molécule d’eau $\mathrm{H_2O}$ ?"+DATA,opts=[r"$2{,}99\times10^{-26}$ kg",r"$2{,}83\times10^{-26}$ kg",r"$5{,}49\times10^{-26}$ kg",r"$3{,}0\times10^{-27}$ kg"],a=0,sol=r"$2\times1{,}67\times10^{-27}+2{,}66\times10^{-26}=0{,}334\times10^{-26}+2{,}66\times10^{-26}=2{,}99\times10^{-26}$ kg."),
dict(lvl=2,type="qcm",q=r"Masse d’une molécule de dioxyde de carbone $\mathrm{CO_2}$ ?"+DATA,opts=[r"$7{,}31\times10^{-26}$ kg",r"$4{,}65\times10^{-26}$ kg",r"$9{,}97\times10^{-26}$ kg",r"$5{,}31\times10^{-26}$ kg"],a=0,sol=r"$1{,}99\times10^{-26}+2\times2{,}66\times10^{-26}=7{,}31\times10^{-26}$ kg."),
dict(lvl=2,type="qcm",q=r"Combien de molécules contiennent $18$ g d’eau ? (masse d’une molécule : $2{,}99\times10^{-26}$ kg)",opts=[r"$6{,}02\times10^{23}$",r"$6{,}02\times10^{26}$",r"$5{,}4\times10^{-25}$",r"$1{,}8\times10^{22}$"],a=0,hint=r"Convertis 18 g en kg.",sol=r"$N=\dfrac{18\times10^{-3}}{2{,}99\times10^{-26}}=6{,}02\times10^{23}$ : c’est une mole !"),
dict(lvl=2,type="num",q=r"Quelle quantité de matière d’eau y a-t-il dans $18$ g d’eau ?",a=1,tol=0.02,unit="mol",sol=r"$N=6{,}02\times10^{23}$ molécules (exercice précédent), donc $n=1{,}0$ mol."),
dict(lvl=2,type="num",q=r"Quelle quantité de matière d’eau y a-t-il dans un verre de $200$ g d’eau ? (masse d’une molécule : $2{,}99\times10^{-26}$ kg)",a=11.1,tol=0.1,unit="mol",sol=r"$N=\dfrac{0{,}200}{2{,}99\times10^{-26}}=6{,}69\times10^{24}$ ; $n=\dfrac{6{,}69\times10^{24}}{6{,}02\times10^{23}}=11{,}1$ mol."),
dict(lvl=2,type="qcm",q=r"Qu’est-ce qui contient le plus de molécules : 1 mol d’eau ou 1 mol de sucre ?",opts=["autant l’un que l’autre","1 mol de sucre","1 mol d’eau","on ne peut pas savoir"],a=0,sol=r"Une mole contient toujours $6{,}02\times10^{23}$ entités, quelle que soit l’espèce."),
dict(lvl=3,type="num",q=r"Quelle quantité de matière de saccharose contient un morceau de sucre de $6{,}0$ g ? (masse d’une molécule : $5{,}68\times10^{-25}$ kg ; réponse en mol)",a=0.0175,tol=0.0006,unit="mol",sol=r"$N=\dfrac{6{,}0\times10^{-3}}{5{,}68\times10^{-25}}=1{,}06\times10^{22}$ ; $n=\dfrac{1{,}06\times10^{22}}{6{,}02\times10^{23}}=0{,}0175$ mol."),
dict(lvl=3,type="qcm",q=r"Quelle est la masse d’une mole d’atomes de carbone ? ($m(\mathrm C)=1{,}99\times10^{-26}$ kg)",opts=[r"$12{,}0$ g",r"$1{,}99$ g",r"$6{,}02$ g",r"$1{,}2$ kg"],a=0,sol=r"$m=N_A\times m(\mathrm C)=6{,}02\times10^{23}\times1{,}99\times10^{-26}=1{,}20\times10^{-2}$ kg $=12{,}0$ g."),
dict(lvl=3,type="open",q=r"Compare les quantités de matière contenues dans $10$ g d’eau et dans $10$ g de saccharose. Explique la différence. (masses des molécules : $2{,}99\times10^{-26}$ kg et $5{,}68\times10^{-25}$ kg)",sol=r"Eau : $n=\dfrac{10\times10^{-3}}{2{,}99\times10^{-26}\times6{,}02\times10^{23}}\approx0{,}56$ mol. Saccharose : $\approx0{,}029$ mol. Pour une même masse, il y a environ 19 fois plus de molécules d’eau, car une molécule d’eau est environ 19 fois plus légère."),
],
bilan=dict(titre="Devoir bilan — La quantité de matière",duree=50,calc=True,exos=[
dict(intro=DATA+r"<p>On étudie le méthane $\mathrm{CH_4}$, principal constituant du gaz naturel.</p>",qs=[
 dict(q=r"Calcule la masse d’une molécule de méthane.",pts=2,sol=r"$m=1{,}99\times10^{-26}+4\times1{,}67\times10^{-27}=2{,}66\times10^{-26}$ kg."),
 dict(q=r"Combien de molécules contient $1{,}0$ kg de méthane ?",pts=2,sol=r"$N=\dfrac{1{,}0}{2{,}66\times10^{-26}}=3{,}76\times10^{25}$ molécules."),
 dict(q=r"Déduis-en la quantité de matière de méthane.",pts=2,sol=r"$n=\dfrac{3{,}76\times10^{25}}{6{,}02\times10^{23}}=62{,}5$ mol."),
 dict(q=r"Combien de molécules y a-t-il dans $2{,}0$ mol de méthane ?",pts=1,sol=r"$N=2{,}0\times6{,}02\times10^{23}=1{,}2\times10^{24}$."),
]),
dict(intro=r"<p>Une pincée de sel (chlorure de sodium $\mathrm{NaCl}$) a une masse de $0{,}50$ g.</p>",qs=[
 dict(q=r"Calcule la masse d’une entité $\mathrm{NaCl}$.",pts=2,sol=r"$m=3{,}82\times10^{-26}+5{,}89\times10^{-26}=9{,}71\times10^{-26}$ kg."),
 dict(q=r"Combien d’entités $\mathrm{NaCl}$ contient la pincée ?",pts=2,sol=r"$N=\dfrac{0{,}50\times10^{-3}}{9{,}71\times10^{-26}}=5{,}1\times10^{21}$."),
 dict(q=r"Quelle quantité de matière de chlorure de sodium cela représente-t-il ?",pts=2,sol=r"$n=\dfrac{5{,}1\times10^{21}}{6{,}02\times10^{23}}=8{,}6\times10^{-3}$ mol."),
]),
dict(intro=r"<p>On sucre un verre de $250$ g d’eau avec deux morceaux de sucre ($12$ g de saccharose au total). Masses des molécules : eau $2{,}99\times10^{-26}$ kg ; saccharose $5{,}68\times10^{-25}$ kg.</p>",qs=[
 dict(q=r"Calcule la quantité de matière d’eau.",pts=2,sol=r"$N=\dfrac{0{,}250}{2{,}99\times10^{-26}}=8{,}36\times10^{24}$ ; $n=13{,}9$ mol."),
 dict(q=r"Calcule la quantité de matière de saccharose.",pts=2,sol=r"$N=\dfrac{12\times10^{-3}}{5{,}68\times10^{-25}}=2{,}11\times10^{22}$ ; $n=3{,}5\times10^{-2}$ mol."),
 dict(q=r"Combien y a-t-il de molécules d’eau pour une molécule de sucre ?",pts=1.5,sol=r"$\dfrac{13{,}9}{0{,}035}\approx400$ molécules d’eau pour une molécule de sucre."),
 dict(q=r"Pourquoi les chimistes comptent-ils les entités en moles ?",pts=1.5,sol=r"Les nombres d’entités sont gigantesques ($10^{22}$ à $10^{25}$) ; en moles, on manipule des nombres simples (13,9 mol, 0,035 mol)."),
]),
]),
)
