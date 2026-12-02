CH = dict(
id="calcul", part="nombres",
title="Calcul algébrique : puissances, racines, identités",
sub="Puissances · racines carrées · fractions · développer et factoriser · isoler une variable",
objectifs=[
 "Calculer avec les puissances entières relatives et la notation scientifique.",
 "Calculer avec les racines carrées ; savoir que $\\sqrt{ab}=\\sqrt a\\sqrt b$ mais $\\sqrt{a+b}\\neq\\sqrt a+\\sqrt b$ (démonstrations).",
 "Développer et factoriser, en utilisant les identités remarquables dans les deux sens.",
 "Choisir la forme (développée, factorisée) la plus adaptée à une question.",
 "Isoler une variable dans une formule, y compris en physique ($U=RI$, $d=vt$, $V=\\pi r^2h$…).",
 "Comparer deux nombres par leur différence ou par leur quotient, et l’interpréter.",
],
fiche=r"""
<h3>1. Puissances</h3>
<div class="box def"><b>Définitions</b>Pour $a\neq0$ et $n$ entier positif : $a^n=\underbrace{a\times a\times\dots\times a}_{n\text{ facteurs}}$, $\quad a^0=1$, $\quad a^{-n}=\dfrac{1}{a^n}$.</div>
<div class="box prop"><b>Règles de calcul</b> (pour $a,b\neq0$ et $m,n$ entiers relatifs)
$$a^m\times a^n=a^{m+n}\qquad \frac{a^m}{a^n}=a^{m-n}\qquad (a^m)^n=a^{m\times n}$$
$$(a\times b)^n=a^n\times b^n\qquad \left(\frac ab\right)^n=\frac{a^n}{b^n}$$</div>
<div class="box def"><b>Notation scientifique</b>Tout nombre positif non nul s’écrit $a\times10^n$ avec $1\le a<10$ et $n$ entier. Exemples : $52\,000=5{,}2\times10^4$ ; $0{,}000\,52=5{,}2\times10^{-4}$.</div>

<h3>2. Racines carrées</h3>
<div class="box def"><b>Définition</b>Pour $a\ge0$, $\sqrt a$ est le nombre <b>positif</b> dont le carré vaut $a$. Ainsi $(\sqrt a)^2=a$ et, pour tout réel $a$, $\sqrt{a^2}=|a|$.</div>
<div class="box prop"><b>Règles</b> (pour $a\ge0$, $b\ge0$, et $b\neq0$ pour le quotient)
$$\sqrt{a\times b}=\sqrt a\times\sqrt b\qquad \sqrt{\frac ab}=\frac{\sqrt a}{\sqrt b}$$
<b>Mais</b> en général $\sqrt{a+b}\neq\sqrt a+\sqrt b$ : $\sqrt{9+16}=\sqrt{25}=5$ alors que $\sqrt9+\sqrt{16}=7$.</div>
<details class="demo"><summary>Démonstration : $\sqrt{ab}=\sqrt a\times\sqrt b$ pour $a,b\ge0$</summary>
<p>$(\sqrt a\times\sqrt b)^2=(\sqrt a)^2\times(\sqrt b)^2=a\times b$. De plus $\sqrt a\times\sqrt b\ge0$.</p>
<p>$\sqrt a\times\sqrt b$ est donc le nombre positif dont le carré est $ab$ : c’est $\sqrt{ab}$.</p></details>
<details class="demo"><summary>Démonstration : $\sqrt{a+b}<\sqrt a+\sqrt b$ pour $a,b>0$</summary>
<p>$(\sqrt a+\sqrt b)^2=a+2\sqrt a\sqrt b+b=(a+b)+2\sqrt{ab}>a+b=(\sqrt{a+b})^2$ car $2\sqrt{ab}>0$.</p>
<p>Les deux nombres sont positifs, et le carré de $\sqrt a+\sqrt b$ est plus grand : donc $\sqrt a+\sqrt b>\sqrt{a+b}$.</p></details>

<h3>3. Fractions</h3>
<div class="box prop"><b>Règles</b> ($b,d\neq0$)
$$\frac ab+\frac cb=\frac{a+c}{b}\qquad \frac ab\times\frac cd=\frac{ac}{bd}\qquad \frac ab\div\frac cd=\frac ab\times\frac dc\ (c\neq0)$$
Pour additionner, il faut d’abord un <b>dénominateur commun</b>.</div>

<h3>4. Développer, factoriser</h3>
<div class="box def"><b>Vocabulaire</b><b>Développer</b>, c’est transformer un produit en somme. <b>Factoriser</b>, c’est transformer une somme en produit. <b>Réduire</b>, c’est regrouper les termes de même nature.</div>
<div class="box prop"><b>Distributivité</b>$$k(a+b)=ka+kb\qquad (a+b)(c+d)=ac+ad+bc+bd$$</div>
<div class="box retenir"><b>Identités remarquables (à connaître par cœur, dans les deux sens)</b>
$$(a+b)^2=a^2+2ab+b^2$$ $$(a-b)^2=a^2-2ab+b^2$$ $$(a+b)(a-b)=a^2-b^2$$</div>
<svg viewBox="0 0 300 220" role="img" aria-label="Carré de côté a plus b découpé en a carré, deux rectangles ab et b carré" style="width:100%;max-width:300px;display:block;margin:6px auto" font-family="Lexend,sans-serif">
<rect x="40" y="10" width="200" height="200" fill="none" stroke="var(--ink)" stroke-width="2"/>
<rect x="40" y="10" width="130" height="130" fill="var(--hl)" stroke="var(--ink)"/><rect x="170" y="140" width="70" height="70" fill="var(--soft)" stroke="var(--ink)"/>
<rect x="170" y="10" width="70" height="130" fill="none" stroke="var(--ink)"/><rect x="40" y="140" width="130" height="70" fill="none" stroke="var(--ink)"/>
<g font-size="18" text-anchor="middle" fill="var(--ink)"><text x="105" y="82">a²</text><text x="205" y="82">ab</text><text x="105" y="182">ab</text><text x="205" y="182">b²</text></g>
<g font-size="16" text-anchor="middle" fill="var(--red)" font-weight="600"><text x="20" y="80">a</text><text x="20" y="180">b</text><text x="105" y="218" dy="0">a</text><text x="205" y="218">b</text></g>
</svg>
<p style="text-align:center;font-size:14.5px;color:var(--mut)">Le carré de côté $a+b$ a pour aire $(a+b)^2$ ; découpé, il donne $a^2+ab+ab+b^2$.</p>

<h3>5. Choisir la bonne forme</h3>
<p>Une même expression peut s’écrire de plusieurs façons. Par exemple $f(x)=(x-1)(x+3)=x^2+2x-3$.</p>
<ul><li>Pour calculer $f(0)$ : la forme <b>développée</b> donne directement $-3$.</li>
<li>Pour résoudre $f(x)=0$ : la forme <b>factorisée</b> (équation produit nul).</li></ul>

<h3>6. Isoler une variable</h3>
<p>On fait la <b>même opération</b> des deux côtés de l’égalité, pour « libérer » la lettre voulue.</p>
<div class="box ex"><b>Exemples</b>$U=RI \Rightarrow I=\dfrac UR$ ; $\quad d=vt \Rightarrow t=\dfrac dv$ ; $\quad V=\pi r^2h\Rightarrow h=\dfrac{V}{\pi r^2}$ ; $\quad S=\pi r^2\Rightarrow r=\sqrt{\dfrac S\pi}$ (car $r>0$).</div>

<h3>7. Comparer deux nombres</h3>
<ul><li><b>Par la différence</b> : si $a-b>0$ alors $a>b$. On dit « $a$ dépasse $b$ de $a-b$ » (comparaison <b>additive</b>).</li>
<li><b>Par le quotient</b> (nombres strictement positifs) : si $\dfrac ab>1$ alors $a>b$. On dit « $a$ vaut $\dfrac ab$ fois $b$ » (comparaison <b>multiplicative</b>).</li></ul>
<div class="box ex"><b>Exemple</b>Un prix passe de 80 € à 100 €. Différence : $+20$ € (il a augmenté de 20 €). Quotient : $\frac{100}{80}=1{,}25$ (il a été multiplié par 1,25, soit $+25\,\%$).</div>
""",
pieges=[
 r"$(-3)^2=9$ mais $-3^2=-9$ : sans parenthèses, la puissance ne s’applique qu’au 3.",
 r"$(a+b)^2\neq a^2+b^2$ : on oublie souvent le double produit $2ab$. Vérifie avec $a=b=1$ : $(1+1)^2=4$ et non $2$.",
 r"$\sqrt{a+b}\neq\sqrt a+\sqrt b$ et $\sqrt{x^2}=|x|$ (pas forcément $x$).",
 r"On ne simplifie jamais une fraction « à travers » une somme : $\dfrac{x+3}{3}\neq x$ et $\dfrac{x+3}{3}\neq x+1$. C’est $\dfrac x3+1$.",
 r"$2^3\times2^4=2^7$ (on ajoute les exposants), pas $2^{12}$ ni $4^7$.",
 r"Quand on développe $-(x-5)$, tous les signes changent : $-x+5$.",
],
methodes=[
dict(t="Calculer avec des puissances", html=r"""
<div class="step"><span>1</span><div>Regroupe les puissances <b>de même base</b>, puis applique les règles.</div></div>
<div class="step"><span>2</span><div>Pour la notation scientifique, multiplie séparément les nombres « devant » et les puissances de 10, puis ajuste pour avoir $1\le a<10$.</div></div>
<div class="box ex"><b>Exemples</b>
$$\frac{2^3\times2^{-5}}{2^{-4}}=\frac{2^{-2}}{2^{-4}}=2^{-2-(-4)}=2^2=4$$
$$(3\times10^5)\times(4\times10^{-2})=12\times10^3=1{,}2\times10^4$$</div>
"""),
dict(t="Simplifier une racine carrée", html=r"""
<div class="step"><span>1</span><div>Cherche le plus grand <b>carré parfait</b> ($4, 9, 16, 25, 36, 49\dots$) qui divise le nombre sous la racine.</div></div>
<div class="step"><span>2</span><div>Utilise $\sqrt{ab}=\sqrt a\sqrt b$.</div></div>
<div class="box ex"><b>Exemples</b>$\sqrt{72}=\sqrt{36\times2}=6\sqrt2$ ; $\quad\sqrt{12}+\sqrt{27}=2\sqrt3+3\sqrt3=5\sqrt3$.</div>
"""),
dict(t="Développer avec les identités remarquables", html=r"""
<div class="step"><span>1</span><div>Repère la forme : carré d’une somme, d’une différence, ou produit $(a+b)(a-b)$.</div></div>
<div class="step"><span>2</span><div>Identifie $a$ et $b$ (ce sont parfois des expressions comme $2x$).</div></div>
<div class="step"><span>3</span><div>Applique la formule en mettant $a$ et $b$ entre parenthèses.</div></div>
<div class="box ex"><b>Exemple</b>$(2x-3)^2$ : $a=2x$, $b=3$. $(2x)^2-2\times2x\times3+3^2=4x^2-12x+9$.<br>$(x+5)(x-5)=x^2-25$.</div>
"""),
dict(t="Factoriser", html=r"""
<p><b>Cas 1 : un facteur commun.</b> On le repère dans chaque terme et on le « sort ».</p>
<div class="box ex"><b>Exemple</b>$(x+1)(2x-3)+(x+1)(x+4)=(x+1)\big[(2x-3)+(x+4)\big]=(x+1)(3x+1)$.</div>
<p><b>Cas 2 : une identité remarquable « à l’envers ».</b></p>
<div class="box ex"><b>Exemples</b>$9x^2-25=(3x)^2-5^2=(3x-5)(3x+5)$ ;$\quad x^2+6x+9=x^2+2\times x\times3+3^2=(x+3)^2$.</div>
<p class="hand" style="font-size:22px;color:var(--red)">Vérifie toujours en redéveloppant ta réponse !</p>
"""),
dict(t="Isoler une variable dans une formule", html=r"""
<div class="step"><span>1</span><div>Repère ce qui « entoure » la lettre cherchée (multiplié, ajouté, au carré…).</div></div>
<div class="step"><span>2</span><div>Défais les opérations une par une, en faisant la même chose des deux côtés.</div></div>
<div class="box ex"><b>Exemple</b>$E_c=\dfrac12mv^2$. On cherche $m$ : on multiplie par 2 : $2E_c=mv^2$, puis on divise par $v^2$ : $m=\dfrac{2E_c}{v^2}$.</div>
"""),
dict(t="Comparer deux nombres", html=r"""
<p>Pour comparer $a=\dfrac79$ et $b=\dfrac9{11}$, on étudie le signe de la différence :</p>
$$a-b=\frac{7\times11-9\times9}{99}=\frac{77-81}{99}=-\frac{4}{99}<0\quad\text{donc } a<b.$$
<p>Pour deux nombres positifs, on peut aussi comparer leur quotient à 1 : $\dfrac{a}{b}=\dfrac{77}{81}<1$, donc $a<b$.</p>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"$2^5\times2^{-3}=2^n$. Donne $n$.",a=2,sol=r"On ajoute les exposants : $5+(-3)=2$."),
dict(lvl=1,type="qcm",q=r"$(-2)^4=$",opts=[r"$16$",r"$-16$",r"$-8$",r"$8$"],a=0,sol=r"$(-2)\times(-2)\times(-2)\times(-2)=16$ : un nombre pair de signes $-$ donne un résultat positif."),
dict(lvl=1,type="num",q=r"$0{,}000\,52=5{,}2\times10^n$. Donne $n$.",a=-4,sol=r"La virgule se déplace de 4 rangs vers la droite : $n=-4$."),
dict(lvl=1,type="qcm",q=r"$\sqrt{50}=$",opts=[r"$5\sqrt2$",r"$25\sqrt2$",r"$2\sqrt5$",r"$10\sqrt5$"],a=0,sol=r"$\sqrt{50}=\sqrt{25\times2}=5\sqrt2$."),
dict(lvl=1,type="vf",q=r"$\sqrt{9+16}=\sqrt9+\sqrt{16}$",a=False,sol=r"Faux : $\sqrt{25}=5$ alors que $3+4=7$."),
dict(lvl=2,type="qcm",q=r"Le développement de $(2x-3)^2$ est :",opts=[r"$4x^2-12x+9$",r"$4x^2+9$",r"$4x^2-6x+9$",r"$2x^2-12x+9$"],a=0,hint=r"$(a-b)^2=a^2-2ab+b^2$ avec $a=2x$ et $b=3$.",sol=r"$(2x)^2-2\times2x\times3+3^2=4x^2-12x+9$."),
dict(lvl=2,type="qcm",q=r"Une factorisation de $9x^2-25$ est :",opts=[r"$(3x-5)(3x+5)$",r"$(9x-25)(9x+25)$",r"$(3x-5)^2$",r"$(3x+5)^2$"],a=0,sol=r"$9x^2-25=(3x)^2-5^2=(3x-5)(3x+5)$."),
dict(lvl=2,type="qcm",q=r"Une factorisation de $(x+1)(2x-3)+(x+1)(x+4)$ est :",opts=[r"$(x+1)(3x+1)$",r"$(x+1)(x+1)$",r"$(x+1)(3x-7)$",r"$(x+1)^2(3x+1)$"],a=0,sol=r"Facteur commun $(x+1)$ : $(x+1)\big[(2x-3)+(x+4)\big]=(x+1)(3x+1)$."),
dict(lvl=2,type="num",q=r"$\sqrt{12}+\sqrt{27}=k\sqrt3$. Donne $k$.",a=5,sol=r"$\sqrt{12}=2\sqrt3$ et $\sqrt{27}=3\sqrt3$, donc $5\sqrt3$."),
dict(lvl=2,type="qcm",q=r"Dans la formule $V=\pi r^2h$, on isole $h$ :",opts=[r"$h=\dfrac{V}{\pi r^2}$",r"$h=V-\pi r^2$",r"$h=V\pi r^2$",r"$h=\dfrac{\pi r^2}{V}$"],a=0,sol=r"$h$ est multiplié par $\pi r^2$ : on divise les deux membres par $\pi r^2$."),
dict(lvl=2,type="num",q=r"Calcule $(3\times10^5)\times(4\times10^{-2})$ et donne le résultat en écriture décimale.",a=12000,sol=r"$3\times4=12$ et $10^5\times10^{-2}=10^3$ : $12\times10^3=12\,000$."),
dict(lvl=3,type="qcm",q=r"$f(x)=x^2+2x-3=(x-1)(x+3)$. Quelle forme utiliser pour résoudre $f(x)=0$ ?",opts=["la forme factorisée","la forme développée","n’importe laquelle, c’est aussi simple"],a=0,sol=r"Avec la forme factorisée, on a un produit nul : $x-1=0$ ou $x+3=0$, donc $x=1$ ou $x=-3$. Avec la forme développée, on ne sait pas encore résoudre en Seconde."),
dict(lvl=3,type="num",q=r"Un abonnement passe de 80 € à 100 €. Par quel nombre le prix a-t-il été multiplié ?",a=1.25,sol=r"$\dfrac{100}{80}=1{,}25$ : le prix a été multiplié par 1,25 (hausse de 25 %)."),
dict(lvl=3,type="open",q=r"Démontre que pour $a\ge0$ et $b\ge0$, $\sqrt{ab}=\sqrt a\times\sqrt b$.",sol=r"$(\sqrt a\sqrt b)^2=(\sqrt a)^2(\sqrt b)^2=ab$ et $\sqrt a\sqrt b\ge0$. C’est donc le nombre positif dont le carré est $ab$, c’est-à-dire $\sqrt{ab}$."),
],
bilan=dict(titre="Devoir bilan — Calcul algébrique",duree=55,calc=False,exos=[
dict(intro=r"<p>Puissances et racines carrées.</p>",qs=[
 dict(q=r"Écris sous la forme $a^n$ : $A=\dfrac{5^3\times5^{-7}}{5^{-2}}$ et $B=(2^3)^4\times2^{-10}$.",pts=2,sol=r"$A=5^{3-7-(-2)}=5^{-2}$ ; $B=2^{12}\times2^{-10}=2^2$."),
 dict(q=r"Donne l’écriture scientifique de $C=\dfrac{6\times10^4\times5\times10^{-7}}{2\times10^{-2}}$.",pts=1.5,sol=r"$C=\dfrac{30}{2}\times10^{4-7+2}=15\times10^{-1}=1{,}5$, soit $1{,}5\times10^0$."),
 dict(q=r"Écris $D=\sqrt{75}-2\sqrt{12}+\sqrt3$ sous la forme $k\sqrt3$.",pts=2,sol=r"$\sqrt{75}=5\sqrt3$, $2\sqrt{12}=4\sqrt3$ : $D=5\sqrt3-4\sqrt3+\sqrt3=2\sqrt3$."),
 dict(q=r"Montre que $\sqrt{16+9}\neq\sqrt{16}+\sqrt9$.",pts=1.5,sol=r"$\sqrt{25}=5$ et $4+3=7$ : $5\neq7$."),
]),
dict(intro=r"<p>Calcul littéral.</p>",qs=[
 dict(q=r"Développe et réduis : $E=(x+4)^2$, $F=(3x-2)(3x+2)$, $G=(2x+1)(x-3)$.",pts=3,sol=r"$E=x^2+8x+16$ ; $F=9x^2-4$ ; $G=2x^2-6x+x-3=2x^2-5x-3$."),
 dict(q=r"Factorise : $H=5x^2-15x$, $I=x^2-10x+25$, $J=(2x-1)^2-16$.",pts=3,sol=r"$H=5x(x-3)$ ; $I=(x-5)^2$ ; $J=(2x-1-4)(2x-1+4)=(2x-5)(2x+3)$."),
 dict(q=r"Factorise $K=(x-2)(x+5)-(x-2)(3x-1)$.",pts=2,sol=r"$K=(x-2)\big[(x+5)-(3x-1)\big]=(x-2)(x+5-3x+1)=(x-2)(-2x+6)$. Attention au signe $-$ devant la deuxième parenthèse."),
]),
dict(intro=r"<p>Formules et comparaisons.</p>",qs=[
 dict(q=r"Isole : a) $t$ dans $d=vt$ ; b) $m$ dans $E_c=\dfrac12mv^2$.",pts=2,sol=r"a) $t=\dfrac dv$ ; b) $m=\dfrac{2E_c}{v^2}$."),
 dict(q=r"Un abonnement passe de 40 € à 46 €. Calcule la différence et interprète-la.",pts=1.5,sol=r"$46-40=6$ : le prix a augmenté de 6 €."),
 dict(q=r"Calcule le quotient $\dfrac{46}{40}$ et interprète-le.",pts=1.5,sol=r"$\dfrac{46}{40}=1{,}15$ : le prix a été multiplié par 1,15, c’est une hausse de 15 %."),
]),
]),
)
