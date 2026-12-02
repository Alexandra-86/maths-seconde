CH = dict(
id="arith", part="nombres",
title="Arithmétique : multiples, diviseurs, nombres premiers",
sub="Multiples et diviseurs · pairs et impairs · nombres premiers · fractions irréductibles",
transition=r"Les programmes de transition 2026-2027 demandent de reprendre en Seconde ces notions, peu travaillées au collège par les élèves de ta promotion. Selon ton professeur, ce chapitre peut être fait rapidement ou intégré à un autre.",
objectifs=[
 "Connaître les définitions : multiple, diviseur, nombre pair, nombre impair, nombre premier.",
 "Utiliser les critères de divisibilité par 2, 3, 5, 9 et 10.",
 "Démontrer que la somme de deux multiples de $a$ est un multiple de $a$, et que le carré d’un nombre impair est impair.",
 "Décomposer un entier en produit de facteurs premiers.",
 "Rendre une fraction irréductible.",
 "Résoudre des problèmes de partage (plus grand diviseur commun).",
],
fiche=r"""
<h3>1. Multiples et diviseurs</h3>
<div class="box def"><b>Définition</b>Soient $a$ et $b$ deux entiers relatifs ($b\neq0$). On dit que $a$ est un <b>multiple</b> de $b$ s’il existe un entier $k$ tel que $a=k\times b$. On dit aussi que $b$ est un <b>diviseur</b> de $a$, ou que $a$ est <b>divisible</b> par $b$.</div>
<div class="box ex"><b>Exemple</b>$42=6\times7$ : $42$ est un multiple de $7$ (et de $6$) ; $7$ est un diviseur de $42$. En revanche $42=5\times8{,}4$ et $8{,}4$ n’est pas entier : $42$ n’est pas un multiple de $5$.</div>
<div class="box prop"><b>Critères de divisibilité</b>
<ul><li>par <b>2</b> : le chiffre des unités est 0, 2, 4, 6 ou 8 ;</li>
<li>par <b>5</b> : le chiffre des unités est 0 ou 5 ;  par <b>10</b> : il est 0 ;</li>
<li>par <b>3</b> : la somme des chiffres est un multiple de 3 ;</li>
<li>par <b>9</b> : la somme des chiffres est un multiple de 9.</li></ul>
Exemple : $4\,017$ → $4+0+1+7=12$, multiple de 3, donc $4\,017$ est divisible par 3.</div>

<h3>2. Nombres pairs et impairs</h3>
<div class="box def"><b>Définition</b>Un entier est <b>pair</b> s’il s’écrit $2k$ avec $k$ entier ; il est <b>impair</b> s’il s’écrit $2k+1$ avec $k$ entier.</div>
<details class="demo"><summary>Démonstration : la somme de deux multiples de $a$ est un multiple de $a$</summary>
<p>Soient $m$ et $n$ deux multiples de $a$ : il existe des entiers $k$ et $k'$ tels que $m=ka$ et $n=k'a$.</p>
<p>Alors $m+n=ka+k'a=(k+k')a$. Comme $k+k'$ est un entier, $m+n$ est un multiple de $a$.</p></details>
<details class="demo"><summary>Démonstration : le carré d’un nombre impair est impair</summary>
<p>Soit $n$ impair : $n=2k+1$ avec $k$ entier.</p>
<p>$n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1$.</p>
<p>$2k^2+2k$ est un entier, donc $n^2$ est de la forme $2K+1$ : il est impair.</p></details>

<h3>3. Nombres premiers</h3>
<div class="box def"><b>Définition</b>Un entier naturel est <b>premier</b> s’il a <b>exactement deux</b> diviseurs positifs : $1$ et lui-même.</div>
<div class="box retenir"><b>À retenir</b>Les nombres premiers inférieurs à 50 : $2\,;3\,;5\,;7\,;11\,;13\,;17\,;19\,;23\,;29\,;31\,;37\,;41\,;43\,;47$.<br>$1$ n’est <b>pas</b> premier (un seul diviseur). $2$ est le seul nombre premier pair.</div>
<div class="box prop"><b>Décomposition en facteurs premiers</b>Tout entier supérieur ou égal à 2 s’écrit comme un produit de nombres premiers, de façon unique (à l’ordre près).<br>Exemple : $360=2\times180=2\times2\times90=\dots=2^3\times3^2\times5$.</div>

<h3>4. Fractions irréductibles</h3>
<div class="box def"><b>Définition</b>Une fraction $\frac{a}{b}$ est <b>irréductible</b> quand $a$ et $b$ n’ont pas d’autre diviseur commun positif que 1.</div>
<div class="box ex"><b>Exemple</b>$\dfrac{84}{126}=\dfrac{2^2\times3\times7}{2\times3^2\times7}=\dfrac{2}{3}$ (on a simplifié par $2\times3\times7=42$).</div>

<h3>5. En Python</h3>
<p>L’opérateur <code>%</code> donne le reste de la division euclidienne : <code>a % b == 0</code> teste si <code>a</code> est un multiple de <code>b</code>.</p>
<pre><code>def est_premier(n):
    if n &lt; 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True</code></pre>
""",
pieges=[
 r"$1$ n’est pas un nombre premier : il n’a qu’un seul diviseur.",
 r"« $a$ est un multiple de $b$ » et « $a$ est un diviseur de $b$ » ne veulent pas dire la même chose : $12$ est un multiple de $4$, et $4$ est un diviseur de $12$.",
 r"Pour démontrer qu’une propriété est vraie pour <b>tous</b> les entiers, des exemples ne suffisent pas : il faut écrire $n=2k$ ou $n=2k+1$ et calculer. En revanche, <b>un seul contre-exemple</b> suffit à montrer qu’elle est fausse.",
 r"Dans $n=2k+1$, on ne peut pas réutiliser la même lettre $k$ pour un deuxième nombre impair : on écrit $m=2k'+1$.",
],
methodes=[
dict(t="Démontrer qu’un nombre est un multiple de…", html=r"""
<div class="step"><span>1</span><div>Écris chaque nombre avec une lettre : un entier quelconque $n$, un pair $2k$, un impair $2k+1$, trois entiers consécutifs $n$, $n+1$, $n+2$…</div></div>
<div class="step"><span>2</span><div>Calcule l’expression demandée et <b>factorise</b> pour faire apparaître le facteur voulu.</div></div>
<div class="step"><span>3</span><div>Conclus : « comme … est un entier, le nombre est un multiple de … ».</div></div>
<div class="box ex"><b>Exemple</b>La somme de trois entiers consécutifs : $n+(n+1)+(n+2)=3n+3=3(n+1)$. Comme $n+1$ est un entier, cette somme est un multiple de 3.</div>
"""),
dict(t="Décomposer en produit de facteurs premiers", html=r"""
<p>On divise par le plus petit nombre premier possible, et on recommence avec le quotient.</p>
<div class="box ex"><b>Exemple : 252</b>
<table><tr><td>252</td><td>2</td></tr><tr><td>126</td><td>2</td></tr><tr><td>63</td><td>3</td></tr><tr><td>21</td><td>3</td></tr><tr><td>7</td><td>7</td></tr><tr><td>1</td><td></td></tr></table>
Donc $252=2^2\times3^2\times7$.</div>
"""),
dict(t="Rendre une fraction irréductible", html=r"""
<div class="step"><span>1</span><div>Décompose le numérateur et le dénominateur en facteurs premiers.</div></div>
<div class="step"><span>2</span><div>Barre les facteurs communs (autant de fois qu’ils apparaissent des deux côtés).</div></div>
<div class="box ex"><b>Exemple</b>$\dfrac{252}{360}=\dfrac{2^2\times3^2\times7}{2^3\times3^2\times5}=\dfrac{7}{2\times5}=\dfrac{7}{10}$.</div>
<p class="hand" style="font-size:22px;color:var(--red)">Variante rapide : simplifier par 2, par 3… petit à petit, jusqu’à ce que ce ne soit plus possible.</p>
"""),
dict(t="Résoudre un problème de partage", html=r"""
<p>« Faire le <b>plus grand nombre</b> de paquets <b>identiques</b> en utilisant tout » : le nombre de paquets doit diviser chaque quantité ; on cherche le plus grand diviseur commun.</p>
<div class="box ex"><b>Exemple</b>84 roses et 126 tulipes. $84=2^2\times3\times7$ et $126=2\times3^2\times7$. Le plus grand diviseur commun est $2\times3\times7=42$.
On peut faire <b>42 bouquets</b>, chacun avec $84\div42=2$ roses et $126\div42=3$ tulipes.</div>
"""),
dict(t="Tester si un nombre est premier", html=r"""
<p>On essaie de diviser $n$ par les nombres premiers $2,3,5,7,11\dots$ dont le carré ne dépasse pas $n$. Si aucun ne divise $n$, alors $n$ est premier.</p>
<div class="box ex"><b>Exemple : 97</b>$\sqrt{97}<10$ : on teste 2, 3, 5, 7. Aucun ne divise 97, donc 97 est premier. <br><b>Exemple : 91</b> $91=7\times13$ : pas premier (piège classique !).</div>
"""),
],
exos=[
dict(lvl=1,type="vf",q=r"$91$ est un nombre premier.",a=False,hint=r"Essaie de diviser par 7.",sol=r"Faux : $91=7\times13$."),
dict(lvl=1,type="qcm",q=r"Lequel de ces nombres est un multiple de 3 ?",opts=[r"$124$",r"$2\,351$",r"$4\,017$",r"$1\,000$"],a=2,sol=r"Somme des chiffres de $4\,017$ : $4+0+1+7=12$, multiple de 3. (Pour $2\,351$ : $11$, non.)"),
dict(lvl=1,type="num",q=r"Combien l’entier $12$ a-t-il de diviseurs positifs ?",a=6,sol=r"$1,\ 2,\ 3,\ 4,\ 6,\ 12$ : il y en a $6$."),
dict(lvl=1,type="vf",q=r"$1$ est un nombre premier.",a=False,sol=r"Faux : un nombre premier a exactement deux diviseurs ; $1$ n’en a qu’un."),
dict(lvl=2,type="qcm",q=r"La décomposition en facteurs premiers de $360$ est :",opts=[r"$2^3\times3^2\times5$",r"$2^2\times3^2\times10$",r"$2\times3\times60$",r"$2^3\times45$"],a=0,sol=r"$360=2\times2\times2\times3\times3\times5$. Les autres écritures contiennent des facteurs non premiers ($10$, $60$, $45$)."),
dict(lvl=2,type="num",q=r"Écris $\dfrac{84}{126}$ sous forme irréductible.",fields=["Numérateur","Dénominateur"],a=[2,3],sol=r"$\dfrac{84}{126}=\dfrac{2^2\times3\times7}{2\times3^2\times7}=\dfrac23$."),
dict(lvl=2,type="qcm",q=r"Si $n$ est un entier impair, alors $n^2$ est :",opts=["pair","impair","ça dépend de $n$"],a=1,sol=r"$n=2k+1$ donne $n^2=2(2k^2+2k)+1$ : toujours impair."),
dict(lvl=2,type="qcm",q=r"La somme de trois entiers consécutifs est toujours…",opts=["un multiple de 3","un nombre pair","un multiple de 6","un nombre impair"],a=0,sol=r"$n+(n+1)+(n+2)=3(n+1)$ : multiple de 3. Contre-exemple pour « pair » : $1+2+3=6$ mais $2+3+4=9$."),
dict(lvl=2,type="num",q=r"Quel est le plus grand multiple de $7$ inférieur ou égal à $100$ ?",a=98,sol=r"$100=7\times14+2$, donc $7\times14=98$."),
dict(lvl=3,type="num",q=r"Un fleuriste a 84 roses et 126 tulipes. Il veut faire le plus grand nombre de bouquets identiques en utilisant toutes les fleurs. Combien de bouquets ?",a=42,hint=r"Décompose 84 et 126 en facteurs premiers.",sol=r"Le plus grand diviseur commun de $84=2^2\times3\times7$ et $126=2\times3^2\times7$ est $2\times3\times7=42$ : 42 bouquets de 2 roses et 3 tulipes."),
dict(lvl=3,type="open",q=r"Démontre que la somme de deux nombres impairs est un nombre pair.",sol=r"Soient $m=2k+1$ et $n=2k'+1$ ($k,k'$ entiers). $m+n=2k+2k'+2=2(k+k'+1)$. Comme $k+k'+1$ est entier, $m+n$ est pair."),
dict(lvl=3,type="qcm",q=r"En Python, quelle condition teste si l’entier <code>a</code> est un multiple de <code>b</code> ?",opts=["<code>a % b == 0</code>","<code>a / b == 0</code>","<code>a // b == 0</code>","<code>b % a == 0</code>"],a=0,sol=r"<code>a % b</code> est le reste de la division de <code>a</code> par <code>b</code> ; il vaut 0 quand <code>a</code> est un multiple de <code>b</code>."),
],
bilan=dict(titre="Devoir bilan — Arithmétique",duree=45,calc=False,exos=[
dict(intro="",qs=[
 dict(q=r"Donne la liste de tous les diviseurs positifs de $36$.",pts=2,sol=r"$1\,;2\,;3\,;4\,;6\,;9\,;12\,;18\,;36$."),
 dict(q=r"Parmi $51$, $53$, $57$ et $59$, lesquels sont premiers ? Justifie.",pts=2,sol=r"$51=3\times17$ et $57=3\times19$ ne sont pas premiers (somme des chiffres multiple de 3). $53$ et $59$ ne sont divisibles ni par 2, 3, 5, ni 7 : ils sont premiers."),
 dict(q=r"Décompose $252$ en produit de facteurs premiers.",pts=2,sol=r"$252=2^2\times3^2\times7$."),
]),
dict(intro="",qs=[
 dict(q=r"Rends irréductible la fraction $\dfrac{252}{360}$.",pts=2,sol=r"$\dfrac{2^2\times3^2\times7}{2^3\times3^2\times5}=\dfrac{7}{10}$."),
 dict(q=r"Calcule $\dfrac{5}{12}+\dfrac{7}{18}$ ; donne le résultat sous forme irréductible.",pts=2,sol=r"Dénominateur commun $36$ : $\dfrac{15}{36}+\dfrac{14}{36}=\dfrac{29}{36}$ (29 est premier, la fraction est irréductible)."),
 dict(q=r"Un boulanger a 60 croissants et 84 pains au chocolat. Il veut remplir le plus grand nombre possible de sachets identiques, sans reste. Combien de sachets ? Que contient chaque sachet ?",pts=3,sol=r"$60=2^2\times3\times5$, $84=2^2\times3\times7$ ; plus grand diviseur commun : $2^2\times3=12$. <b>12 sachets</b> de $5$ croissants et $7$ pains au chocolat."),
]),
dict(intro=r"<p>Démonstrations et Python.</p>",qs=[
 dict(q=r"Démontre que si $a$ et $b$ sont des multiples de $5$, alors $a+b$ est un multiple de $5$.",pts=2,sol=r"$a=5k$, $b=5k'$ ($k,k'$ entiers), donc $a+b=5(k+k')$ avec $k+k'$ entier : multiple de 5."),
 dict(q=r"Démontre que le carré d’un nombre impair est impair.",pts=2,sol=r"$n=2k+1$, $n^2=4k^2+4k+1=2(2k^2+2k)+1$, impair."),
 dict(q=r"""On considère la fonction Python ci-dessous. Que renvoie <code>mystere(12)</code> ?<pre><code>def mystere(n):
    c = 0
    for d in range(1, n+1):
        if n % d == 0:
            c = c + 1
    return c</code></pre>""",pts=1.5,sol=r"Elle compte les diviseurs de <code>n</code> entre 1 et <code>n</code>. Pour 12 : 1, 2, 3, 4, 6, 12 → elle renvoie <b>6</b>."),
 dict(q=r"Que renvoie <code>mystere(n)</code> lorsque <code>n</code> est un nombre premier ? Pourquoi ?",pts=1.5,sol=r"Un nombre premier a exactement deux diviseurs (1 et lui-même) : la fonction renvoie <b>2</b>."),
]),
]),
)
