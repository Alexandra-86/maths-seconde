SIN = r"""<div class="g" data-x="-0.6,10.4" data-y="-2.6,3.6" data-r="0.55" data-gx="0.5" data-gy="0.5" data-xl="t (ms)" data-yl="u (V)" data-f="2*Math.sin(2*Math.PI*x/4)||0" data-v="3,2.55,1,2.55,T,1;3,2.55,5,2.55,,1" data-alt="Signal sonore sinusoïdal de période 4 ms et d’amplitude 2 V"></div>"""
TIMBRE = r"""<div class="g" data-x="-0.6,10.4" data-y="-3,3" data-r="0.5" data-gx="0.5" data-gy="0.5" data-xl="t (ms)" data-f="1.6*Math.sin(2*Math.PI*x/4)+0.8*Math.sin(4*Math.PI*x/4)+0.4*Math.sin(6*Math.PI*x/4)||1" data-alt="Signal périodique non sinusoïdal, de même période 4 ms : même note, timbre différent"></div>"""
OSC = r"""<div class="g" data-x="-0.4,10.4" data-y="-2.5,2.5" data-r="0.5" data-gx="1" data-gy="0.5" data-xl="t (ms)" data-yl="u (V)" data-f="1.8*Math.sin(2*Math.PI*x/2)||2" data-alt="Oscillogramme : signal sinusoïdal ; 5 périodes occupent 10 ms"></div>"""

DB = r"""<table><tr><th>dB</th><th>Exemple</th><th>Effet</th></tr>
<tr><td>0</td><td>seuil d’audibilité</td><td>à peine perçu</td></tr>
<tr><td>30</td><td>chuchotement</td><td>calme</td></tr>
<tr><td>60</td><td>conversation</td><td>confortable</td></tr>
<tr><td>85</td><td>rue très animée</td><td><b>seuil de danger</b> (exposition prolongée)</td></tr>
<tr><td>100</td><td>concert, baladeur à fond</td><td>dangereux, même peu de temps</td></tr>
<tr><td>120</td><td>avion au décollage (proche)</td><td><b>seuil de douleur</b></td></tr></table>"""

CH = dict(
id="pcson", part="ondes",
title="Émission et perception d’un son",
sub="Vibration · propagation dans un milieu matériel · vitesse du son · période et fréquence · hauteur et timbre · niveau sonore en dB",
objectifs=[
 "Décrire l’émission d’un son par la vibration d’un objet et le rôle d’une caisse de résonance.",
 "Expliquer le rôle du milieu matériel dans la propagation d’un son (pas de son dans le vide).",
 "Connaître la vitesse du son dans l’air (environ 340 m/s) et calculer $v=\\dfrac{d}{\\Delta t}$.",
 "Définir et mesurer la période $T$ d’un signal périodique ; utiliser $f=\\dfrac1T$.",
 "Relier hauteur et fréquence, timbre et forme du signal ; connaître le domaine audible (20 Hz – 20 kHz).",
 "Exploiter une échelle de niveaux d’intensité sonore (dB) et citer les dangers d’une exposition sonore.",
],
fiche=r"""
<h3>1. Émission et propagation d’un son</h3>
<p>Un son est produit par un objet qui <b>vibre</b> : corde de guitare, membrane de haut-parleur, cordes vocales. Une <b>caisse de résonance</b> (guitare, violon) amplifie le son en faisant vibrer une plus grande surface d’air.</p>
<div class="box def"><b>Propagation</b>Le son se propage de proche en proche grâce aux vibrations des particules d’un <b>milieu matériel</b> (air, eau, solide). Il <b>ne se propage pas dans le vide</b> : dans l’espace, aucun son ne voyage.</div>
<div class="box prop"><b>Vitesse de propagation</b>$$v=\frac{d}{\Delta t}$$ $v$ en m/s, $d$ en m, $\Delta t$ en s. Dans l’air, $v\approx340$ m/s ; dans l’eau, environ $1\,500$ m/s ; dans l’acier, environ $5\,000$ m/s. (La lumière va beaucoup plus vite : $3{,}00\times10^8$ m/s.)</div>
<div class="box ex"><b>L’orage</b>On voit l’éclair puis on entend le tonnerre $3$ s plus tard. La lumière arrive presque instantanément, donc $d=340\times3=1\,020$ m : l’orage est à environ 1 km.</div>

<h3>2. Signal sonore périodique</h3>
<p>Un micro relié à un oscilloscope (ou à un smartphone) transforme le son en tension électrique. Un son musical donne un <b>signal périodique</b> : un motif qui se répète.</p>
""" + SIN + r"""
<div class="box def"><b>Période et fréquence</b>La <b>période</b> $T$ (en s) est la durée d’un motif. La <b>fréquence</b> $f$ (en hertz, Hz) est le nombre de motifs par seconde :
$$f=\frac{1}{T}$$ Ici $T=4$ ms $=0{,}004$ s, donc $f=\dfrac{1}{0{,}004}=250$ Hz.</div>
<div class="box conseil"><b>Mesurer précisément</b>Mesure la durée de <b>plusieurs</b> périodes puis divise : 5 périodes en 10 ms donnent $T=2$ ms.</div>

<h3>3. Hauteur, timbre et domaine audible</h3>
<ul><li>La <b>hauteur</b> d’un son est liée à sa fréquence : plus $f$ est grande, plus le son est <b>aigu</b> ; plus elle est petite, plus il est <b>grave</b>. Le la du diapason : 440 Hz.</li>
<li>Le <b>timbre</b> dépend de la <b>forme</b> du signal : un piano et une flûte jouant la même note ont la même fréquence mais des signaux de formes différentes.</li></ul>
""" + TIMBRE + r"""
<div class="box retenir"><b>Domaine audible</b>L’oreille humaine perçoit les sons de <b>20 Hz à 20 000 Hz</b> (20 kHz). En dessous : <b>infrasons</b> ; au-dessus : <b>ultrasons</b> (échographie, sonar, chauves-souris, dauphins).</div>

<h3>4. Perception : intensité et niveau sonore</h3>
<p>Un son transporte de l’énergie. Son <b>intensité sonore</b> $I$ s’exprime en W/m². On utilise plutôt le <b>niveau d’intensité sonore</b> $L$, en <b>décibels</b> (dB), mesuré avec un sonomètre. L’échelle des décibels n’est pas proportionnelle : deux sources identiques n’ajoutent que 3 dB.</p>
""" + DB + r"""
<div class="box piege"><b>Protéger son audition</b>Au-delà de 85 dB, l’exposition prolongée abîme l’oreille interne (acouphènes, surdité), de façon irréversible. Se protéger : baisser le volume, s’éloigner des enceintes, porter des bouchons d’oreille, faire des pauses.</div>
""",
pieges=[
 r"Convertis les ms en s avant de calculer $f$ : $T=2$ ms $=0{,}002$ s, donc $f=500$ Hz (et non $0{,}5$).",
 r"Pour un écho ou un sonar, le son fait l’<b>aller-retour</b> : la distance à l’obstacle est $\dfrac{v\times\Delta t}{2}$.",
 r"Le son ne se propage pas dans le vide, mais la lumière, si.",
 r"Hauteur (aigu/grave) ↔ fréquence ; niveau sonore (fort/faible) ↔ intensité ; timbre ↔ forme du signal. Ne les mélange pas.",
],
methodes=[
dict(t="Lire une période sur un oscillogramme", html=r"""
""" + OSC + r"""
<div class="step"><span>1</span><div>Repère un motif qui se répète et compte plusieurs motifs : ici 5 périodes entre 0 et 10 ms.</div></div>
<div class="step"><span>2</span><div>$T=\dfrac{10}{5}=2$ ms $=0{,}002$ s.</div></div>
<div class="step"><span>3</span><div>$f=\dfrac{1}{T}=\dfrac{1}{0{,}002}=500$ Hz.</div></div>
"""),
dict(t="Calculer une distance ou une durée de propagation", html=r"""
<div class="box ex"><b>Exemple : sonar</b>Un sonar envoie des ultrasons vers le fond ; l’écho revient après $0{,}40$ s. Dans l’eau, $v=1\,500$ m/s. Distance parcourue : $1\,500\times0{,}40=600$ m (aller-retour), donc profondeur $=300$ m.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Le son ne peut pas se propager :",opts=["dans le vide","dans l’eau","dans l’air","dans un mur"],a=0,sol=r"Le son a besoin d’un milieu matériel."),
dict(lvl=1,type="num",q=r"Un signal a une période $T=2$ ms. Calcule sa fréquence.",a=500,unit="Hz",sol=r"$T=0{,}002$ s ; $f=\dfrac{1}{0{,}002}=500$ Hz."),
dict(lvl=1,type="qcm",q=r"Le domaine des sons audibles par l’humain s’étend :",opts=["de 20 Hz à 20 kHz","de 0 à 20 Hz","de 20 kHz à 200 kHz","de 340 Hz à 1 500 Hz"],a=0,sol=r"De 20 Hz à 20 000 Hz."),
dict(lvl=1,type="vf",q=r"Un son de fréquence $30$ kHz est audible par l’oreille humaine.",a=False,sol=r"Faux : $30$ kHz $>20$ kHz, c’est un ultrason."),
dict(lvl=2,type="num",q=r"Pendant un orage, on entend le tonnerre $4{,}0$ s après l’éclair. À quelle distance est l’orage ? ($v_{son}=340$ m/s)",a=1360,unit="m",sol=r"$d=v\times\Delta t=340\times4{,}0=1\,360$ m (la lumière arrive quasi instantanément)."),
dict(lvl=2,type="num",q=r"Calcule la période, en ms, du la du diapason ($f=440$ Hz).",a=2.27,tol=0.02,unit="ms",sol=r"$T=\dfrac{1}{440}\approx0{,}00227$ s $\approx2{,}27$ ms."),
dict(lvl=2,type="qcm",q=r"Sur cet oscillogramme, quelle est la fréquence du signal ?"+OSC,opts=["500 Hz","200 Hz","2 Hz","5 Hz"],a=0,sol=r"5 périodes en 10 ms : $T=2$ ms, $f=\dfrac{1}{0{,}002}=500$ Hz."),
dict(lvl=2,type="qcm",q=r"Un violon et une trompette jouent la même note. Ce qui permet de les distinguer, c’est :",opts=["le timbre (forme du signal)","la fréquence","la vitesse du son","la période"],a=0,sol=r"Même note = même fréquence. Le timbre, lié à la forme du signal, est différent."),
dict(lvl=2,type="qcm",q=r"Un son plus aigu qu’un autre a :",opts=["une fréquence plus grande","une période plus grande","une amplitude plus grande","un niveau sonore plus grand"],a=0,sol=r"Aigu = haute fréquence (donc petite période)."),
dict(lvl=2,type="qcm",q=r"Un concert atteint $100$ dB. Que faut-il retenir ?",opts=["c’est au-dessus du seuil de danger : il faut se protéger","c’est sans danger en dessous de 120 dB","c’est le niveau d’une conversation","le niveau en dB ne joue aucun rôle"],a=0,sol=r"Le seuil de danger est vers 85 dB : à 100 dB, bouchons d’oreille, pauses et distance aux enceintes."),
dict(lvl=3,type="num",q=r"Deux micros sont distants de $1{,}70$ m. Un claquement atteint le second $5{,}0$ ms après le premier. Calcule la vitesse du son.",a=340,unit="m/s",sol=r"$v=\dfrac{1{,}70}{0{,}0050}=340$ m/s."),
dict(lvl=3,type="num",q=r"Un sonar reçoit l’écho du fond $0{,}40$ s après l’émission. Quelle est la profondeur ? ($v_{eau}=1\,500$ m/s)",a=300,unit="m",sol=r"Aller-retour : $1\,500\times0{,}40=600$ m ; profondeur $=\dfrac{600}{2}=300$ m."),
dict(lvl=3,type="open",q=r"Sur la Lune, deux astronautes à un mètre l’un de l’autre ne s’entendent pas parler directement. Explique pourquoi, et comment ils communiquent.",sol=r"Il n’y a pas d’atmosphère sur la Lune : c’est le vide, et le son a besoin d’un milieu matériel pour se propager. Ils communiquent par radio (ondes électromagnétiques, qui se propagent dans le vide). Ils s’entendraient en collant leurs casques : le son passerait par la matière des casques."),
],
bilan=dict(titre="Devoir bilan — Le son",duree=50,calc=True,exos=[
dict(intro=r"<p>Un haut-parleur relié à un générateur émet un son. Un micro relié à un oscilloscope donne l’oscillogramme ci-dessous.</p>"+OSC,qs=[
 dict(q=r"Explique comment le haut-parleur produit le son et comment celui-ci parvient au micro.",pts=2,sol=r"La membrane du haut-parleur vibre et met en vibration l’air voisin ; la vibration se propage de proche en proche dans l’air jusqu’au micro."),
 dict(q=r"Détermine la période $T$ du signal, en expliquant ta méthode.",pts=2,sol=r"5 périodes occupent 10 ms : $T=2$ ms $=2\times10^{-3}$ s."),
 dict(q=r"Calcule la fréquence $f$. Ce son est-il audible ?",pts=1.5,sol=r"$f=\dfrac{1}{0{,}002}=500$ Hz, compris entre 20 Hz et 20 kHz : audible."),
 dict(q=r"On augmente la fréquence du générateur. Comment le son est-il perçu ? Comment évolue la période ?",pts=1.5,sol=r"Le son devient plus aigu ; la période diminue."),
]),
dict(intro=r"<p>Pour mesurer la vitesse du son, on place deux micros alignés avec une source et on mesure le décalage $\Delta t$ entre leurs signaux pour différentes distances $d$ entre les micros.</p><table><tr><th>$d$ (m)</th><td>0,50</td><td>1,00</td><td>1,50</td><td>2,00</td></tr><tr><th>$\Delta t$ (ms)</th><td>1,47</td><td>2,94</td><td>4,41</td><td>5,88</td></tr></table>",qs=[
 dict(q=r"Calcule la vitesse du son pour $d=1{,}00$ m.",pts=2,sol=r"$v=\dfrac{1{,}00}{2{,}94\times10^{-3}}\approx340$ m/s."),
 dict(q=r"Vérifie que $\Delta t$ est proportionnel à $d$. Que peut-on en conclure ?",pts=2,sol=r"$\dfrac{d}{\Delta t}$ vaut toujours environ 340 m/s : la vitesse du son est constante dans l’air (à température donnée)."),
 dict(q=r"Combien de temps met le son pour parcourir $34$ m ?",pts=1.5,sol=r"$\Delta t=\dfrac{d}{v}=\dfrac{34}{340}=0{,}10$ s."),
 dict(q=r"On refait l’expérience dans l’eau. Les décalages seront-ils plus grands ou plus petits ? Justifie.",pts=1.5,sol=r"Plus petits : le son va plus vite dans l’eau (environ 1 500 m/s)."),
]),
dict(intro=r"<p>Échelle de niveaux sonores :</p>"+DB+r"<p>Léa écoute de la musique au casque à $95$ dB pendant 2 heures par jour.</p>",qs=[
 dict(q=r"Quel appareil mesure un niveau d’intensité sonore ? Quelle est son unité ?",pts=2,sol=r"Un sonomètre ; le décibel (dB)."),
 dict(q=r"Léa prend-elle un risque ? Justifie avec l’échelle.",pts=2,sol=r"Oui : 95 dB dépasse le seuil de danger (85 dB) et l’exposition est longue. Risque d’acouphènes et de perte d’audition définitive."),
 dict(q=r"Propose deux gestes pour protéger son audition.",pts=2,sol=r"Baisser le volume (sous 85 dB), limiter la durée et faire des pauses, s’éloigner des enceintes en concert, porter des bouchons d’oreille."),
]),
]),
)
