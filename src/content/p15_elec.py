from _pc import comp, node, arrow_i, arrow_u, circuit, wire, lab


def sub(a, b):
    return f'{a}<tspan font-size="11" dy="4">{b}</tspan>'


SERIE = circuit(380, 230, [
    wire([(80, 50), (300, 50), (300, 180), (80, 180), (80, 50)]),
    comp("G", 80, 115, vert=True, label="G", lpos=(40, 120)),
    comp("R", 150, 50, label="R"),
    comp("A", 240, 50, label="A", lpos=(240, 26)),
    comp("L", 300, 115, vert=True, label="L"),
    comp("K", 190, 180, label="K", lpos=(190, 210)),
    arrow_i(110, 50, "I", "r"),
], "Circuit en série : générateur, résistance, ampèremètre, lampe et interrupteur", 380)

MAILLES = circuit(400, 240, [
    wire([(90, 60), (300, 60), (300, 190), (90, 190), (90, 60)]),
    comp("G", 90, 125, vert=True),
    comp("R", 195, 60, label="R", lpos=(195, 92)),
    comp("L", 300, 125, vert=True, label="L", lpos=(270, 130)),
    arrow_i(130, 60, "I", "r"),
    arrow_u(90, 150, 90, 100, sub("U", "G"), off=-26),
    arrow_u(215, 60, 175, 60, sub("U", "R")),
    arrow_u(300, 150, 300, 100, sub("U", "L")),
], "Loi des mailles : la tension du générateur est égale à la somme des tensions de la résistance et de la lampe", 400)

NOEUDS = circuit(380, 250, [
    wire([(60, 50), (320, 50), (320, 210), (60, 210), (60, 50)]),
    wire([(190, 50), (190, 210)]),
    comp("G", 60, 130, vert=True),
    comp("L", 190, 135, vert=True, label=sub("L", "1"), lpos=(210, 140)),
    comp("L", 320, 135, vert=True, label=sub("L", "2"), lpos=(340, 140)),
    node(190, 50, "N"), node(190, 210, "M"),
    arrow_i(115, 50, "I", "r"),
    arrow_i(190, 88, sub("I", "1"), "d"),
    arrow_i(260, 50, sub("I", "2"), "r"),
], "Loi des nœuds : au nœud N, l’intensité I se partage en I1 et I2", 380)

CARAC = r"""<div class="g" data-x="-0.006,0.066" data-y="-0.6,7" data-r="0.75" data-gx="0.01" data-gy="1" data-xl="I (A)" data-yl="U (V)" data-f="100*x||1" data-p="0,0;0.01,1.0;0.02,2.0;0.03,3.1;0.04,3.9;0.05,5.0;0.06,6.0" data-alt="Caractéristique d’un conducteur ohmique : points alignés sur une droite passant par l’origine, U = 100 I"></div>"""
CTN = r"""<div class="g" data-x="-4,76" data-y="-3,38" data-r="0.7" data-gx="5" data-gy="5" data-xl="θ (°C)" data-yl="R (kΩ)" data-f="x<=60?10*Math.exp(3950*(1/(x+273.15)-1/298.15)):NaN||2" data-alt="Courbe d’étalonnage d’une thermistance CTN : sa résistance diminue quand la température augmente"></div>"""

PY = r"""<pre><code>import matplotlib.pyplot as plt
import numpy as np
# intensités (A) et tensions (V)
I = [0, 0.01, 0.02, 0.03,
     0.04, 0.05, 0.06]
U = [0, 1.0, 2.0, 3.1, 3.9, 5.0, 6.0]
plt.plot(I, U, 'o')  # nuage de points
# modèle affine U = a*I + b
a, b = np.polyfit(I, U, 1)
print("R =", round(a))  # R = 100
plt.plot(I, [a*x + b for x in I])
plt.xlabel("I (A)")
plt.ylabel("U (V)")
plt.show()</code></pre>"""

CH = dict(
id="pcelec", part="ondes",
title="Signaux électriques et capteurs",
sub="Intensité et tension · loi des nœuds · loi des mailles · caractéristique d’un dipôle · loi d’Ohm · capteurs (CTN, photorésistance) · Python",
objectifs=[
 "Mesurer une intensité (ampèremètre en série) et une tension (voltmètre en dérivation).",
 "Utiliser la loi des nœuds et la loi des mailles.",
 "Tracer et exploiter la caractéristique tension-courant d’un dipôle.",
 "Utiliser la loi d’Ohm $U=R\\times I$.",
 "Exploiter la courbe d’étalonnage d’un capteur résistif (thermistance CTN, photorésistance).",
 "Représenter un nuage de points et modéliser une caractéristique avec Python.",
],
fiche=r"""
<h3>1. Intensité et tension</h3>
<div class="box def"><b>Deux grandeurs</b>
<ul><li>L’<b>intensité</b> $I$ du courant, en ampères (A), se mesure avec un <b>ampèremètre branché en série</b>. On la représente par une flèche sur un fil.</li>
<li>La <b>tension</b> $U$, en volts (V), se mesure avec un <b>voltmètre branché en dérivation</b> (aux bornes du dipôle). On la représente par une flèche à côté du dipôle.</li></ul></div>
""" + SERIE + r"""
<p>Dans un circuit en <b>série</b> (une seule boucle), l’intensité est la <b>même en tout point</b>.</p>

<h3>2. Loi des nœuds</h3>
<div class="box prop"><b>Loi des nœuds</b>La somme des intensités qui arrivent à un nœud est égale à la somme des intensités qui en repartent. Ici : $I=I_1+I_2$.</div>
""" + NOEUDS + r"""

<h3>3. Loi des mailles</h3>
<div class="box prop"><b>Loi des mailles</b>Dans une boucle (maille), la tension aux bornes du générateur est égale à la somme des tensions aux bornes des récepteurs en série. Ici : $U_G=U_R+U_L$.</div>
""" + MAILLES + r"""
<p>Des dipôles branchés en <b>dérivation</b> entre les deux mêmes points ont la <b>même tension</b> à leurs bornes.</p>

<h3>4. Caractéristique d’un dipôle et loi d’Ohm</h3>
<p>La <b>caractéristique</b> d’un dipôle est la courbe donnant la tension $U$ à ses bornes en fonction de l’intensité $I$ qui le traverse (ou l’inverse).</p>
""" + CARAC + r"""
<div class="box def"><b>Loi d’Ohm</b>Pour un <b>conducteur ohmique</b> (une « résistance »), la caractéristique est une droite passant par l’origine :
$$U=R\times I$$ $U$ en V, $I$ en A, $R$ en ohms (Ω). Ici $R=\dfrac{6{,}0}{0{,}060}=100$ Ω (coefficient directeur de la droite).</div>
<p>Une lampe ou une diode n’a pas une caractéristique droite : ce ne sont pas des conducteurs ohmiques.</p>

<h3>5. Capteurs électriques</h3>
<p>Un <b>capteur</b> transforme une grandeur physique (température, éclairement, pression…) en grandeur électrique.</p>
<ul><li>La <b>thermistance CTN</b> : sa résistance <b>diminue quand la température augmente</b>.</li><li>La <b>photorésistance</b> (LDR) : sa résistance <b>diminue quand l’éclairement augmente</b>.</li></ul>
""" + CTN + r"""
<div class="box retenir"><b>Étalonnage</b>On mesure la résistance du capteur pour des températures connues : on obtient une <b>courbe d’étalonnage</b>. Ensuite, une mesure de $R$ permet de lire la température. Ici, $R=8$ kΩ correspond à $\theta=30$ °C.</div>

<h3>6. Avec Python</h3>
""" + PY,
pieges=[
 r"Convertis les mA en A avant d’utiliser $U=R\times I$ : $25$ mA $=0{,}025$ A.",
 r"Ampèremètre en <b>série</b>, voltmètre en <b>dérivation</b>. Un ampèremètre branché en dérivation crée un court-circuit !",
 r"La loi d’Ohm ne s’applique qu’aux conducteurs ohmiques, pas à une lampe ou une diode.",
 r"Pour lire une courbe d’étalonnage, pars de la valeur mesurée sur l’axe vertical, rejoins la courbe, puis descends sur l’axe horizontal.",
],
methodes=[
dict(t="Appliquer les lois des nœuds et des mailles", html=r"""
<div class="box ex"><b>Exemple</b>Dans le circuit en dérivation, $I=0{,}30$ A et $I_1=0{,}12$ A. Loi des nœuds : $I_2=I-I_1=0{,}30-0{,}12=0{,}18$ A.<br>Dans le circuit en série, $U_G=6{,}0$ V et $U_L=2{,}5$ V. Loi des mailles : $U_R=U_G-U_L=3{,}5$ V.</div>
"""),
dict(t="Utiliser la loi d’Ohm", html=r"""
<div class="step"><span>1</span><div>Convertis : $I$ en A, $R$ en Ω.</div></div>
<div class="step"><span>2</span><div>$U=R\times I$, ou $R=\dfrac{U}{I}$, ou $I=\dfrac{U}{R}$.</div></div>
<div class="box ex"><b>Exemple</b>$R=220$ Ω et $I=25$ mA $=0{,}025$ A : $U=220\times0{,}025=5{,}5$ V.</div>
"""),
dict(t="Exploiter une caractéristique", html=r"""
<div class="step"><span>1</span><div>Les points sont-ils alignés sur une droite passant par l’origine ? Si oui, le dipôle est un conducteur ohmique.</div></div>
<div class="step"><span>2</span><div>$R$ est le coefficient directeur : choisis un point de la droite, éloigné de l’origine, et calcule $\dfrac{U}{I}$.</div></div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Un ampèremètre se branche :",opts=["en série","en dérivation","aux bornes du générateur seulement","n’importe comment"],a=0,sol=r"L’ampèremètre se place dans la boucle, en série."),
dict(lvl=1,type="qcm",q=r"L’unité de la résistance électrique est :",opts=["l’ohm (Ω)","le volt (V)","l’ampère (A)","le watt (W)"],a=0,sol=r"La résistance s’exprime en ohms."),
dict(lvl=1,type="num",q=r"Une résistance $R=220$ Ω est traversée par un courant $I=0{,}025$ A. Calcule la tension à ses bornes.",a=5.5,unit="V",sol=r"$U=R\times I=220\times0{,}025=5{,}5$ V."),
dict(lvl=1,type="vf",q=r"Dans un circuit en série, l’intensité est la même en tout point.",a=True,sol=r"Vrai : il n’y a qu’une boucle, le courant ne se partage pas."),
dict(lvl=2,type="num",q=r"Dans ce circuit, $I=0{,}30$ A et $I_1=0{,}12$ A. Calcule $I_2$."+NOEUDS,a=0.18,unit="A",sol=r"Loi des nœuds en N : $I=I_1+I_2$, donc $I_2=0{,}30-0{,}12=0{,}18$ A."),
dict(lvl=2,type="num",q=r"Dans ce circuit, $U_G=6{,}0$ V et $U_L=2{,}5$ V. Calcule $U_R$."+MAILLES,a=3.5,unit="V",sol=r"Loi des mailles : $U_G=U_R+U_L$, donc $U_R=6{,}0-2{,}5=3{,}5$ V."),
dict(lvl=2,type="num",q=r"Un conducteur ohmique a une tension de $4{,}5$ V à ses bornes quand il est traversé par $20$ mA. Calcule sa résistance.",a=225,unit="Ω",sol=r"$R=\dfrac{U}{I}=\dfrac{4{,}5}{0{,}020}=225$ Ω."),
dict(lvl=2,type="qcm",q=r"Quand la température augmente, la résistance d’une thermistance CTN :",opts=["diminue","augmente","ne change pas"],a=0,sol=r"CTN = coefficient de température négatif : $R$ diminue quand $\theta$ augmente."),
dict(lvl=2,type="num",q=r"D’après cette courbe d’étalonnage, quelle est la température quand la CTN a une résistance de $8$ kΩ ?"+CTN,a=30,tol=1.5,unit="°C",sol=r"On part de 8 kΩ sur l’axe vertical, on rejoint la courbe, on descend : $\theta\approx30$ °C."),
dict(lvl=2,type="qcm",q=r"La caractéristique d’un dipôle est une droite passant par l’origine. Ce dipôle est :",opts=["un conducteur ohmique","une lampe","une diode","un générateur"],a=0,sol=r"$U$ proportionnelle à $I$ : loi d’Ohm, conducteur ohmique."),
dict(lvl=3,type="num",q=r"À partir de cette caractéristique, détermine la résistance du dipôle (en Ω)."+CARAC,a=100,tol=3,unit="Ω",sol=r"Point de la droite : $I=0{,}060$ A, $U=6{,}0$ V. $R=\dfrac{6{,}0}{0{,}060}=100$ Ω."),
dict(lvl=3,type="num",q=r"Deux conducteurs ohmiques $R_1=100$ Ω et $R_2=200$ Ω sont branchés en dérivation aux bornes d’un générateur de $6{,}0$ V. Calcule l’intensité dans la branche principale.",a=0.09,tol=0.001,unit="A",sol=r"En dérivation, chacun a $6{,}0$ V à ses bornes : $I_1=\dfrac{6{,}0}{100}=0{,}060$ A et $I_2=\dfrac{6{,}0}{200}=0{,}030$ A. Loi des nœuds : $I=0{,}090$ A."),
dict(lvl=3,type="open",q=r"Explique comment transformer une thermistance CTN en thermomètre électronique.",sol=r"On l’étalonne : on mesure sa résistance (ohmmètre) à plusieurs températures connues et on trace la courbe $R=f(\theta)$. Ensuite, on mesure $R$ et on lit la température sur la courbe (ou un programme fait la conversion)."),
],
bilan=dict(titre="Devoir bilan — Signaux électriques",duree=55,calc=True,exos=[
dict(intro=r"<p>Un circuit en série comporte un générateur ($U_G=9{,}0$ V), un conducteur ohmique de résistance $R=150$ Ω et une lampe. L’intensité mesurée vaut $I=40$ mA.</p>"+MAILLES,qs=[
 dict(q=r"Comment branche-t-on l’ampèremètre ? le voltmètre pour mesurer $U_L$ ?",pts=1.5,sol=r"Ampèremètre en série dans la boucle ; voltmètre en dérivation aux bornes de la lampe."),
 dict(q=r"Calcule la tension $U_R$.",pts=2,sol=r"$U_R=R\times I=150\times0{,}040=6{,}0$ V."),
 dict(q=r"Calcule $U_L$. Quelle loi utilises-tu ?",pts=2,sol=r"Loi des mailles : $U_L=U_G-U_R=9{,}0-6{,}0=3{,}0$ V."),
 dict(q=r"Quelle est l’intensité qui traverse la lampe ? Justifie.",pts=1.5,sol=r"$40$ mA : dans un circuit série, l’intensité est la même partout."),
]),
dict(intro=r"<p>On relève la caractéristique d’un dipôle D :</p><table><tr><th>$U$ (V)</th><td>0</td><td>2,0</td><td>4,0</td><td>6,0</td><td>8,0</td></tr><tr><th>$I$ (mA)</th><td>0</td><td>9,1</td><td>18,2</td><td>27,3</td><td>36,4</td></tr></table>",qs=[
 dict(q=r"Montre que D est un conducteur ohmique.",pts=2,sol=r"$\dfrac{U}{I}$ est constant : $\dfrac{2{,}0}{0{,}0091}\approx\dfrac{8{,}0}{0{,}0364}\approx220$ Ω. $U$ est proportionnelle à $I$ (droite passant par l’origine)."),
 dict(q=r"Détermine sa résistance.",pts=2,sol=r"$R\approx220$ Ω."),
 dict(q=r"Quelle intensité le traverse quand $U=5{,}0$ V ?",pts=1.5,sol=r"$I=\dfrac{5{,}0}{220}\approx0{,}023$ A $\approx23$ mA."),
 dict(q=r"Dans un programme Python, à quoi sert l’instruction <code>a, b = np.polyfit(I, U, 1)</code> ?",pts=1.5,sol=r"Elle calcule la droite (modèle affine $U=aI+b$) la plus proche des points ; le coefficient $a$ donne la résistance."),
]),
dict(intro=r"<p>On utilise une thermistance CTN comme capteur de température. Voici sa courbe d’étalonnage :</p>"+CTN,qs=[
 dict(q=r"Qu’est-ce qu’un capteur ? Quelle grandeur la CTN permet-elle de mesurer ?",pts=2,sol=r"Un capteur transforme une grandeur physique en grandeur électrique. La CTN mesure une température (via sa résistance)."),
 dict(q=r"On mesure $R=12{,}5$ kΩ. Quelle est la température ?",pts=2,sol=r"Lecture graphique : environ $20$ °C."),
 dict(q=r"Que vaut environ $R$ à $50$ °C ? Ce résultat est-il cohérent avec le nom « CTN » ?",pts=2,sol=r"Environ $3{,}6$ kΩ. Oui : la résistance diminue quand la température augmente (coefficient de température négatif)."),
]),
]),
)
