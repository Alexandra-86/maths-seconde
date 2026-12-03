from _pc import svg

DATA = [1.52, 1.49, 1.55, 1.50, 1.53, 1.48, 1.51, 1.54, 1.50, 1.52]


def _histo():
    vals = [1.48, 1.49, 1.50, 1.51, 1.52, 1.53, 1.54, 1.55]
    cnt = {v: DATA.count(v) for v in vals}
    W, H, x0, y0, bw, uh = 420, 220, 50, 180, 42, 60
    b = ""
    for k in range(0, 3):
        y = y0 - k * uh
        b += f'<line x1="{x0}" x2="{x0 + bw * len(vals) + 6}" y1="{y}" y2="{y}" stroke="var(--grid)"/>'
        b += f'<text x="{x0 - 8}" y="{y + 5}" text-anchor="end" font-size="13" fill="var(--mut)">{k}</text>'
    for i, v in enumerate(vals):
        h = cnt[v] * uh
        x = x0 + 3 + i * bw
        if h:
            b += f'<rect x="{x}" y="{y0 - h}" width="{bw - 6}" height="{h}" fill="var(--teal)" opacity=".85"/>'
        b += f'<text x="{x + (bw - 6) / 2}" y="{y0 + 18}" text-anchor="middle" font-size="12" fill="var(--ink)">{str(v).replace(".", ",").ljust(4, "0")}</text>'
    b += f'<line x1="{x0}" x2="{x0 + bw * len(vals) + 6}" y1="{y0}" y2="{y0}" stroke="var(--ink)" stroke-width="1.5"/>'
    b += f'<text x="{x0 + bw * len(vals)}" y="{y0 + 36}" text-anchor="end" font-size="13" font-weight="600" fill="var(--ink)">T (s)</text>'
    b += f'<text x="{x0 - 30}" y="16" font-size="13" font-weight="600" fill="var(--ink)">effectif</text>'
    return svg(W, H, b, "Histogramme des 10 mesures de la période du pendule, centrées autour de 1,51 s", 420)


HISTO = _histo()
def _rows(head, lab, vals, fmt):
    out = ""
    for k in range(0, len(vals), 5):
        part = vals[k:k + 5]
        out += ("<table><tr><th>" + head + "</th>" + "".join(f"<td>{k + i + 1 if head == 'Mesure' else 'ABCDEFGH'[k + i]}</td>" for i in range(len(part)))
                + "</tr><tr><th>" + lab + "</th>" + "".join(f"<td>{fmt(v)}</td>" for v in part) + "</tr></table>")
    return out


TAB = _rows("Mesure", "$T$ (s)", DATA, lambda v: str(v).replace('.', ',').ljust(4, '0'))
SON = _rows("Élève", "$v$ (m/s)", [336, 342, 339, 345, 338, 341, 344, 335], str)

CH = dict(
id="pcmesures", part="mesures",
title="Mesures et incertitudes",
sub="Variabilité de la mesure · moyenne et écart-type · histogramme · incertitude-type · écriture d’un résultat · chiffres significatifs · valeur de référence",
objectifs=[
 "Expliquer pourquoi des mesures répétées d’une même grandeur donnent des valeurs différentes (variabilité).",
 "Exploiter une série de mesures : histogramme, moyenne, écart-type (calculatrice, tableur ou Python).",
 "Comprendre la signification d’une incertitude-type et l’évaluer par une approche statistique : $u=\\dfrac{\\sigma}{\\sqrt n}$.",
 "Écrire un résultat avec un nombre adapté de chiffres significatifs.",
 "Comparer un résultat à une valeur de référence.",
],
fiche=r"""
<h3>1. La variabilité de la mesure</h3>
<p>Si dix élèves mesurent la période d’un même pendule au chronomètre, ils n’obtiennent pas tous la même valeur. Les causes : l’<b>instrument</b> (précision, réglage), l’<b>opérateur</b> (temps de réaction, lecture), les <b>conditions</b> de l’expérience. On ne connaît jamais la « vraie » valeur : on l’estime.</p>
""" + TAB + HISTO + r"""

<h3>2. Moyenne et écart-type</h3>
<div class="box def"><b>Deux paramètres</b>
<ul><li>La <b>moyenne</b> $\overline{x}$ est la meilleure estimation de la grandeur : $\overline{x}=\dfrac{x_1+x_2+\dots+x_n}{n}$.</li>
<li>L’<b>écart-type</b> $\sigma$ mesure la <b>dispersion</b> des valeurs autour de la moyenne. On le calcule avec la calculatrice (mode statistiques, $\sigma_{n-1}$ ou $s$), un tableur (ECARTYPE) ou Python.</li></ul></div>
<p>Pour les 10 mesures : $\overline{T}=1{,}514$ s et $\sigma\approx0{,}022$ s.</p>

<h3>3. Incertitude-type</h3>
<div class="box def"><b>Incertitude-type</b>L’<b>incertitude-type</b> $u(x)$ indique la marge d’erreur de l’estimation. Pour une série de $n$ mesures indépendantes :
$$u(\overline{x})=\frac{\sigma}{\sqrt{n}}$$ Ici $u(T)=\dfrac{0{,}022}{\sqrt{10}}\approx0{,}007$ s. Plus on fait de mesures, plus l’incertitude est petite.</div>

<h3>4. Écrire un résultat</h3>
<div class="box retenir"><b>Règle d’écriture</b>On garde <b>1 ou 2 chiffres significatifs</b> pour l’incertitude-type, et on arrondit la moyenne <b>au même rang</b> que l’incertitude :
$$T=1{,}514\ \text{s}\quad\text{avec}\quad u(T)=0{,}007\ \text{s}$$ </div>
<div class="box def"><b>Chiffres significatifs</b>Ce sont tous les chiffres écrits, sauf les zéros placés à gauche. $0{,}0250$ a 3 chiffres significatifs (2, 5, 0) ; $3{,}0\times10^8$ en a 2. Un résultat de multiplication ou de division garde autant de chiffres significatifs que la donnée qui en a le moins.</div>

<h3>5. Comparer à une valeur de référence</h3>
<p>On compare l’écart $|\overline{x}-x_{\text{réf}}|$ à l’incertitude-type. Si l’écart est inférieur à environ <b>deux incertitudes-types</b>, le résultat est <b>compatible</b> avec la référence. Sinon, on cherche une cause : erreur de protocole, instrument mal réglé…</p>
<div class="box ex"><b>Exemple</b>On mesure $g=9{,}74$ m/s² avec $u(g)=0{,}05$ m/s². Référence : $9{,}81$ m/s². Écart : $0{,}07<2\times0{,}05=0{,}10$ : compatible.</div>

<h3>6. Avec Python</h3>
<pre><code>from statistics import mean, stdev
T = [1.52, 1.49, 1.55, 1.50, 1.53,
     1.48, 1.51, 1.54, 1.50, 1.52]
m = mean(T)            # moyenne
s = stdev(T)           # écart-type
u = s / len(T)**0.5    # incertitude-type
print(m, s, u)
# affiche 1.514  0.0222...  0.0070...</code></pre>
""",
pieges=[
 r"Ne recopie pas les 10 chiffres de la calculatrice : l’incertitude fixe le nombre de décimales du résultat.",
 r"Les zéros à gauche ne sont pas significatifs ($0{,}05$ : 1 chiffre significatif), mais ceux de droite le sont ($2{,}50$ : 3 chiffres significatifs).",
 r"$u=\dfrac{\sigma}{\sqrt n}$ : on divise par la <b>racine</b> du nombre de mesures, pas par $n$.",
 r"Écart-type (dispersion des mesures) et incertitude-type (précision de la moyenne) ne sont pas la même chose.",
],
methodes=[
dict(t="Exploiter une série de mesures", html=r"""
<div class="step"><span>1</span><div>Entre les valeurs dans la calculatrice (mode statistiques), un tableur ou Python.</div></div>
<div class="step"><span>2</span><div>Relève la moyenne $\overline{x}$ et l’écart-type $\sigma$.</div></div>
<div class="step"><span>3</span><div>Calcule $u=\dfrac{\sigma}{\sqrt n}$ et arrondis-la à 1 ou 2 chiffres significatifs.</div></div>
<div class="step"><span>4</span><div>Arrondis la moyenne au même rang et écris : $x=\dots$ avec $u(x)=\dots$ (unités !).</div></div>
<div class="box ex"><b>Exemple</b>8 mesures de la vitesse du son : $\overline{v}=340{,}0$ m/s, $\sigma=3{,}6$ m/s. $u=\dfrac{3{,}6}{\sqrt8}\approx1{,}3$ m/s. Résultat : $v=340{,}0$ m/s avec $u(v)=1{,}3$ m/s.</div>
"""),
dict(t="Arrondir avec les chiffres significatifs", html=r"""
<div class="box ex"><b>Exemple</b>$\rho=\dfrac{m}{V}=\dfrac{25{,}4\ \text{g}}{10{,}0\ \text{mL}}$ : les deux données ont 3 chiffres significatifs, donc $\rho=2{,}54$ g/mL.<br>$2{,}5\times3{,}14159=7{,}853\dots$ : 2 chiffres significatifs pour $2{,}5$, donc on écrit $7{,}9$.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Dix élèves mesurent la même durée et trouvent des valeurs différentes. Pourquoi ?",opts=["à cause de la variabilité (instrument, opérateur, conditions)","parce qu’au moins neuf élèves se sont trompés","parce que la durée change à chaque fois","c’est impossible"],a=0,sol=r"Toute mesure présente une variabilité ; c’est normal."),
dict(lvl=1,type="num",q=r"Calcule la moyenne des mesures : $12{,}1$ ; $12{,}3$ ; $12{,}0$ ; $12{,}4$ ; $12{,}2$.",a=12.2,unit="",sol=r"$\dfrac{12{,}1+12{,}3+12{,}0+12{,}4+12{,}2}{5}=\dfrac{61{,}0}{5}=12{,}2$."),
dict(lvl=1,type="qcm",q=r"Combien de chiffres significatifs compte $0{,}0250$ ?",opts=["3","4","5","2"],a=0,sol=r"Les zéros de gauche ne comptent pas ; restent 2, 5 et 0."),
dict(lvl=1,type="qcm",q=r"L’écart-type d’une série de mesures renseigne sur :",opts=["la dispersion des valeurs","la valeur la plus fréquente","la plus grande valeur","le nombre de mesures"],a=0,sol=r"Plus $\sigma$ est grand, plus les valeurs sont dispersées."),
dict(lvl=2,type="num",q=r"Une série de $16$ mesures a un écart-type $\sigma=0{,}20$ s. Calcule l’incertitude-type sur la moyenne.",a=0.05,unit="s",sol=r"$u=\dfrac{0{,}20}{\sqrt{16}}=\dfrac{0{,}20}{4}=0{,}05$ s."),
dict(lvl=2,type="qcm",q=r"La calculatrice donne $\overline{g}=9{,}81372$ m/s² et $u(g)=0{,}04$ m/s². Quelle écriture est correcte ?",opts=[r"$g=9{,}81$ m/s² avec $u(g)=0{,}04$ m/s²",r"$g=9{,}81372$ m/s² avec $u(g)=0{,}04$ m/s²",r"$g=9{,}8$ m/s² avec $u(g)=0{,}04$ m/s²",r"$g=10$ m/s² avec $u(g)=0{,}04$ m/s²"],a=0,sol=r"L’incertitude porte sur les centièmes : on arrondit la moyenne au centième."),
dict(lvl=2,type="num",q=r"Calcule $2{,}5\times3{,}14159$ et donne le résultat avec le bon nombre de chiffres significatifs.",a=7.9,unit="",sol=r"$7{,}853\dots$ ; $2{,}5$ n’a que 2 chiffres significatifs, donc $7{,}9$."),
dict(lvl=2,type="qcm",q=r"Deux séries de mesures ont la même moyenne, mais les valeurs de la série B sont beaucoup plus étalées. Alors :",opts=["l’écart-type de B est plus grand","l’écart-type de A est plus grand","les écarts-types sont égaux"],a=0,sol=r"Plus de dispersion = écart-type plus grand."),
dict(lvl=2,type="qcm",q=r"On mesure $g=9{,}74$ m/s² avec $u(g)=0{,}05$ m/s². Référence : $9{,}81$ m/s². Le résultat est :",opts=["compatible, car l’écart (0,07) est inférieur à 2u (0,10)","incompatible, car 9,74 ≠ 9,81","compatible, car l’écart est inférieur à u"],a=0,sol=r"$|9{,}74-9{,}81|=0{,}07<2\times0{,}05$ : compatible."),
dict(lvl=3,type="num",q=r"Calcule la moyenne de ces 10 mesures de la période d’un pendule (en s)."+TAB,a=1.514,tol=0.001,unit="s",sol=r"Somme $=15{,}14$ s ; $\overline{T}=\dfrac{15{,}14}{10}=1{,}514$ s."),
dict(lvl=3,type="num",q=r"Pour ces mesures, l’écart-type vaut $\sigma=0{,}022$ s ($n=10$). Calcule l’incertitude-type sur la moyenne.",a=0.007,tol=0.0006,unit="s",sol=r"$u=\dfrac{0{,}022}{\sqrt{10}}\approx0{,}007$ s."),
dict(lvl=3,type="qcm",q=r"Comment diminuer l’incertitude-type sur la moyenne d’une série de mesures ?",opts=["augmenter le nombre de mesures","diminuer le nombre de mesures","garder plus de décimales dans le résultat","choisir uniquement les valeurs proches de la moyenne"],a=0,sol=r"$u=\dfrac{\sigma}{\sqrt n}$ diminue quand $n$ augmente (on peut aussi utiliser un instrument plus précis). Trier les valeurs serait tricher !"),
dict(lvl=3,type="open",q=r"À quoi sert un histogramme pour une série de mesures ? Que peut-on y lire ?",sol=r"Il montre la répartition des valeurs : on voit autour de quelle valeur elles se regroupent (proche de la moyenne) et si elles sont très ou peu dispersées. On repère aussi une valeur aberrante, très éloignée des autres."),
],
bilan=dict(titre="Devoir bilan — Mesures et incertitudes",duree=50,calc=True,exos=[
dict(intro=r"<p>Huit élèves mesurent la vitesse du son dans l’air :</p>"+SON,qs=[
 dict(q=r"Pourquoi les élèves n’obtiennent-ils pas tous la même valeur ?",pts=1.5,sol=r"Variabilité de la mesure : instruments, temps de réaction, positionnement des micros, lecture…"),
 dict(q=r"Calcule la moyenne $\overline{v}$.",pts=1.5,sol=r"$\overline{v}=\dfrac{2\,720}{8}=340{,}0$ m/s."),
 dict(q=r"L’écart-type vaut $\sigma=3{,}6$ m/s. Calcule l’incertitude-type $u(v)$.",pts=2,sol=r"$u=\dfrac{3{,}6}{\sqrt8}\approx1{,}3$ m/s."),
 dict(q=r"Écris correctement le résultat de la mesure.",pts=1.5,sol=r"$v=340{,}0$ m/s avec $u(v)=1{,}3$ m/s."),
 dict(q=r"La valeur de référence à la température de la salle est $342$ m/s. Le résultat est-il compatible ?",pts=1.5,sol=r"Écart : $|340{,}0-342|=2{,}0$ m/s $<2\times1{,}3=2{,}6$ m/s : compatible."),
]),
dict(intro=r"<p>Un cube de métal a une masse $m=25{,}4$ g et un volume $V=10{,}0$ mL.</p>",qs=[
 dict(q=r"Combien de chiffres significatifs comportent $m$ et $V$ ?",pts=2,sol=r"3 chacune."),
 dict(q=r"Calcule la masse volumique en g/mL avec le bon nombre de chiffres significatifs.",pts=2,sol=r"$\rho=\dfrac{25{,}4}{10{,}0}=2{,}54$ g/mL."),
 dict(q=r"Exprime-la en kg/m³ en écriture scientifique.",pts=2,sol=r"$2{,}54$ g/mL $=2{,}54\times10^3$ kg/m³."),
]),
dict(intro=r"<p>On pèse 10 fois une masse marquée de référence $50{,}00$ g avec deux balances. Balance A : $\overline{m}=50{,}1$ g, $\sigma=0{,}3$ g. Balance B : $\overline{m}=50{,}01$ g, $\sigma=0{,}02$ g.</p>",qs=[
 dict(q=r"Quelle balance donne les mesures les moins dispersées ? Justifie.",pts=2,sol=r"La balance B : son écart-type est beaucoup plus petit."),
 dict(q=r"Calcule l’incertitude-type pour chaque balance.",pts=2,sol=r"$u_A=\dfrac{0{,}3}{\sqrt{10}}\approx0{,}1$ g ; $u_B=\dfrac{0{,}02}{\sqrt{10}}\approx0{,}006$ g."),
 dict(q=r"Les deux résultats sont-ils compatibles avec la valeur de référence ?",pts=2,sol=r"A : écart $0{,}1\leqslant2\times0{,}1$ : compatible. B : écart $0{,}01\leqslant2\times0{,}006=0{,}012$ : compatible, et bien plus précis."),
]),
]),
)
