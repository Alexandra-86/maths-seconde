PART = r"""<table class="stack"><tr><th>Particule</th><th>Écriture</th><th>$A$</th><th>$Z$</th></tr>
<tr><td>neutron</td><td>${}^{1}_{0}\mathrm{n}$</td><td>1</td><td>0</td></tr>
<tr><td>proton</td><td>${}^{1}_{1}\mathrm{p}$ (ou ${}^{1}_{1}\mathrm{H}$)</td><td>1</td><td>1</td></tr>
<tr><td>électron</td><td>${}^{0}_{-1}\mathrm{e}$</td><td>0</td><td>−1</td></tr>
<tr><td>positon</td><td>${}^{0}_{1}\mathrm{e}$</td><td>0</td><td>1</td></tr>
<tr><td>noyau d’hélium</td><td>${}^{4}_{2}\mathrm{He}$</td><td>4</td><td>2</td></tr></table>"""
TYPES = r"""<table class="stack"><tr><th>Transformation</th><th>Ce qui change</th><th>Exemple</th></tr>
<tr><td>physique</td><td>l’état ou le mélange ; les espèces restent les mêmes</td><td>$\ce{H2O(s) -> H2O(l)}$</td></tr>
<tr><td>chimique</td><td>les espèces (nouvelles molécules) ; les éléments sont conservés</td><td>$\ce{C + O2 -> CO2}$</td></tr>
<tr><td>nucléaire</td><td>les noyaux, donc les éléments chimiques</td><td>${}^{14}_{6}\mathrm{C}\to{}^{14}_{7}\mathrm{N}+{}^{0}_{-1}\mathrm{e}$</td></tr></table>"""

CH = dict(
id="pcnucleaire", part="matiere",
title="Transformations nucléaires",
sub="Isotopes · équation d’une réaction nucléaire · conservation de A et Z · fission, fusion · Soleil et centrales",
objectifs=[
 "Identifier des isotopes.",
 "Écrire l’équation d’une réaction nucléaire en utilisant la conservation du nombre de nucléons $A$ et du nombre de charge $Z$.",
 "Distinguer fission et fusion ; relier l’énergie du Soleil et celle d’une centrale nucléaire à des réactions nucléaires.",
 "Comparer les ordres de grandeur des énergies mises en jeu (nucléaire, chimique).",
 "Identifier la nature physique, chimique ou nucléaire d’une transformation à partir de sa description ou de son équation.",
],
fiche=r"""
<h3>1. Rappel : isotopes</h3>
<p>Des isotopes ont le même numéro atomique $Z$ (même élément) mais des nombres de masse $A$ différents. Exemples : l’hydrogène ${}^{1}_{1}\mathrm{H}$, le deutérium ${}^{2}_{1}\mathrm{H}$ et le tritium ${}^{3}_{1}\mathrm{H}$ ; l’uranium ${}^{235}_{92}\mathrm{U}$ et ${}^{238}_{92}\mathrm{U}$.</p>

<h3>2. Réaction nucléaire</h3>
<div class="box def"><b>Définition</b>Dans une <b>réaction nucléaire</b>, ce sont les <b>noyaux</b> qui se transforment : un élément chimique peut donc en devenir un autre (contrairement à une réaction chimique).</div>
<div class="box retenir"><b>Lois de conservation</b>Au cours d’une réaction nucléaire, il y a conservation :
<ul><li>du <b>nombre total de nucléons</b> (somme des $A$) ;</li><li>du <b>nombre total de charge</b> (somme des $Z$).</li></ul></div>
""" + PART + r"""
<div class="box ex"><b>Exemple : une fission de l’uranium 235</b>
$${}^{235}_{92}\mathrm{U}+{}^{1}_{0}\mathrm{n}\longrightarrow{}^{141}_{56}\mathrm{Ba}+{}^{92}_{36}\mathrm{Kr}+3\,{}^{1}_{0}\mathrm{n}$$
Nucléons : $235+1=141+92+3\times1=236$. Charge : $92+0=56+36+0=92$.</div>

<h3>3. Fission et fusion</h3>
<div class="box def"><b>Définitions</b>
<ul><li><b>Fission</b> : un noyau lourd (uranium 235), frappé par un neutron, se casse en deux noyaux plus légers en libérant des neutrons et beaucoup d’énergie. Les neutrons libérés peuvent provoquer d’autres fissions : c’est une <b>réaction en chaîne</b>, contrôlée dans les <b>centrales nucléaires</b>.</li>
<li><b>Fusion</b> : deux noyaux légers s’unissent pour former un noyau plus lourd. Il faut des températures de plusieurs millions de degrés : c’est ce qui se passe dans le <b>Soleil</b> et les étoiles, où l’hydrogène se transforme en hélium.</li></ul></div>
<div class="box ex"><b>Fusion du deutérium et du tritium</b>$${}^{2}_{1}\mathrm{H}+{}^{3}_{1}\mathrm{H}\longrightarrow{}^{4}_{2}\mathrm{He}+{}^{1}_{0}\mathrm{n}$$</div>

<h3>4. L’énergie nucléaire</h3>
<div class="box retenir"><b>Ordre de grandeur</b>Les réactions nucléaires libèrent environ <b>un million de fois plus</b> d’énergie que les réactions chimiques, pour une même masse. La fission de 1 g d’uranium 235 libère environ $8\times10^{10}$ J, autant que la combustion de près de 2 tonnes de pétrole.</div>

<h3>5. Physique, chimique ou nucléaire ?</h3>
""" + TYPES,
pieges=[
 r"Dans l’équation d’une réaction nucléaire, on vérifie <b>deux</b> conservations : celle des $A$ (en haut) et celle des $Z$ (en bas).",
 r"N’oublie pas de multiplier par le coefficient : $3\,{}^{1}_{0}\mathrm{n}$ compte pour 3 nucléons.",
 r"Fission : un noyau lourd se <b>casse</b>. Fusion : des noyaux légers s’<b>assemblent</b>. Ne pas confondre avec la fusion de la glace (changement d’état) !",
 r"Une réaction chimique conserve les éléments ; une réaction nucléaire, non.",
],
methodes=[
dict(t="Compléter une équation nucléaire", html=r"""
<div class="step"><span>1</span><div>Écris l’égalité des nombres de nucléons : somme des $A$ à gauche = somme des $A$ à droite.</div></div>
<div class="step"><span>2</span><div>Écris l’égalité des nombres de charge : somme des $Z$ à gauche = somme des $Z$ à droite.</div></div>
<div class="step"><span>3</span><div>Trouve l’élément grâce à $Z$ (tableau périodique) ou la particule grâce à $(A\,;Z)$.</div></div>
<div class="box ex"><b>Exemple</b>${}^{226}_{88}\mathrm{Ra}\longrightarrow{}^{A}_{Z}\mathrm{X}+{}^{4}_{2}\mathrm{He}$. $226=A+4$ donc $A=222$ ; $88=Z+2$ donc $Z=86$ : c’est le radon ${}^{222}_{86}\mathrm{Rn}$.</div>
"""),
dict(t="Reconnaître fission ou fusion", html=r"""
<p>À gauche, un noyau lourd (souvent avec un neutron) et à droite deux noyaux moyens : <b>fission</b>. À gauche deux noyaux légers et à droite un noyau plus lourd : <b>fusion</b>.</p>
"""),
dict(t="Identifier la nature d’une transformation", html=r"""
<div class="step"><span>1</span><div>Les formules sont les mêmes des deux côtés (seul l’état change, ou dissolution) : <b>physique</b>.</div></div>
<div class="step"><span>2</span><div>Les espèces changent mais on retrouve les mêmes éléments (mêmes symboles) : <b>chimique</b>.</div></div>
<div class="step"><span>3</span><div>Les éléments changent (symboles différents, notations ${}^{A}_{Z}\mathrm X$) : <b>nucléaire</b>.</div></div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Au cours d’une réaction nucléaire, il y a conservation :",opts=["du nombre de nucléons et du nombre de charge","des éléments chimiques","des noyaux","de la masse de chaque élément"],a=0,sol=r"Les sommes des $A$ et des $Z$ sont les mêmes de chaque côté ; les éléments, eux, peuvent changer."),
dict(lvl=1,type="qcm",q=r"Une réaction de fusion nucléaire, c’est :",opts=["deux noyaux légers qui s’unissent","un noyau lourd qui se casse","un solide qui devient liquide","un atome qui perd un électron"],a=0,sol=r"Fusion : noyaux légers → noyau plus lourd."),
dict(lvl=1,type="qcm",q=r"L’énergie du Soleil provient :",opts=["de la fusion de noyaux d’hydrogène","de la fission de l’uranium","de la combustion de gaz","de réactions chimiques"],a=0,sol=r"Dans le cœur du Soleil, l’hydrogène fusionne pour former de l’hélium."),
dict(lvl=1,type="qcm",q=r"Dans une centrale nucléaire, l’énergie provient :",opts=["de la fission de l’uranium 235","de la fusion de l’hydrogène","de la combustion du charbon","de la radioactivité du radon"],a=0,sol=r"Les centrales actuelles utilisent la fission de l’uranium 235."),
dict(lvl=2,type="num",q=r"Trouve $Z$ : ${}^{235}_{92}\mathrm{U}+{}^{1}_{0}\mathrm{n}\longrightarrow{}^{141}_{56}\mathrm{Ba}+{}^{92}_{Z}\mathrm{Kr}+3\,{}^{1}_{0}\mathrm{n}$",a=36,sol=r"Conservation de la charge : $92+0=56+Z+0$, donc $Z=36$."),
dict(lvl=2,type="num",q=r"Trouve $A$ : ${}^{226}_{88}\mathrm{Ra}\longrightarrow{}^{A}_{86}\mathrm{Rn}+{}^{4}_{2}\mathrm{He}$",a=222,sol=r"Conservation des nucléons : $226=A+4$, donc $A=222$."),
dict(lvl=2,type="qcm",q=r"Quelle particule X est émise ? ${}^{14}_{6}\mathrm{C}\longrightarrow{}^{14}_{7}\mathrm{N}+\mathrm{X}$",opts=[r"un électron ${}^{0}_{-1}\mathrm{e}$",r"un neutron ${}^{1}_{0}\mathrm{n}$",r"un positon ${}^{0}_{1}\mathrm{e}$",r"un noyau d’hélium ${}^{4}_{2}\mathrm{He}$"],a=0,sol=r"$A$ : $14=14+A_X$ donc $A_X=0$. $Z$ : $6=7+Z_X$ donc $Z_X=-1$ : c’est un électron."),
dict(lvl=2,type="qcm",q=r"La réaction ${}^{2}_{1}\mathrm{H}+{}^{3}_{1}\mathrm{H}\longrightarrow{}^{4}_{2}\mathrm{He}+{}^{1}_{0}\mathrm{n}$ est :",opts=["une fusion","une fission","une réaction chimique","un changement d’état"],a=0,sol=r"Deux noyaux légers forment un noyau plus lourd : fusion."),
dict(lvl=2,type="qcm",q=r"« Le fer rouille à l’air humide » est une transformation :",opts=["chimique","physique","nucléaire"],a=0,sol=r"De nouvelles espèces (la rouille, un oxyde de fer) se forment, mais l’élément fer est conservé."),
dict(lvl=2,type="num",q=r"Combien de neutrons sont libérés ? ${}^{235}_{92}\mathrm{U}+{}^{1}_{0}\mathrm{n}\longrightarrow{}^{94}_{38}\mathrm{Sr}+{}^{140}_{54}\mathrm{Xe}+x\,{}^{1}_{0}\mathrm{n}$",a=2,sol=r"Nucléons : $235+1=94+140+x$, donc $x=2$. (Charge : $92=38+54$ ✓.)"),
dict(lvl=3,type="num",q=r"La fission de 1 g d’uranium 235 libère $8\times10^{10}$ J. La combustion de 1 kg de pétrole libère $4{,}2\times10^7$ J. Quelle masse de pétrole libère autant d’énergie (en kg) ?",a=1905,tol=30,unit="kg",sol=r"$m=\dfrac{8\times10^{10}}{4{,}2\times10^{7}}\approx1\,900$ kg, soit près de 2 tonnes de pétrole pour 1 g d’uranium !"),
dict(lvl=3,type="qcm",q=r"Pourquoi parle-t-on de « réaction en chaîne » pour la fission ?",opts=["les neutrons libérés provoquent de nouvelles fissions","les noyaux s’attachent en chaîne","la réaction s’arrête toute seule","il faut une chaîne de centrales"],a=0,sol=r"Chaque fission libère 2 ou 3 neutrons, qui peuvent casser d’autres noyaux. Dans une centrale, on contrôle ce nombre."),
dict(lvl=3,type="open",q=r"Donne la nature (physique, chimique ou nucléaire) de chaque transformation : a) $\ce{I2(s) -> I2(g)}$ ; b) $\ce{2H2 + O2 -> 2H2O}$ ; c) ${}^{131}_{53}\mathrm{I}\to{}^{131}_{54}\mathrm{Xe}+{}^{0}_{-1}\mathrm{e}$.",sol=r"a) physique (même espèce, changement d’état : sublimation) ; b) chimique (nouvelle espèce, éléments H et O conservés) ; c) nucléaire (l’iode devient du xénon : l’élément change)."),
],
bilan=dict(titre="Devoir bilan — Transformations nucléaires",duree=50,calc=True,exos=[
dict(intro=r"<p>Dans une centrale, une des fissions possibles de l’uranium 235 est : ${}^{235}_{92}\mathrm{U}+{}^{1}_{0}\mathrm{n}\longrightarrow{}^{139}_{54}\mathrm{Xe}+{}^{94}_{Z}\mathrm{Sr}+x\,{}^{1}_{0}\mathrm{n}$</p>",qs=[
 dict(q=r"Donne la composition du noyau d’uranium 235.",pts=1.5,sol=r"92 protons et $235-92=143$ neutrons."),
 dict(q=r"Détermine $Z$ et $x$ en énonçant les lois utilisées.",pts=2,sol=r"Conservation de la charge : $92=54+Z$, donc $Z=38$. Conservation des nucléons : $236=139+94+x$, donc $x=3$."),
 dict(q=r"S’agit-il d’une fission ou d’une fusion ? Justifie.",pts=1.5,sol=r"Fission : un noyau lourd se casse en deux noyaux plus légers."),
 dict(q=r"Explique ce qu’est une réaction en chaîne et pourquoi elle doit être contrôlée dans une centrale.",pts=2,sol=r"Les 3 neutrons libérés peuvent provoquer 3 nouvelles fissions, et ainsi de suite : le nombre de fissions augmenterait très vite. On contrôle le nombre de neutrons (barres de contrôle) pour garder une production d’énergie stable."),
]),
dict(intro=r"<p>Dans le Soleil, le bilan de la fusion de l’hydrogène s’écrit : $4\,{}^{1}_{1}\mathrm{H}\longrightarrow{}^{4}_{2}\mathrm{He}+2\,{}^{0}_{1}\mathrm{e}$</p>",qs=[
 dict(q=r"Vérifie les deux lois de conservation.",pts=2,sol=r"Nucléons : $4\times1=4+2\times0=4$ ✓. Charge : $4\times1=2+2\times1=4$ ✓."),
 dict(q=r"Pourquoi parle-t-on de fusion ? Quelle condition est nécessaire ?",pts=2,sol=r"Des noyaux légers (hydrogène) s’assemblent en un noyau plus lourd (hélium). Il faut une température de plusieurs millions de degrés."),
 dict(q=r"Donne la composition des noyaux des trois isotopes de l’hydrogène : ${}^{1}_{1}\mathrm{H}$, ${}^{2}_{1}\mathrm{H}$, ${}^{3}_{1}\mathrm{H}$.",pts=2,sol=r"Chacun a 1 proton ; ils ont respectivement 0, 1 et 2 neutrons."),
]),
dict(intro=r"<p>On considère quatre transformations : a) $\ce{H2O(s) -> H2O(l)}$ ; b) $\ce{CH4 + 2O2 -> CO2 + 2H2O}$ ; c) ${}^{14}_{6}\mathrm{C}\to{}^{14}_{7}\mathrm{N}+{}^{0}_{-1}\mathrm{e}$ ; d) $\ce{NaCl(s) -> Na+(aq) + Cl-(aq)}$.</p>",qs=[
 dict(q=r"Indique la nature de chaque transformation et justifie.",pts=4,sol=r"a) physique (fusion de l’eau, même espèce) ; b) chimique (nouvelles espèces, éléments conservés) ; c) nucléaire (le carbone devient de l’azote) ; d) physique (dissolution du sel : les ions se dispersent dans l’eau, aucun élément ni ion nouveau). (1 point chacun)"),
 dict(q=r"La fission de 1 kg d’uranium 235 libère $8\times10^{13}$ J ; la combustion de 1 kg de méthane libère $5\times10^{7}$ J. Combien de fois plus d’énergie la fission libère-t-elle ? Commente.",pts=3,sol=r"$\dfrac{8\times10^{13}}{5\times10^{7}}=1{,}6\times10^{6}$ : environ un million de fois plus, ce qui est l’ordre de grandeur habituel entre réactions nucléaires et chimiques."),
]),
]),
)
