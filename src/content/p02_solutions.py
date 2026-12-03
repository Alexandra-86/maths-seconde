ETAL = r"""<div class="g" data-x="-40,230" data-y="984,1090" data-oy="1000" data-gx="25" data-gy="10" data-xl="Cm (g/L)" data-yl="ρ (g/L)" data-d="0,1000;50,1019;100,1038;150,1057;200,1076" data-f="1000+0.38*x|droite d’étalonnage|0|175" data-alt="Courbe d’étalonnage : masse volumique en fonction de la concentration en sucre, droite passant par 1000 g/L pour 0 et 1076 g/L pour 200 g/L"></div>"""
ETAL_T = r"""<table><tr><th>$C_m$ (g/L)</th><td>0</td><td>50</td><td>100</td><td>150</td><td>200</td></tr><tr><th>$\rho$ (g/L)</th><td>1 000</td><td>1 019</td><td>1 038</td><td>1 057</td><td>1 076</td></tr></table>"""
CMRHO = r"""<table class="stack"><tr><th></th><th>Concentration en masse $C_m$</th><th>Masse volumique $\rho$</th></tr>
<tr><td>Formule</td><td>$C_m=\dfrac{m_{\text{soluté}}}{V_{\text{solution}}}$</td><td>$\rho=\dfrac{m_{\text{solution}}}{V_{\text{solution}}}$</td></tr>
<tr><td>Ce qu’on pèse</td><td>seulement le soluté</td><td>toute la solution (soluté + solvant)</td></tr>
<tr><td>Exemple (sérum physiologique)</td><td>9,0 g/L</td><td>environ 1 005 g/L</td></tr></table>"""

CH = dict(
id="pcsolutions", part="matiere",
title="Solutions aqueuses : concentration, dissolution, dilution",
sub="Soluté, solvant · concentration en masse · dissolution · dilution · dosage par étalonnage",
objectifs=[
 "Identifier le soluté et le solvant d’une solution ; savoir ce qu’est une solution saturée (concentration maximale).",
 "Calculer une concentration en masse $C_m=\\frac{m}{V}$ et ne pas la confondre avec une masse volumique.",
 "Décrire le protocole d’une dissolution et choisir la verrerie (balance, fiole jaugée).",
 "Calculer les volumes d’une dilution grâce à la conservation de la masse de soluté ; connaître le protocole (pipette jaugée, fiole jaugée).",
 "Déterminer une concentration par un dosage par étalonnage (échelle de teintes ou courbe d’étalonnage).",
],
fiche=r"""
<h3>1. Vocabulaire</h3>
<div class="box def"><b>Définitions</b>Une <b>solution</b> est obtenue en dissolvant une espèce, le <b>soluté</b> (solide, liquide ou gaz), dans un <b>solvant</b>. Si le solvant est l’eau, la solution est <b>aqueuse</b>. Exemple : dans l’eau sucrée, le sucre est le soluté, l’eau le solvant.</div>

<h3>2. Concentration en masse</h3>
<div class="box def"><b>Définition</b>La <b>concentration en masse</b> d’un soluté est la masse de soluté dissous par litre de solution :
$$C_m=\frac{m_{\text{soluté}}}{V_{\text{solution}}}\qquad\text{en g/L (}m\text{ en g, }V\text{ en L)}$$</div>
""" + CMRHO + r"""
<div class="box prop"><b>Concentration maximale (solubilité)</b>On ne peut pas dissoudre une quantité illimitée de soluté : au-delà d’une concentration maximale, le soluté ne se dissout plus, la solution est <b>saturée</b>. Pour le sel dans l’eau à 20 °C : environ 360 g/L.</div>

<h3>3. Préparer une solution par dissolution</h3>
<div class="step"><span>1</span><div>Calculer la masse à peser : $m=C_m\times V$.</div></div>
<div class="step"><span>2</span><div>Peser le soluté dans une coupelle, sur une <b>balance tarée</b>.</div></div>
<div class="step"><span>3</span><div>L’introduire dans une <b>fiole jaugée</b> de volume $V$ avec un entonnoir, rincer la coupelle et l’entonnoir avec de l’eau distillée au-dessus de la fiole.</div></div>
<div class="step"><span>4</span><div>Remplir aux trois quarts d’eau distillée, boucher et agiter jusqu’à dissolution complète.</div></div>
<div class="step"><span>5</span><div>Compléter jusqu’au <b>trait de jauge</b> (bas du ménisque sur le trait), boucher et agiter pour homogénéiser.</div></div>

<h3>4. Préparer une solution par dilution</h3>
<p>Diluer, c’est ajouter du solvant à une solution (la solution <b>mère</b>) pour obtenir une solution moins concentrée (la solution <b>fille</b>).</p>
<div class="box retenir"><b>La masse de soluté se conserve</b>
$$C_{m,\text{mère}}\times V_{\text{mère}}=C_{m,\text{fille}}\times V_{\text{fille}}$$
Le <b>facteur de dilution</b> est $F=\dfrac{C_{\text{mère}}}{C_{\text{fille}}}=\dfrac{V_{\text{fille}}}{V_{\text{mère}}}$ (il est toujours supérieur à 1).</div>
<p><b>Protocole</b> : prélever $V_{\text{mère}}$ avec une <b>pipette jaugée</b> (munie d’une propipette), le verser dans une <b>fiole jaugée</b> de volume $V_{\text{fille}}$, compléter avec de l’eau distillée jusqu’au trait de jauge, boucher et agiter.</p>

<h3>5. Dosage par étalonnage</h3>
<p>Pour trouver la concentration inconnue d’une solution, on la compare à des solutions <b>étalons</b> de concentrations connues.</p>
<ul><li><b>Échelle de teintes</b> (solution colorée) : on compare la couleur de la solution à celles des étalons. Sa concentration est comprise entre celles des deux étalons qui l’encadrent.</li>
<li><b>Courbe d’étalonnage</b> : on mesure une grandeur (par exemple la masse volumique) pour chaque étalon, on trace la courbe, puis on y reporte la valeur mesurée pour la solution inconnue.</li></ul>
""" + ETAL_T + ETAL + r"""
<p>Un soda a une masse volumique de $1\,040$ g/L : on lit $C_m\approx105$ g/L de sucre.</p>
""",
pieges=[
 r"Dans $C_m=\frac mV$, le volume est celui de la <b>solution</b>, en <b>litres</b> : $250$ mL $=0{,}250$ L.",
 r"Ne pas confondre concentration en masse (masse de soluté par litre de solution) et masse volumique (masse de toute la solution par litre).",
 r"Pour une dilution, on calcule le volume de solution <b>mère</b> à prélever ; on ne « rajoute » pas $V_{\text{fille}}$ d’eau : on complète jusqu’au trait de jauge.",
 r"La verrerie de précision est jaugée : pipette jaugée pour prélever, fiole jaugée pour préparer. Un bécher ou une éprouvette ne sont pas assez précis.",
],
methodes=[
dict(t="Calculer une concentration en masse", html=r"""
<div class="box ex"><b>Exemple</b>On dissout $5{,}0$ g de sucre dans de l’eau pour obtenir $250$ mL de solution. $V=0{,}250$ L, donc $C_m=\dfrac{5{,}0}{0{,}250}=20$ g/L.</div>
"""),
dict(t="Calculer les volumes d’une dilution", html=r"""
<div class="step"><span>1</span><div>Repère les données : $C_{\text{mère}}$, $C_{\text{fille}}$, $V_{\text{fille}}$ (ou $V_{\text{mère}}$).</div></div>
<div class="step"><span>2</span><div>Écris la conservation de la masse de soluté : $C_{\text{mère}}\times V_{\text{mère}}=C_{\text{fille}}\times V_{\text{fille}}$.</div></div>
<div class="step"><span>3</span><div>Isole l’inconnue.</div></div>
<div class="box ex"><b>Exemple</b>On veut $100{,}0$ mL de solution à $2{,}0$ g/L à partir d’une solution mère à $10$ g/L.
$V_{\text{mère}}=\dfrac{C_{\text{fille}}\times V_{\text{fille}}}{C_{\text{mère}}}=\dfrac{2{,}0\times100{,}0}{10}=20{,}0$ mL. On prélève $20{,}0$ mL avec une pipette jaugée et on complète à $100{,}0$ mL dans une fiole jaugée. Facteur de dilution : $F=5$.</div>
"""),
dict(t="Exploiter une courbe d’étalonnage", html=r"""
<div class="step"><span>1</span><div>Place la valeur mesurée sur l’axe vertical.</div></div>
<div class="step"><span>2</span><div>Trace un trait horizontal jusqu’à la droite, puis vertical jusqu’à l’axe des abscisses.</div></div>
<div class="step"><span>3</span><div>Lis la concentration et donne-la avec son unité.</div></div>
<p>On peut aussi utiliser l’équation de la droite : ici $\rho=1\,000+0{,}38\,C_m$, donc $C_m=\dfrac{1\,040-1\,000}{0{,}38}\approx105$ g/L.</p>
"""),
dict(t="Savoir si une solution est saturée", html=r"""
<div class="box ex"><b>Exemple</b>On verse $100$ g de sel dans $250$ mL d’eau (solubilité : $360$ g/L). La masse maximale dissoute est $360\times0{,}250=90$ g. Il reste donc $10$ g de sel non dissous au fond : la solution est saturée.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Dans l’eau sucrée, le soluté est :",opts=["le sucre","l’eau","l’eau sucrée","il n’y en a pas"],a=0,sol=r"Le soluté est l’espèce dissoute (le sucre) ; le solvant est l’eau."),
dict(lvl=1,type="num",q=r"On dissout $5{,}0$ g de sel dans de l’eau pour obtenir $250$ mL de solution. Concentration en masse ?",a=20,unit="g/L",hint=r"Convertis le volume en litres.",sol=r"$C_m=\dfrac{5{,}0}{0{,}250}=20$ g/L."),
dict(lvl=1,type="num",q=r"Le sérum physiologique contient $9{,}0$ g/L de sel. Quelle masse de sel y a-t-il dans une dosette de $5{,}0$ mL ?",a=0.045,unit="g",sol=r"$m=C_m\times V=9{,}0\times0{,}0050=0{,}045$ g."),
dict(lvl=1,type="qcm",q=r"Pour préparer précisément $100{,}0$ mL de solution, on utilise :",opts=["une fiole jaugée","un bécher","une éprouvette graduée","un erlenmeyer"],a=0,sol=r"La fiole jaugée contient un volume très précis quand on remplit jusqu’au trait de jauge."),
dict(lvl=2,type="num",q=r"On prélève $10{,}0$ mL d’une solution mère à $50$ g/L et on complète à $100{,}0$ mL. Concentration de la solution fille ?",a=5,unit="g/L",sol=r"$C_f=\dfrac{C_m\times V_m}{V_f}=\dfrac{50\times10{,}0}{100{,}0}=5{,}0$ g/L."),
dict(lvl=2,type="num",q=r"On veut préparer $100{,}0$ mL de solution à $2{,}0$ g/L à partir d’une solution mère à $10$ g/L. Quel volume de solution mère faut-il prélever ?",a=20,unit="mL",sol=r"$V_m=\dfrac{C_f\times V_f}{C_m}=\dfrac{2{,}0\times100{,}0}{10}=20{,}0$ mL."),
dict(lvl=2,type="num",q=r"Une solution à $40$ g/L est diluée pour obtenir une solution à $4{,}0$ g/L. Quel est le facteur de dilution ?",a=10,sol=r"$F=\dfrac{C_{\text{mère}}}{C_{\text{fille}}}=\dfrac{40}{4{,}0}=10$."),
dict(lvl=2,type="qcm",q=r"Pour prélever précisément $10{,}0$ mL de solution mère, on utilise :",opts=["une pipette jaugée","une éprouvette graduée","un bécher","une fiole jaugée"],a=0,sol=r"La pipette jaugée (avec une propipette) délivre un volume précis."),
dict(lvl=2,type="qcm",q=r"Une solution sucrée a une masse volumique $\rho=1\,050$ g/L et une concentration en masse $C_m=130$ g/L. Que représente $130$ g/L ?",opts=["la masse de sucre dans un litre de solution","la masse d’un litre de solution","la masse d’eau dans un litre de solution","la masse de sucre dans un litre d’eau"],a=0,sol=r"$C_m$ ne concerne que le soluté. La masse d’un litre de solution (sucre + eau), c’est $\rho=1\,050$ g."),
dict(lvl=2,type="num",q=r"D’après la courbe d’étalonnage, quelle est la concentration en sucre d’un soda de masse volumique $1\,040$ g/L ?"+ETAL,a=105,tol=4,unit="g/L",sol=r"On lit environ $105$ g/L. Par le calcul : $C_m=\dfrac{1\,040-1\,000}{0{,}38}\approx105$ g/L."),
dict(lvl=3,type="num",q=r"On verse $100$ g de sel dans $250$ mL d’eau. La solubilité du sel est $360$ g/L. Quelle masse de sel reste non dissoute ?",a=10,unit="g",sol=r"Masse maximale dissoute : $360\times0{,}250=90$ g. Il reste $100-90=10$ g de sel au fond."),
dict(lvl=3,type="qcm",q=r"Une solution de sulfate de cuivre a une teinte comprise entre celles des étalons à $4{,}0$ g/L et à $6{,}0$ g/L. Alors :",opts=[r"$4{,}0$ g/L $<C_m<6{,}0$ g/L",r"$C_m=5{,}0$ g/L exactement",r"$C_m<4{,}0$ g/L",r"$C_m=10$ g/L"],a=0,sol=r"L’échelle de teintes donne un encadrement, pas une valeur exacte."),
dict(lvl=3,type="open",q=r"Rédige le protocole pour préparer $100{,}0$ mL d’une solution diluée 10 fois à partir d’une solution mère.",sol=r"Volume à prélever : $V_m=\frac{100{,}0}{10}=10{,}0$ mL. 1) Verser un peu de solution mère dans un bécher. 2) Prélever $10{,}0$ mL avec une pipette jaugée de $10{,}0$ mL munie d’une propipette. 3) Les verser dans une fiole jaugée de $100{,}0$ mL. 4) Compléter avec de l’eau distillée jusqu’aux trois quarts, agiter, puis jusqu’au trait de jauge. 5) Boucher et agiter pour homogénéiser."),
],
bilan=dict(titre="Devoir bilan — Solutions aqueuses",duree=55,calc=True,exos=[
dict(intro=r"<p>On veut préparer $V=250{,}0$ mL de sérum physiologique, solution de chlorure de sodium à $C_m=9{,}0$ g/L.</p>",qs=[
 dict(q=r"Calcule la masse de chlorure de sodium à peser.",pts=2,sol=r"$m=C_m\times V=9{,}0\times0{,}2500=2{,}25$ g, soit environ $2{,}3$ g."),
 dict(q=r"Rédige le protocole de la dissolution en citant la verrerie utilisée.",pts=3,sol=r"Peser $2{,}25$ g de sel dans une coupelle sur une balance tarée ; l’introduire dans une fiole jaugée de $250{,}0$ mL avec un entonnoir ; rincer coupelle et entonnoir à l’eau distillée ; remplir aux trois quarts, agiter jusqu’à dissolution ; compléter jusqu’au trait de jauge ; boucher et agiter."),
 dict(q=r"La solution a une masse volumique de $1\,005$ g/L. Quelle est la masse des $250{,}0$ mL de solution ? Compare à la masse de sel.",pts=2,sol=r"$m=\rho\times V=1\,005\times0{,}2500\approx251$ g, alors que le sel ne pèse que $2{,}25$ g : l’essentiel de la masse est celle de l’eau. Il ne faut pas confondre $\rho$ et $C_m$."),
]),
dict(intro=r"<p>On dispose d’une solution mère à $C_m=50{,}0$ g/L. On veut préparer $100{,}0$ mL de solution fille à $2{,}50$ g/L.</p>",qs=[
 dict(q=r"Calcule le facteur de dilution.",pts=1.5,sol=r"$F=\dfrac{50{,}0}{2{,}50}=20$."),
 dict(q=r"Calcule le volume de solution mère à prélever.",pts=2,sol=r"$V_m=\dfrac{V_f}{F}=\dfrac{100{,}0}{20}=5{,}00$ mL."),
 dict(q=r"Quelle verrerie utilises-tu pour prélever, puis pour préparer la solution fille ?",pts=2,sol=r"Une pipette jaugée de $5{,}00$ mL (avec propipette) et une fiole jaugée de $100{,}0$ mL."),
 dict(q=r"Écris les étapes du protocole.",pts=1.5,sol=r"Prélever $5{,}00$ mL de solution mère à la pipette jaugée, les verser dans la fiole jaugée, compléter à l’eau distillée jusqu’au trait de jauge, boucher, agiter."),
]),
dict(intro=r"<p>Pour connaître la teneur en sucre d’un soda, on mesure la masse volumique de solutions étalons de sucre.</p>"+ETAL_T+ETAL,qs=[
 dict(q=r"Le soda a une masse volumique de $1\,040$ g/L. Détermine graphiquement sa concentration en sucre.",pts=2,sol=r"On lit $C_m\approx105$ g/L."),
 dict(q=r"Calcule la masse de sucre dans une canette de $33$ cL.",pts=2,sol=r"$m=C_m\times V=105\times0{,}33\approx35$ g."),
 dict(q=r"Un morceau de sucre pèse $6$ g. À combien de morceaux cela correspond-il ?",pts=2,sol=r"$\dfrac{35}{6}\approx6$ morceaux de sucre par canette."),
]),
]),
)
