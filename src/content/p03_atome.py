from _pc import svg

ATOME = svg(420, 200, r"""
<circle cx="120" cy="100" r="80" fill="var(--soft)" stroke="var(--teal)" stroke-width="2" stroke-dasharray="6 5"/>
<circle cx="120" cy="100" r="9" fill="var(--red)"/>
<circle cx="168" cy="52" r="5" fill="var(--blue)"/><circle cx="62" cy="128" r="5" fill="var(--blue)"/><circle cx="146" cy="168" r="5" fill="var(--blue)"/>
<g transform="translate(300,100)"><circle r="40" fill="var(--card)" stroke="var(--ink)" stroke-width="1.5"/>
<circle cx="-12" cy="-10" r="12" fill="var(--red)"/><circle cx="10" cy="-12" r="12" fill="#9aa7c2"/><circle cx="-8" cy="12" r="12" fill="#9aa7c2"/><circle cx="12" cy="10" r="12" fill="var(--red)"/></g>
<line x1="129" y1="96" x2="258" y2="72" stroke="var(--mut)" stroke-dasharray="3 3"/><line x1="129" y1="104" x2="258" y2="128" stroke="var(--mut)" stroke-dasharray="3 3"/>
<g font-size="14" fill="var(--ink)" paint-order="stroke" stroke="var(--card)" stroke-width="4"><text x="176" y="44">électron (−)</text><text x="62" y="196">nuage électronique</text>
<text x="300" y="168" text-anchor="middle">noyau (zoomé)</text><text x="352" y="76" fill="var(--red)">proton (+)</text><text x="352" y="134" fill="var(--mut)">neutron</text></g>
""", "Modèle de l’atome : un noyau minuscule fait de protons et de neutrons, entouré d’électrons")
PART = r"""<table class="stack"><tr><th>Particule</th><th>Où ?</th><th>Charge</th><th>Masse</th></tr>
<tr><td>proton</td><td>noyau</td><td>$+e=+1{,}6\times10^{-19}$ C</td><td>$1{,}67\times10^{-27}$ kg</td></tr>
<tr><td>neutron</td><td>noyau</td><td>$0$</td><td>$1{,}67\times10^{-27}$ kg</td></tr>
<tr><td>électron</td><td>autour du noyau</td><td>$-e=-1{,}6\times10^{-19}$ C</td><td>$9{,}11\times10^{-31}$ kg (environ 2 000 fois moins)</td></tr></table>"""

CH = dict(
id="pcatome", part="matiere",
title="L’atome et l’élément chimique",
sub="Noyau, protons, neutrons, électrons · écriture conventionnelle du noyau · masse et taille de l’atome · élément, isotopes",
objectifs=[
 "Décrire la constitution d’un atome : noyau (protons et neutrons) et électrons ; connaître leurs charges et masses.",
 "Exploiter l’écriture conventionnelle ${}^{A}_{Z}\\mathrm{X}$ pour trouver le nombre de protons, de neutrons et d’électrons.",
 "Calculer la masse d’un atome et justifier qu’elle est concentrée dans le noyau.",
 "Connaître les ordres de grandeur : atome $10^{-10}$ m, noyau $10^{-15}$ m ; comparer leurs tailles.",
 "Définir un élément chimique par son numéro atomique $Z$ ; reconnaître des isotopes.",
 "Utiliser les puissances de 10 et l’écriture scientifique.",
],
fiche=r"""
<h3>1. Constitution de l’atome</h3>
<p>Un atome est formé d’un <b>noyau</b> central, chargé positivement, et d’<b>électrons</b> chargés négativement qui se déplacent autour. Le noyau est formé de <b>protons</b> et de <b>neutrons</b>, appelés <b>nucléons</b>.</p>
""" + ATOME + PART + r"""
<div class="box retenir"><b>Neutralité</b>Un atome est <b>électriquement neutre</b> : il contient autant d’électrons que de protons.</div>

<h3>2. Écriture conventionnelle du noyau</h3>
<div class="box def"><b>Notation</b>$${}^{A}_{Z}\mathrm{X}$$
<ul><li>$\mathrm X$ : symbole de l’élément ;</li>
<li>$Z$ : <b>numéro atomique</b> = nombre de protons (aussi appelé nombre de charge) ;</li>
<li>$A$ : <b>nombre de masse</b> = nombre de nucléons (protons + neutrons).</li></ul>
Nombre de neutrons : $N=A-Z$. Dans l’atome neutre : $Z$ électrons.</div>
<div class="box ex"><b>Exemple</b>${}^{23}_{11}\mathrm{Na}$ : 11 protons, $23-11=12$ neutrons, 11 électrons. Charge du noyau : $Q=Z\times e=11\times1{,}6\times10^{-19}=1{,}76\times10^{-18}$ C.</div>

<h3>3. Masse de l’atome</h3>
<div class="box prop"><b>Propriété</b>Les électrons sont environ 2 000 fois plus légers que les nucléons : la masse de l’atome est <b>concentrée dans le noyau</b>.
$$m_{\text{atome}}\approx A\times m_{\text{nucléon}}\qquad m_{\text{nucléon}}=1{,}67\times10^{-27}\text{ kg}$$</div>
<div class="box ex"><b>Exemple</b>$m({}^{12}_{6}\mathrm{C})\approx12\times1{,}67\times10^{-27}=2{,}0\times10^{-26}$ kg.</div>

<h3>4. Taille de l’atome</h3>
<div class="box retenir"><b>Ordres de grandeur</b>Rayon d’un atome : environ $10^{-10}$ m ($0{,}1$ nm). Rayon d’un noyau : environ $10^{-15}$ m. L’atome est donc environ $10^5=100\,000$ fois plus grand que son noyau : entre le noyau et les électrons, il n’y a que du vide. On dit que la matière a une structure <b>lacunaire</b>.</div>
<p>Image : si le noyau avait la taille d’une bille de 1 cm, l’atome aurait la taille d’un stade d’un kilomètre !</p>

<h3>5. Élément chimique et isotopes</h3>
<div class="box def"><b>Définitions</b>
<ul><li>Un <b>élément chimique</b> est caractérisé par son numéro atomique $Z$. Tous les atomes et ions ayant $Z=6$ sont des « carbone ».</li>
<li>Des <b>isotopes</b> sont des atomes qui ont le même $Z$ mais des $A$ différents (donc un nombre de neutrons différent) : ${}^{12}_{6}\mathrm{C}$, ${}^{13}_{6}\mathrm{C}$, ${}^{14}_{6}\mathrm{C}$.</li></ul></div>
<div class="box prop"><b>Conservation</b>Au cours d’une transformation chimique, les éléments chimiques se conservent (les noyaux ne changent pas).</div>
""",
pieges=[
 r"$A$ est le nombre de <b>nucléons</b>, pas de neutrons : neutrons $=A-Z$.",
 r"Les électrons ne sont pas dans le noyau.",
 r"Deux atomes de même $A$ mais de $Z$ différents (${}^{14}_{6}\mathrm{C}$ et ${}^{14}_{7}\mathrm{N}$) ne sont pas des isotopes : ce sont deux éléments différents.",
 r"Avec les puissances de 10 : $\dfrac{10^{-10}}{10^{-15}}=10^{-10-(-15)}=10^{5}$.",
],
methodes=[
dict(t="Trouver la composition d’un atome", html=r"""
<div class="step"><span>1</span><div>Lis $Z$ (en bas) et $A$ (en haut).</div></div>
<div class="step"><span>2</span><div>Protons : $Z$. Neutrons : $A-Z$. Électrons (atome neutre) : $Z$.</div></div>
<div class="box ex"><b>Exemple</b>${}^{56}_{26}\mathrm{Fe}$ : 26 protons, 30 neutrons, 26 électrons.</div>
"""),
dict(t="Calculer une masse, un nombre d’atomes", html=r"""
<div class="step"><span>1</span><div>Masse d’un atome : $m=A\times m_{\text{nucléon}}$.</div></div>
<div class="step"><span>2</span><div>Nombre d’atomes dans un échantillon : $N=\dfrac{m_{\text{échantillon}}}{m_{\text{atome}}}$ (les deux masses dans la même unité !).</div></div>
<div class="box ex"><b>Exemple</b>Nombre d’atomes dans $1{,}0$ g de carbone 12 : $N=\dfrac{1{,}0\times10^{-3}\text{ kg}}{2{,}0\times10^{-26}\text{ kg}}=5{,}0\times10^{22}$ atomes.</div>
"""),
dict(t="Comparer des tailles", html=r"""
<p>On calcule le <b>rapport</b> des deux tailles (même unité) : $\dfrac{r_{\text{atome}}}{r_{\text{noyau}}}=\dfrac{10^{-10}}{10^{-15}}=10^5$.</p>
<p>Puis on applique ce rapport à une maquette : noyau de 1 mm → atome de $10^5$ mm $=100$ m.</p>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"Combien de protons possède l’atome ${}^{23}_{11}\mathrm{Na}$ ?",a=11,sol=r"$Z=11$ protons."),
dict(lvl=1,type="num",q=r"Combien de neutrons possède l’atome ${}^{23}_{11}\mathrm{Na}$ ?",a=12,sol=r"$A-Z=23-11=12$ neutrons."),
dict(lvl=1,type="num",q=r"Combien d’électrons possède l’atome ${}^{35}_{17}\mathrm{Cl}$ ?",a=17,sol=r"Atome neutre : autant d’électrons que de protons, $Z=17$."),
dict(lvl=1,type="qcm",q=r"Le noyau d’un atome contient :",opts=["des protons et des neutrons","des protons et des électrons","seulement des électrons","des neutrons et des électrons"],a=0,sol=r"Le noyau contient les nucléons : protons et neutrons. Les électrons sont autour."),
dict(lvl=1,type="vf",q=r"La masse d’un atome est concentrée dans son noyau.",a=True,sol=r"Vrai : un électron est environ 2 000 fois plus léger qu’un nucléon."),
dict(lvl=2,type="qcm",q=r"${}^{12}_{6}\mathrm{C}$ et ${}^{14}_{6}\mathrm{C}$ sont :",opts=["des isotopes","deux éléments différents","des ions","le même atome"],a=0,sol=r"Même $Z$ (même élément), $A$ différents : ce sont des isotopes du carbone."),
dict(lvl=2,type="qcm",q=r"Masse d’un atome de carbone ${}^{12}_{6}\mathrm{C}$ ? ($m_{\text{nucléon}}=1{,}67\times10^{-27}$ kg)",opts=[r"$2{,}0\times10^{-26}$ kg",r"$1{,}0\times10^{-26}$ kg",r"$2{,}0\times10^{-27}$ kg",r"$12$ kg"],a=0,sol=r"$m\approx12\times1{,}67\times10^{-27}=2{,}0\times10^{-26}$ kg."),
dict(lvl=2,type="qcm",q=r"Charge du noyau d’oxygène ($Z=8$) ? ($e=1{,}6\times10^{-19}$ C)",opts=[r"$1{,}28\times10^{-18}$ C",r"$8$ C",r"$1{,}6\times10^{-19}$ C",r"$-1{,}28\times10^{-18}$ C"],a=0,sol=r"$Q=Z\times e=8\times1{,}6\times10^{-19}=12{,}8\times10^{-19}=1{,}28\times10^{-18}$ C (positive)."),
dict(lvl=2,type="num",q=r"Le rayon d’un atome est de l’ordre de $10^{-10}$ m, celui de son noyau de $10^{-15}$ m. Combien de fois l’atome est-il plus grand que le noyau ?",a=100000,sol=r"$\dfrac{10^{-10}}{10^{-15}}=10^{5}=100\,000$."),
dict(lvl=2,type="qcm",q=r"Un atome contient 26 protons et 30 neutrons. Son écriture conventionnelle est :",opts=[r"${}^{56}_{26}\mathrm{Fe}$",r"${}^{30}_{26}\mathrm{Fe}$",r"${}^{26}_{56}\mathrm{Fe}$",r"${}^{56}_{30}\mathrm{Fe}$"],a=0,sol=r"$Z=26$ (en bas) et $A=26+30=56$ (en haut)."),
dict(lvl=2,type="qcm",q=r"Combien d’atomes dans $1{,}0$ g de carbone 12 ? (masse d’un atome : $2{,}0\times10^{-26}$ kg)",opts=[r"$5{,}0\times10^{22}$",r"$5{,}0\times10^{25}$",r"$2{,}0\times10^{-23}$",r"$5{,}0\times10^{19}$"],a=0,hint=r"Convertis d’abord 1,0 g en kg.",sol=r"$N=\dfrac{1{,}0\times10^{-3}}{2{,}0\times10^{-26}}=0{,}5\times10^{23}=5{,}0\times10^{22}$."),
dict(lvl=3,type="num",q=r"Combien d’électrons possède l’ion $\mathrm{Fe^{3+}}$ ? ($Z=26$)",a=23,sol=r"L’atome a 26 électrons ; l’ion $\mathrm{Fe^{3+}}$ en a perdu 3 : 23 électrons."),
dict(lvl=3,type="num",q=r"Si le noyau d’un atome avait un diamètre de 1 mm, quel serait le diamètre de l’atome (en m) ? (rapport des tailles : $10^5$)",a=100,unit="m",sol=r"$10^5\times1$ mm $=10^5$ mm $=100$ m."),
dict(lvl=3,type="open",q=r"Montre par un calcul que la masse des électrons d’un atome de carbone ${}^{12}_{6}\mathrm{C}$ est négligeable devant celle de son noyau. ($m_e=9{,}11\times10^{-31}$ kg)",sol=r"Noyau : $12\times1{,}67\times10^{-27}=2{,}0\times10^{-26}$ kg. Électrons : $6\times9{,}11\times10^{-31}=5{,}5\times10^{-30}$ kg. Rapport : $\dfrac{2{,}0\times10^{-26}}{5{,}5\times10^{-30}}\approx3\,700$ : le noyau est environ 3 700 fois plus lourd, la masse des électrons est négligeable."),
],
bilan=dict(titre="Devoir bilan — L’atome",duree=50,calc=True,exos=[
dict(intro=r"<p>Données : $e=1{,}6\times10^{-19}$ C ; $m_{\text{nucléon}}=1{,}67\times10^{-27}$ kg. On étudie l’atome de cuivre ${}^{63}_{29}\mathrm{Cu}$.</p>",qs=[
 dict(q=r"Donne la composition de cet atome.",pts=2,sol=r"29 protons, $63-29=34$ neutrons, 29 électrons."),
 dict(q=r"Calcule la charge de son noyau.",pts=1.5,sol=r"$Q=29\times1{,}6\times10^{-19}=4{,}6\times10^{-18}$ C."),
 dict(q=r"Calcule la masse de cet atome. Quelle approximation fais-tu ?",pts=2,sol=r"$m\approx63\times1{,}67\times10^{-27}=1{,}05\times10^{-25}$ kg. On néglige la masse des électrons."),
 dict(q=r"Combien d’atomes de cuivre contient une pièce de $1{,}0$ g de cuivre pur ?",pts=1.5,sol=r"$N=\dfrac{1{,}0\times10^{-3}}{1{,}05\times10^{-25}}\approx9{,}5\times10^{21}$ atomes."),
]),
dict(intro=r"<p>Le rayon de l’atome de cuivre vaut $1{,}3\times10^{-10}$ m et celui de son noyau $4{,}8\times10^{-15}$ m.</p>",qs=[
 dict(q=r"Combien de fois l’atome est-il plus grand que son noyau ?",pts=2,sol=r"$\dfrac{1{,}3\times10^{-10}}{4{,}8\times10^{-15}}\approx2{,}7\times10^4$."),
 dict(q=r"Sur une maquette, le noyau est une bille de rayon 1 cm. Quel serait le rayon de l’atome ?",pts=2,sol=r"$2{,}7\times10^4$ cm $=270$ m."),
 dict(q=r"Pourquoi dit-on que la matière a une structure lacunaire ?",pts=2,sol=r"L’atome est essentiellement constitué de vide : le noyau, qui contient presque toute la masse, est des dizaines de milliers de fois plus petit que l’atome."),
]),
dict(intro=r"<p>On considère : ${}^{12}_{6}\mathrm{C}$ ; ${}^{13}_{6}\mathrm{C}$ ; ${}^{14}_{7}\mathrm{N}$ ; ${}^{14}_{6}\mathrm{C}$.</p>",qs=[
 dict(q=r"Lesquels sont des isotopes ? Justifie.",pts=2,sol=r"${}^{12}_{6}\mathrm{C}$, ${}^{13}_{6}\mathrm{C}$ et ${}^{14}_{6}\mathrm{C}$ : même $Z=6$, $A$ différents."),
 dict(q=r"Compare la composition des noyaux de ${}^{14}_{6}\mathrm{C}$ et ${}^{14}_{7}\mathrm{N}$.",pts=2,sol=r"Carbone 14 : 6 protons, 8 neutrons. Azote 14 : 7 protons, 7 neutrons. Même nombre de nucléons, mais ce sont deux éléments différents."),
 dict(q=r"L’ion magnésium $\mathrm{Mg^{2+}}$ provient de l’atome ${}^{24}_{12}\mathrm{Mg}$. Combien a-t-il de protons et d’électrons ?",pts=1.5,sol=r"12 protons et $12-2=10$ électrons."),
 dict(q=r"L’ion $\mathrm{Mg^{2+}}$ appartient-il au même élément que l’atome $\mathrm{Mg}$ ? Pourquoi ?",pts=1.5,sol=r"Oui : il a le même numéro atomique $Z=12$ (seul le nombre d’électrons change)."),
]),
]),
)
