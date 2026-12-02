CH = dict(
id="nombres", part="nombres",
title="Ensembles de nombres et intervalles",
sub="ℕ, ℤ, 𝔻, ℚ, ℝ · intervalles · valeur absolue · encadrements et arrondis",
objectifs=[
 "Dire à quels ensembles appartient un nombre (ℕ, ℤ, 𝔻, ℚ, ℝ) et trouver le plus petit.",
 "Connaître les démonstrations : $\\frac{1}{3}$ n’est pas décimal ; $\\sqrt{2}$ est irrationnel.",
 "Lire, noter et représenter un intervalle ; passer d’une inégalité à un intervalle et inversement.",
 "Trouver l’intersection et la réunion de deux intervalles.",
 "Utiliser la valeur absolue comme une distance et résoudre $|x-a|\\le r$.",
 "Encadrer un nombre par des décimaux et arrondir avec un nombre de chiffres significatifs adapté.",
],
fiche=r"""
<h3>1. Les ensembles de nombres</h3>
<div class="box def"><b>Définitions</b>
<ul>
<li>$\mathbb{N}$ : les <b>entiers naturels</b> $0\,;1\,;2\,;3\,;\dots$</li>
<li>$\mathbb{Z}$ : les <b>entiers relatifs</b> $\dots\,;-2\,;-1\,;0\,;1\,;2\,;\dots$</li>
<li>$\mathbb{D}$ : les <b>décimaux</b>, qui s’écrivent avec un nombre <b>fini</b> de chiffres après la virgule. Ce sont les nombres de la forme $\dfrac{a}{10^n}$ avec $a\in\mathbb{Z}$ et $n\in\mathbb{N}$. Exemples : $-2{,}75$ ; $0{,}001$ ; $\frac{7}{4}=1{,}75$.</li>
<li>$\mathbb{Q}$ : les <b>rationnels</b>, qui s’écrivent comme un quotient $\dfrac{a}{b}$ avec $a\in\mathbb{Z}$ et $b\in\mathbb{Z}$, $b\neq0$. Exemple : $\frac{1}{3}=0{,}333\dots$</li>
<li>$\mathbb{R}$ : les <b>réels</b>, tous les nombres de la droite graduée. Ceux qui ne sont pas rationnels sont dits <b>irrationnels</b> : $\sqrt{2}$, $\sqrt{3}$, $\pi$…</li>
</ul></div>
<svg viewBox="0 0 520 250" role="img" aria-label="Ensembles emboîtés N dans Z dans D dans Q dans R" style="width:100%;max-width:520px;display:block;margin:10px auto" font-family="Lexend,sans-serif">
<rect x="4" y="4" width="512" height="242" rx="18" fill="none" stroke="var(--slate)" stroke-width="2"/>
<rect x="24" y="34" width="372" height="204" rx="16" fill="none" stroke="var(--amber)" stroke-width="2"/>
<rect x="42" y="64" width="250" height="166" rx="14" fill="none" stroke="var(--teal)" stroke-width="2"/>
<rect x="60" y="94" width="140" height="128" rx="12" fill="none" stroke="var(--red)" stroke-width="2"/>
<rect x="76" y="124" width="84" height="90" rx="10" fill="none" stroke="var(--blue)" stroke-width="2"/>
<g font-size="18" font-weight="700"><text x="490" y="30" fill="var(--slate)">ℝ</text><text x="372" y="58" fill="var(--amber)">ℚ</text><text x="268" y="88" fill="var(--teal)">𝔻</text><text x="178" y="118" fill="var(--red)">ℤ</text><text x="136" y="146" fill="var(--blue)">ℕ</text></g>
<g font-size="14" fill="var(--ink)"><text x="88" y="172">0 ; 7</text><text x="88" y="196">√16</text><text x="166" y="170">−3</text><text x="208" y="150">2,5</text><text x="210" y="196">−0,04</text><text x="306" y="140">1/3</text><text x="306" y="186">−2/7</text><text x="418" y="120">√2</text><text x="418" y="170">π</text><text x="440" y="210">√5</text></g>
</svg>
<div class="box retenir"><b>À retenir</b>$\mathbb{N}\subset\mathbb{Z}\subset\mathbb{D}\subset\mathbb{Q}\subset\mathbb{R}$ : chaque ensemble est inclus dans le suivant. Un entier comme $7$ appartient donc aussi à $\mathbb{Z}$, $\mathbb{D}$, $\mathbb{Q}$ et $\mathbb{R}$.</div>
<details class="demo"><summary>Démonstration : $\frac{1}{3}$ n’est pas un nombre décimal</summary>
<p>Raisonnons <b>par l’absurde</b> : supposons que $\frac13$ soit décimal. Il s’écrirait $\frac13=\frac{a}{10^n}$ avec $a$ entier. Alors $3a=10^n$, donc $10^n$ serait un multiple de 3.</p>
<p>Or la somme des chiffres de $10^n=100\dots0$ vaut $1$, qui n’est pas un multiple de 3 : $10^n$ n’est pas divisible par 3. C’est absurde, donc $\frac13$ n’est pas décimal.</p></details>
<details class="demo"><summary>Démonstration : $\sqrt{2}$ est irrationnel</summary>
<p>Par l’absurde, supposons $\sqrt2=\frac{p}{q}$ avec $p,q$ entiers positifs et la fraction <b>irréductible</b>.</p>
<p>En élevant au carré : $2=\frac{p^2}{q^2}$, donc $p^2=2q^2$ : $p^2$ est pair, donc $p$ est pair (le carré d’un impair est impair). On écrit $p=2k$.</p>
<p>Alors $4k^2=2q^2$, soit $q^2=2k^2$ : $q^2$ est pair donc $q$ est pair.</p>
<p>$p$ et $q$ sont tous les deux pairs : la fraction se simplifie par 2, ce qui contredit « irréductible ». Donc $\sqrt2$ est irrationnel.</p></details>

<h3>2. Les intervalles</h3>
<p>Un intervalle est l’ensemble des réels compris entre deux bornes. Le crochet est <b>tourné vers le nombre</b> quand la borne est incluse, et <b>tourné vers l’extérieur</b> quand elle est exclue.</p>
<div class="box ex"><b>Exemples</b>
<p>$-2\le x\le 3 \iff x\in[-2\,;3]$ (bornes incluses)</p><div class="nl" data-i="-2,3,[,]"></div>
<p>$1< x\le 4 \iff x\in\,]1\,;4]$ ($1$ exclu, $4$ inclus)</p><div class="nl" data-i="1,4,],]"></div>
<p>$x\ge 2 \iff x\in[2\,;+\infty[$</p><div class="nl" data-i="2,+inf,[,["></div>
<p>$x< -1 \iff x\in\,]-\infty\,;-1[$</p><div class="nl" data-i="-inf,-1,],["></div></div>
<div class="box retenir"><b>À retenir</b>Du côté de $+\infty$ ou $-\infty$, le crochet est <b>toujours ouvert</b> : l’infini n’est pas un nombre. $\mathbb{R}=\,]-\infty\,;+\infty[$.</div>
<div class="box def"><b>Intersection et réunion</b>
<ul><li>$I\cap J$ (« $I$ inter $J$ ») : les nombres qui sont dans $I$ <b>et</b> dans $J$.</li>
<li>$I\cup J$ (« $I$ union $J$ ») : les nombres qui sont dans $I$ <b>ou</b> dans $J$ (au moins l’un des deux).</li></ul></div>

<h3>3. La valeur absolue</h3>
<div class="box def"><b>Définition</b>La valeur absolue d’un réel $x$, notée $|x|$, est sa <b>distance à zéro</b>.
$$|x|=\begin{cases}x & \text{si } x\ge0\\ -x & \text{si } x<0\end{cases}$$
Exemples : $|5|=5$ ; $|-5|=5$ ; $|0|=0$. Une valeur absolue est toujours positive ou nulle.</div>
<div class="box prop"><b>Propriétés</b>
<ul><li>$|a-b|$ est la <b>distance</b> entre $a$ et $b$ sur la droite graduée. Exemple : la distance entre $-2$ et $5$ est $|5-(-2)|=7$.</li>
<li>Pour $r\ge0$ : $$|x-a|\le r \iff a-r\le x\le a+r$$ autrement dit $x\in[a-r\,;a+r]$.</li>
<li>Pour tout réel $a$ : $\sqrt{a^2}=|a|$.</li></ul></div>
<div class="box ex"><b>Exemple</b>$|x-3|\le2$ : les $x$ à distance au plus 2 de 3, donc $x\in[1\,;5]$.<div class="nl" data-i="1,5,[,]"></div></div>

<h3>4. Encadrer et arrondir</h3>
<p>Un <b>encadrement d’amplitude $10^{-2}$</b> de $\sqrt2$ est $1{,}41<\sqrt2<1{,}42$ (les bornes diffèrent de $0{,}01$).</p>
<p>Les <b>chiffres significatifs</b> se comptent à partir du premier chiffre non nul : $0{,}004\,517$ arrondi à 2 chiffres significatifs donne $0{,}004\,5$. On choisit la précision selon le contexte (en physique, comme les données de l’énoncé).</p>
""",
pieges=[
 r"$-\infty$ et $+\infty$ ne sont pas des nombres : le crochet est toujours ouvert de leur côté. On n’écrit jamais $[2\,;+\infty]$.",
 r"$|x+1|$ est la distance entre $x$ et $-1$ (car $x+1=x-(-1)$), et non la distance entre $x$ et $1$.",
 r"$0{,}333$ n’est pas égal à $\frac13$, c’est une valeur approchée. De même $3{,}14\neq\pi$.",
 r"« Appartenir à » ne veut pas dire « seulement » : $4\in\mathbb{N}$ mais aussi $4\in\mathbb{R}$. Si on demande le <b>plus petit</b> ensemble, il faut simplifier le nombre d’abord ($\sqrt{16}=4\in\mathbb{N}$).",
 r"Dans un intervalle, la plus petite borne s’écrit à gauche : $[5\,;2]$ n’a pas de sens.",
],
methodes=[
dict(t="Trouver le plus petit ensemble d’un nombre", html=r"""
<div class="step"><span>1</span><div><b>Simplifie</b> le nombre au maximum : calcule les racines, simplifie les fractions.</div></div>
<div class="step"><span>2</span><div>Pose-toi les questions dans l’ordre : entier positif ? entier ? nombre fini de décimales ? fraction ? Sinon, il est irrationnel.</div></div>
<div class="box ex"><b>Exemples</b>
<ul><li>$\sqrt{16}=4$ : $\mathbb{N}$.</li><li>$-\frac{12}{4}=-3$ : $\mathbb{Z}$.</li><li>$\frac{7}{4}=1{,}75$ : $\mathbb{D}$.</li>
<li>$\frac{2}{3}=0{,}666\dots$ : $\mathbb{Q}$ (pas décimal, les 6 ne s’arrêtent jamais).</li><li>$\sqrt5$ : $\mathbb{R}$ (irrationnel).</li></ul></div>
<p class="hand" style="font-size:22px;color:var(--red)">Astuce : une fraction irréductible est décimale seulement si son dénominateur ne contient que des facteurs 2 et 5 ($\frac{3}{20}$ oui, $\frac{1}{6}$ non).</p>
"""),
dict(t="Passer d’une inégalité à un intervalle", html=r"""
<div class="step"><span>1</span><div>Repère les bornes et range-les : la plus petite à gauche.</div></div>
<div class="step"><span>2</span><div>Pour chaque borne : signe $\le$ ou $\ge$ → crochet <b>fermé</b> (tourné vers le nombre) ; signe $<$ ou $>$ → crochet <b>ouvert</b>.</div></div>
<div class="step"><span>3</span><div>S’il n’y a pas de borne d’un côté, c’est $-\infty$ ou $+\infty$ avec un crochet ouvert.</div></div>
<div class="box ex"><b>Exemple</b>$-4< x\le 0$ donne $x\in\,]-4\,;0]$. Et $x\le 7$ donne $x\in\,]-\infty\,;7]$.</div>
"""),
dict(t="Intersection et réunion de deux intervalles", html=r"""
<p>On représente les deux intervalles sur <b>la même</b> droite graduée, de deux couleurs différentes.</p>
<div class="box ex"><b>Exemple</b>$I=[-2\,;3]$ et $J=\,]1\,;5]$.
<div class="nl" data-i="-2,3,[,];1,5,],]"></div>
<ul><li>$I\cap J$ : la partie où les deux se chevauchent : $]1\,;3]$. (1 est exclu car il n’est pas dans $J$.)</li>
<li>$I\cup J$ : tout ce qui est colorié au moins une fois : $[-2\,;5]$.</li></ul></div>
<p>Si les intervalles ne se touchent pas, l’intersection est vide : $I\cap J=\varnothing$.</p>
"""),
dict(t="Résoudre une équation ou inéquation avec une valeur absolue", html=r"""
<div class="step"><span>1</span><div>Écris l’expression sous la forme $|x-a|$ pour lire la distance à $a$. Attention : $|x+4|=|x-(-4)|$, distance à $-4$.</div></div>
<div class="step"><span>2</span><div>Traduis : « la distance entre $x$ et $a$ est égale à / inférieure à $r$ ».</div></div>
<div class="step"><span>3</span><div>Place $a$ sur une droite, compte $r$ de chaque côté.</div></div>
<div class="box ex"><b>Exemples</b>
<ul><li>$|x-3|=2$ : $x$ est à distance 2 de 3, donc $x=1$ ou $x=5$.</li>
<li>$|x+1|<4$ : distance à $-1$ strictement inférieure à 4, donc $x\in\,]-5\,;3[$.</li></ul>
<div class="nl" data-i="-5,3,],["></div></div>
"""),
dict(t="Encadrer et arrondir", html=r"""
<p>Pour encadrer $\sqrt7$ au centième (sans touche racine), on cherche par balayage : $2{,}64^2=6{,}9696<7$ et $2{,}65^2=7{,}0225>7$, donc $2{,}64<\sqrt7<2{,}65$.</p>
<p>Pour arrondir à $n$ chiffres significatifs : on compte $n$ chiffres à partir du premier non nul, puis on regarde le chiffre suivant (de 0 à 4 on garde, de 5 à 9 on augmente).</p>
<div class="box ex"><b>Exemples</b>$3\,847$ à 2 chiffres significatifs : $3\,800$ ; $0{,}076\,49$ à 2 chiffres significatifs : $0{,}076$.</div>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Quel est le plus petit ensemble auquel appartient $-\dfrac{12}{4}$ ?",opts=[r"$\mathbb{N}$",r"$\mathbb{Z}$",r"$\mathbb{D}$",r"$\mathbb{Q}$"],a=1,hint=r"Simplifie d’abord la fraction.",sol=r"$-\dfrac{12}{4}=-3$, entier négatif : il appartient à $\mathbb{Z}$ mais pas à $\mathbb{N}$."),
dict(lvl=1,type="vf",q=r"$\dfrac{7}{4}$ est un nombre décimal.",a=True,sol=r"Vrai : $\dfrac74=1{,}75$, qui s’écrit avec un nombre fini de chiffres après la virgule."),
dict(lvl=1,type="vf",q=r"$\dfrac{2}{3}$ est un nombre décimal.",a=False,sol=r"Faux : $\dfrac23=0{,}666\dots$ a une infinité de 6. C’est un rationnel, pas un décimal."),
dict(lvl=1,type="qcm",q=r"$x\in\,]-3\,;2]$ signifie :",opts=[r"$-3<x\le2$",r"$-3\le x<2$",r"$-3<x<2$",r"$x<-3$ ou $x\ge2$"],a=0,sol=r"Le crochet en $-3$ est ouvert (tourné vers l’extérieur) : $-3$ exclu. En $2$ il est fermé : $2$ inclus."),
dict(lvl=1,type="qcm",q=r"L’ensemble des réels $x$ tels que $x\ge4$ s’écrit :",opts=[r"$[4\,;+\infty[$",r"$]4\,;+\infty[$",r"$[4\,;+\infty]$",r"$]-\infty\,;4]$"],a=0,sol=r"$4$ est inclus (signe $\ge$) donc crochet fermé ; côté $+\infty$, crochet toujours ouvert."),
dict(lvl=2,type="qcm",q=r"$I=[-2\,;3]$ et $J=\,]1\,;5]$. Que vaut $I\cap J$ ?",opts=[r"$]1\,;3]$",r"$[1\,;3]$",r"$[-2\,;5]$",r"$]1\,;3[$"],a=0,hint=r"Dessine les deux intervalles l’un au-dessus de l’autre.",sol=r"Les nombres communs vont de $1$ (exclu, car pas dans $J$) à $3$ (inclus, car dans $I$ et dans $J$) : $]1\,;3]$.<div class='nl' data-i='-2,3,[,];1,5,],]'></div>"),
dict(lvl=2,type="qcm",q=r"Avec les mêmes intervalles $I=[-2\,;3]$ et $J=\,]1\,;5]$, que vaut $I\cup J$ ?",opts=[r"$]1\,;3]$",r"$[-2\,;5]$",r"$]-2\,;5[$",r"$[-2\,;1[$"],a=1,sol=r"On prend tout ce qui est dans l’un ou l’autre : de $-2$ (inclus) à $5$ (inclus)."),
dict(lvl=2,type="num",q=r"Calcule $|3-7|+|-5|$.",a=9,sol=r"$|3-7|=|-4|=4$ et $|-5|=5$, donc $4+5=9$."),
dict(lvl=2,type="qcm",q=r"Les solutions de $|x-3|\le2$ forment l’intervalle :",opts=[r"$[1\,;5]$",r"$[-5\,;-1]$",r"$]1\,;5[$",r"$[3\,;5]$"],a=0,sol=r"Distance entre $x$ et $3$ au plus $2$ : $3-2\le x\le3+2$, soit $[1\,;5]$."),
dict(lvl=2,type="num",q=r"Résous $|x+1|=4$.",fields=["Plus petite solution","Plus grande solution"],a=[-5,3],hint=r"$|x+1|$ est la distance entre $x$ et $-1$.",sol=r"$x$ est à distance 4 de $-1$ : $x=-1-4=-5$ ou $x=-1+4=3$."),
dict(lvl=2,type="num",q=r"Arrondis $0{,}004\,517\,8$ à 2 chiffres significatifs.",a=0.0045,sol=r"Le premier chiffre non nul est le 4 ; on garde 4 et 5, le chiffre suivant (1) est inférieur à 5 : $0{,}004\,5$."),
dict(lvl=3,type="num",q=r"On sait que $2{,}64^2=6{,}9696$ et $2{,}65^2=7{,}0225$. Complète l’encadrement : $2{,}64<\sqrt7<\ \dots$",a=2.65,sol=r"$2{,}64^2<7<2{,}65^2$ et la fonction racine carrée conserve l’ordre, donc $2{,}64<\sqrt7<2{,}65$."),
dict(lvl=3,type="qcm",q=r"Parmi ces nombres, lequel est irrationnel ?",opts=[r"$\sqrt{49}$",r"$\dfrac{22}{7}$",r"$\sqrt{12}$",r"$\sqrt{0{,}25}$"],a=2,sol=r"$\sqrt{49}=7$, $\frac{22}{7}$ est rationnel (c’est une fraction, juste une valeur approchée de $\pi$), $\sqrt{0{,}25}=0{,}5$. Mais $\sqrt{12}=2\sqrt3$ est irrationnel."),
dict(lvl=3,type="open",q=r"Démontre que $\sqrt2$ est irrationnel (rédige la démonstration par l’absurde).",sol=r"Supposons $\sqrt2=\frac pq$, fraction irréductible. Alors $p^2=2q^2$ : $p^2$ est pair donc $p$ est pair, $p=2k$. Puis $4k^2=2q^2$ donc $q^2=2k^2$ : $q$ est pair. $p$ et $q$ pairs contredit l’irréductibilité. Donc $\sqrt2$ est irrationnel."),
],
bilan=dict(titre="Devoir bilan — Nombres et intervalles",duree=50,calc=False,exos=[
dict(intro=r"<p>Les ensembles de nombres.</p>",qs=[
 dict(q=r"Donne le plus petit ensemble ($\mathbb N$, $\mathbb Z$, $\mathbb D$, $\mathbb Q$ ou $\mathbb R$) auquel appartient chaque nombre : a) $\sqrt{36}$ b) $-\frac52$ c) $\frac17$ d) $\pi$ e) $\sqrt{\frac94}$",pts=2.5,sol=r"a) $6\in\mathbb N$ ; b) $-2{,}5\in\mathbb D$ ; c) $\frac17\in\mathbb Q$ (pas décimal) ; d) $\pi\in\mathbb R$ (irrationnel) ; e) $\frac32=1{,}5\in\mathbb D$. ($0{,}5$ point par réponse.)"),
 dict(q=r"Vrai ou faux ? Justifie. a) $\mathbb Z\subset\mathbb D$ ; b) $\sqrt2\in\mathbb Q$.",pts=1.5,sol=r"a) Vrai : un entier relatif s’écrit sans chiffre après la virgule, c’est un décimal. b) Faux : $\sqrt2$ est irrationnel."),
 dict(q=r"Démontre que $\frac13$ n’est pas un nombre décimal.",pts=2,sol=r"Par l’absurde : si $\frac13=\frac{a}{10^n}$, alors $3a=10^n$, donc $10^n$ serait divisible par 3. Mais la somme des chiffres de $10^n$ vaut 1, non divisible par 3. Contradiction."),
]),
dict(intro=r"<p>Intervalles.</p>",qs=[
 dict(q=r"Traduis : a) $-1<x\le4$ par un intervalle ; b) $x<2$ par un intervalle ; c) $x\in[-3\,;0[$ par une inégalité.",pts=3,sol=r"a) $x\in\,]-1\,;4]$ ; b) $x\in\,]-\infty\,;2[$ ; c) $-3\le x<0$. (1 point chacun.)"),
 dict(q=r"Représente sur une même droite graduée $I=\,]-\infty\,;2]$ et $J=\,]-1\,;5[$, puis donne $I\cap J$ et $I\cup J$.",pts=2,sol=r"<div class='nl' data-i='-inf,2,],];-1,5,],['></div>$I\cap J=\,]-1\,;2]$ et $I\cup J=\,]-\infty\,;5[$."),
 dict(q=r"Le nombre $2{,}5$ appartient-il à $I\cap J$ ? à $I\cup J$ ?",pts=2,sol=r"$2{,}5>2$ donc $2{,}5\notin I$, donc $2{,}5\notin I\cap J$. Mais $2{,}5\in J$ donc $2{,}5\in I\cup J$."),
]),
dict(intro=r"<p>Valeur absolue et encadrements.</p>",qs=[
 dict(q=r"Calcule $A=|2-5|-|-3|$ et écris $B=|\pi-4|$ sans valeur absolue.",pts=2,sol=r"$A=3-3=0$. Comme $\pi\approx3{,}14<4$, $\pi-4<0$ donc $B=-(\pi-4)=4-\pi$."),
 dict(q=r"Résous a) $|x-2|\le3$ ; b) $|x+4|=1$.",pts=3,sol=r"a) Distance à 2 au plus 3 : $x\in[-1\,;5]$. b) Distance à $-4$ égale à 1 : $x=-5$ ou $x=-3$."),
 dict(q=r"Sachant que $1{,}732<\sqrt3<1{,}733$, donne un encadrement de $2\sqrt3+1$.",pts=2,sol=r"On multiplie par 2 (positif, l’ordre est conservé) : $3{,}464<2\sqrt3<3{,}466$, puis on ajoute 1 : $4{,}464<2\sqrt3+1<4{,}466$."),
]),
]),
)
