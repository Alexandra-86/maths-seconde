CH = dict(
id="logique", part="transversal",
title="Ensembles et logique",
sub="∈, ⊂, ∩, ∪, complémentaire · et, ou, non · implication, réciproque, contraposée · contre-exemple · raisonnements",
objectifs=[
 "Utiliser les notions d’élément, d’appartenance ($\\in$), d’inclusion ($\\subset$), d’ensemble vide.",
 "Déterminer une intersection, une réunion, un complémentaire, un cardinal ; connaître le produit cartésien.",
 "Lire et écrire des propositions avec « et », « ou » ; nier une proposition simple.",
 "Réfuter une proposition avec un contre-exemple.",
 "Formuler une implication, sa réciproque, sa contraposée ; reconnaître une équivalence.",
 "Comprendre « pour tout » et « il existe » (sans les symboles $\\forall$ et $\\exists$, hors programme).",
 "Raisonner par disjonction des cas et par l’absurde.",
],
fiche=r"""
<p class="box ex" style="font-size:15px"><b>Partie transversale</b>Ce chapitre n’est pas toujours traité « à part » en classe : ton professeur utilise ce vocabulaire tout au long de l’année. Il sert partout (ensembles de solutions, ensembles de définition, probabilités…).</p>
<h3>1. Ensembles</h3>
<div class="box def"><b>Définitions</b>
<ul><li>$x\in E$ : « $x$ appartient à $E$ » ; $x\notin E$ : n’appartient pas.</li>
<li>$A\subset E$ : « $A$ est inclus dans $E$ », tout élément de $A$ est dans $E$ (on dit que $A$ est un <b>sous-ensemble</b> de $E$).</li>
<li>$\varnothing$ : l’ensemble vide, qui ne contient aucun élément.</li>
<li>$A\cap B$ : éléments communs à $A$ <b>et</b> $B$. $A\cup B$ : éléments de $A$ <b>ou</b> de $B$.</li>
<li>Le <b>complémentaire</b> de $A$ dans $E$, noté $\overline A$ ou $E\setminus A$ : les éléments de $E$ qui ne sont pas dans $A$.</li>
<li>Le <b>cardinal</b> $\mathrm{Card}(A)$ d’un ensemble fini : son nombre d’éléments.</li></ul></div>
<div class="box ex"><b>Exemple</b>$E=\{1,2,\dots,10\}$, $A=\{2,4,6,8,10\}$ (pairs), $B=\{1,2,3,4\}$. $A\cap B=\{2,4\}$ ; $A\cup B=\{1,2,3,4,6,8,10\}$ ; $\overline A=\{1,3,5,7,9\}$ ; $\mathrm{Card}(A)=5$.</div>
<div class="box def"><b>Couple et produit cartésien</b>Un <b>couple</b> $(a\,;b)$ est une liste ordonnée de deux éléments. Le <b>produit cartésien</b> $A\times B$ est l’ensemble des couples $(a\,;b)$ avec $a\in A$ et $b\in B$. Si $A$ et $B$ sont finis : $\mathrm{Card}(A\times B)=\mathrm{Card}(A)\times\mathrm{Card}(B)$.<br>Exemple : 3 entrées et 4 plats donnent $3\times4=12$ menus.</div>

<h3>2. Propositions, « et », « ou », « non »</h3>
<div class="box def"><b>Définitions</b>Une <b>proposition</b> est une phrase mathématique qui est soit vraie, soit fausse.
<ul><li>« $P$ et $Q$ » est vraie quand les deux sont vraies.</li>
<li>« $P$ ou $Q$ » est vraie quand au moins une des deux est vraie (le « ou » mathématique est <b>inclusif</b>).</li>
<li>La <b>négation</b> « non $P$ » est vraie quand $P$ est fausse.</li></ul></div>
<div class="box retenir"><b>Nier</b>
<ul><li>non($x>3$) : $x\le3$.</li>
<li>non($P$ et $Q$) : (non $P$) ou (non $Q$). Exemple : non($x\ge2$ et $x<5$) : $x<2$ ou $x\ge5$.</li>
<li>non($P$ ou $Q$) : (non $P$) et (non $Q$).</li>
<li>non(« tous les… sont… ») : « au moins un… n’est pas… ». non(« il existe… ») : « aucun… ».</li></ul></div>

<h3>3. « Pour tout », « il existe », contre-exemple</h3>
<p>« <b>Pour tout</b> réel $x$, $x^2\ge0$ » : vrai pour tous. « <b>Il existe</b> un réel $x$ tel que $x^2=2$ » : vrai pour au moins un ($\sqrt2$).</p>
<div class="box prop"><b>Contre-exemple</b>Pour montrer qu’une propriété « pour tout » est <b>fausse</b>, il suffit d’<b>un seul</b> exemple où elle ne marche pas. « Pour tout réel $x$, $x^2\ge x$ » est fausse : pour $x=0{,}5$, $0{,}25<0{,}5$.</div>

<h3>4. Implication, réciproque, contraposée</h3>
<div class="box def"><b>Définitions</b>
<ul><li><b>Implication</b> : « si $P$, alors $Q$ », notée $P\Rightarrow Q$.</li>
<li><b>Réciproque</b> : « si $Q$, alors $P$ ». Elle peut être fausse même si l’implication est vraie.</li>
<li><b>Contraposée</b> : « si non $Q$, alors non $P$ ». Elle est <b>toujours vraie en même temps</b> que l’implication.</li>
<li><b>Équivalence</b> $P\iff Q$ : l’implication et sa réciproque sont vraies (« si et seulement si »).</li></ul></div>
<div class="box ex"><b>Exemple</b>« Si $x=3$, alors $x^2=9$ » : vraie. Réciproque « si $x^2=9$, alors $x=3$ » : fausse ($x=-3$). Contraposée « si $x^2\neq9$, alors $x\neq3$ » : vraie.</div>

<h3>5. Raisonnements</h3>
<div class="box def"><b>Disjonction des cas</b>On sépare en cas qui couvrent toutes les possibilités (pair / impair, positif / négatif…) et on démontre dans chaque cas.<br>Exemple : $n(n+1)$ est pair. Si $n$ est pair, le produit a un facteur pair. Si $n$ est impair, $n+1$ est pair. Dans les deux cas, $n(n+1)$ est pair.</div>
<div class="box def"><b>Raisonnement par l’absurde</b>On suppose le contraire de ce qu’on veut démontrer, et on aboutit à une contradiction (quelque chose d’impossible). Exemples : $\sqrt2$ irrationnel, $\frac13$ non décimal (chapitre 1).</div>
""",
pieges=[
 r"Ne pas confondre $\in$ (un élément dans un ensemble : $2\in\mathbb N$) et $\subset$ (un ensemble dans un ensemble : $\mathbb N\subset\mathbb Z$).",
 r"La négation de « tous les élèves ont un téléphone » n’est pas « aucun élève n’a de téléphone », mais « au moins un élève n’a pas de téléphone ».",
 r"La négation de $x>3$ est $x\le3$ (et non $x<3$).",
 r"Un exemple ne démontre pas une propriété « pour tout » ; mais un contre-exemple suffit à la réfuter.",
 r"Une implication vraie n’a pas forcément une réciproque vraie : « carré ⇒ rectangle » est vraie, « rectangle ⇒ carré » est fausse.",
],
methodes=[
dict(t="Nier une proposition", html=r"""
<div class="step"><span>1</span><div>Inverse les comparaisons : $<$ devient $\ge$, $=$ devient $\neq$…</div></div>
<div class="step"><span>2</span><div>Échange « et » et « ou ».</div></div>
<div class="step"><span>3</span><div>Échange « tous » et « au moins un… ne… pas ».</div></div>
<div class="box ex"><b>Exemple</b>non(« $x\le0$ ou $x>7$ ») : « $x>0$ et $x\le7$ », c’est-à-dire $x\in\,]0\,;7]$.</div>
"""),
dict(t="Écrire la réciproque et la contraposée", html=r"""
<p>Implication : « Si un nombre est multiple de 6, alors il est multiple de 3 » (vraie).</p>
<ul><li>Réciproque : « Si un nombre est multiple de 3, alors il est multiple de 6 » — fausse : 9.</li>
<li>Contraposée : « Si un nombre n’est pas multiple de 3, alors il n’est pas multiple de 6 » — vraie.</li></ul>
"""),
dict(t="Démontrer avec la contraposée", html=r"""
<p>Montrer : « si $n^2$ est pair, alors $n$ est pair ». C’est difficile directement ; on démontre la contraposée « si $n$ est impair, alors $n^2$ est impair » :</p>
<p>$n=2k+1$ donc $n^2=4k^2+4k+1=2(2k^2+2k)+1$, impair. La contraposée est vraie, donc l’implication aussi.</p>
"""),
dict(t="Raisonner par l’absurde", html=r"""
<div class="box ex"><b>Exemple</b>Montrer qu’il n’existe pas d’entiers $a$ et $b$ tels que $6a+4b=1$.<br>
Supposons qu’il en existe. $6a+4b=2(3a+2b)$ est pair, alors que $1$ est impair. C’est impossible. Donc de tels entiers n’existent pas.</div>
"""),
],
exos=[
dict(lvl=1,type="vf",q=r"$-3\in\mathbb N$",a=False,sol=r"$\mathbb N$ ne contient que les entiers positifs ou nuls. $-3\in\mathbb Z$."),
dict(lvl=1,type="qcm",q=r"$A=\{1,2,3,4\}$ et $B=\{3,4,5\}$. $A\cap B=$",opts=[r"$\{3,4\}$",r"$\{1,2,3,4,5\}$",r"$\{1,2\}$",r"$\varnothing$"],a=0,sol=r"Éléments communs : 3 et 4."),
dict(lvl=1,type="qcm",q=r"$A=\{1,2,3,4\}$ et $B=\{3,4,5\}$. $A\cup B=$",opts=[r"$\{1,2,3,4,5\}$",r"$\{3,4\}$",r"$\{1,2,3,4,3,4,5\}$",r"$\{5\}$"],a=0,sol=r"Tous les éléments de l’un ou de l’autre, sans répétition."),
dict(lvl=1,type="qcm",q=r"La négation de « $x>3$ » est :",opts=[r"$x\le3$",r"$x<3$",r"$x\ge3$",r"$x<-3$"],a=0,sol=r"Le contraire de « strictement plus grand » est « inférieur ou égal »."),
dict(lvl=2,type="qcm",q=r"La négation de « Tous les élèves ont un téléphone » est :",opts=["Au moins un élève n’a pas de téléphone","Aucun élève n’a de téléphone","Tous les élèves n’ont pas de téléphone","Un seul élève a un téléphone"],a=0,sol=r"Il suffit d’un élève sans téléphone pour que « tous » soit faux."),
dict(lvl=2,type="qcm",q=r"La réciproque de « Si un quadrilatère est un carré, alors c’est un rectangle » est :",opts=["Si un quadrilatère est un rectangle, alors c’est un carré","Si un quadrilatère n’est pas un rectangle, alors ce n’est pas un carré","Si un quadrilatère n’est pas un carré, alors ce n’est pas un rectangle","Un quadrilatère est un carré si et seulement si c’est un rectangle"],a=0,sol=r"On échange les deux parties. (La 2e proposition est la contraposée.)"),
dict(lvl=2,type="vf",q=r"La réciproque « Si un quadrilatère est un rectangle, alors c’est un carré » est vraie.",a=False,sol=r"Contre-exemple : un rectangle de 2 cm sur 5 cm n’est pas un carré."),
dict(lvl=2,type="qcm",q=r"La contraposée de « Si $n$ est pair, alors $n^2$ est pair » est :",opts=[r"Si $n^2$ est impair, alors $n$ est impair",r"Si $n^2$ est pair, alors $n$ est pair",r"Si $n$ est impair, alors $n^2$ est impair",r"$n$ est pair et $n^2$ est impair"],a=0,sol=r"« Si non $Q$, alors non $P$ » : si $n^2$ n’est pas pair, alors $n$ n’est pas pair."),
dict(lvl=2,type="qcm",q=r"Quel nombre est un contre-exemple à « pour tout réel $x$, $x^2\ge x$ » ?",opts=[r"$0{,}5$",r"$2$",r"$-1$",r"$0$"],a=0,sol=r"$0{,}5^2=0{,}25<0{,}5$. Pour 2, $-1$ et 0, l’inégalité est vraie."),
dict(lvl=2,type="num",q=r"Un restaurant propose 3 entrées et 4 plats. Combien de couples (entrée ; plat) différents ?",a=12,sol=r"$\mathrm{Card}(A\times B)=3\times4=12$."),
dict(lvl=2,type="qcm",q=r"Quelle phrase est vraie ?",opts=[r"$x=3\Rightarrow x^2=9$",r"$x^2=9\Rightarrow x=3$",r"$x^2=9\iff x=3$"],a=0,sol=r"Si $x=3$, $x^2=9$. Mais $x^2=9$ n’implique pas $x=3$ ($x$ peut valoir $-3$)."),
dict(lvl=3,type="qcm",q=r"La négation de « $x\ge2$ et $x<5$ » est :",opts=[r"$x<2$ ou $x\ge5$",r"$x<2$ et $x\ge5$",r"$x\le2$ ou $x>5$",r"$x>2$ et $x\le5$"],a=0,sol=r"On nie chaque partie et on remplace « et » par « ou »."),
dict(lvl=3,type="open",q=r"Démontre, par disjonction des cas, que pour tout entier $n$, $n(n+1)$ est pair.",sol=r"<b>Cas 1</b> : $n$ pair, $n=2k$ : $n(n+1)=2k(n+1)$, pair. <b>Cas 2</b> : $n$ impair, $n=2k+1$ : $n+1=2k+2=2(k+1)$, et $n(n+1)=2n(k+1)$, pair. Dans tous les cas, $n(n+1)$ est pair."),
dict(lvl=3,type="open",q=r"Démontre que si $n^2$ est pair, alors $n$ est pair. (Indice : contraposée.)",sol=r"Contraposée : si $n$ est impair, $n=2k+1$, alors $n^2=2(2k^2+2k)+1$ est impair. La contraposée étant vraie, l’implication l’est aussi."),
],
bilan=dict(titre="Devoir bilan — Ensembles et logique",duree=45,calc=False,exos=[
dict(intro=r"<p>$E=\{1,2,3,\dots,12\}$. $A$ est l’ensemble des multiples de 3 de $E$ ; $B$ celui des nombres pairs de $E$.</p>",qs=[
 dict(q=r"Écris $A$, $B$, $A\cap B$ et $A\cup B$ en extension.",pts=2,sol=r"$A=\{3,6,9,12\}$ ; $B=\{2,4,6,8,10,12\}$ ; $A\cap B=\{6,12\}$ ; $A\cup B=\{2,3,4,6,8,9,10,12\}$."),
 dict(q=r"Écris le complémentaire de $B$ dans $E$.",pts=1,sol=r"$\overline B=\{1,3,5,7,9,11\}$."),
 dict(q=r"Vérifie que $\mathrm{Card}(A\cup B)=\mathrm{Card}(A)+\mathrm{Card}(B)-\mathrm{Card}(A\cap B)$.",pts=1.5,sol=r"$8=4+6-2$ ✓."),
 dict(q=r"A-t-on $A\subset B$ ? Justifie.",pts=1.5,sol=r"Non : $3\in A$ mais $3\notin B$."),
]),
dict(intro=r"<p>Propositions.</p>",qs=[
 dict(q=r"Vrai ou faux ? Justifie. a) Pour tout réel $x$, $(x+1)^2=x^2+1$. b) Il existe un réel $x$ tel que $x^2=x$.",pts=2,sol=r"a) Faux : pour $x=1$, $(1+1)^2=4\neq2$. b) Vrai : $x=0$ (ou $x=1$)."),
 dict(q=r"Écris la négation de : a) « Tous les élèves de la classe ont la moyenne » ; b) « $x\le0$ ou $x>7$ ».",pts=2,sol=r"a) « Au moins un élève de la classe n’a pas la moyenne ». b) « $x>0$ et $x\le7$ »."),
 dict(q=r"On considère : « Si un nombre est multiple de 6, alors il est multiple de 3 ». Écris sa réciproque et sa contraposée, et dis si elles sont vraies.",pts=2,sol=r"Réciproque : « si multiple de 3, alors multiple de 6 » : fausse (9). Contraposée : « si non multiple de 3, alors non multiple de 6 » : vraie (comme l’implication)."),
 dict(q=r"Relie « $x=2$ » et « $x^2=2x$ » par le bon symbole : $\Rightarrow$, $\Leftarrow$ ou $\iff$. Justifie.",pts=2,sol=r"$x^2=2x\iff x(x-2)=0\iff x=0$ ou $x=2$. Donc $x=2\Rightarrow x^2=2x$, mais pas la réciproque ($x=0$)."),
]),
dict(intro=r"<p>Raisonnements.</p>",qs=[
 dict(q=r"Démontre, par disjonction des cas, que pour tout entier $n$, $n^2+n$ est pair.",pts=3,sol=r"$n^2+n=n(n+1)$. Si $n=2k$ : $2k(n+1)$ pair. Si $n=2k+1$ : $n+1=2(k+1)$, donc $n(n+1)=2n(k+1)$ pair."),
 dict(q=r"Démontre par l’absurde qu’il n’existe pas d’entiers $a$ et $b$ tels que $6a+4b=1$.",pts=3,sol=r"Supposons que si. $6a+4b=2(3a+2b)$ est pair (car $3a+2b$ est entier), mais 1 est impair : contradiction. Donc de tels entiers n’existent pas."),
]),
]),
)
