CH = dict(
id="python", part="transversal",
title="Algorithmique et programmation en Python",
sub="Variables et types · conditions · boucles for et while · fonctions · hasard · algorithmes du programme",
objectifs=[
 "Connaître les types de variables : entier, flottant, booléen, chaîne de caractères.",
 "Écrire une affectation, une séquence d’instructions, une instruction conditionnelle.",
 "Programmer une boucle bornée (<code>for</code>) et une boucle non bornée (<code>while</code>).",
 "Écrire, appeler, lire et modifier une fonction à un ou plusieurs arguments.",
 "Utiliser une fonction qui renvoie un nombre aléatoire pour simuler une expérience.",
 "Faire tourner un programme « à la main » ; passer du langage naturel à Python et inversement.",
 "Connaître les algorithmes du programme : multiples, balayage, première puissance, simulations.",
],
fiche=r"""
<p class="box ex" style="font-size:15px"><b>Partie transversale</b>La programmation est travaillée tout au long de l’année, dans tous les chapitres. Les exemples ci-dessous rassemblent l’essentiel à savoir.</p>
<h3>1. Variables et types</h3>
<div class="box def"><b>Types</b>
<ul><li><code>int</code> (entier) : <code>n = 5</code></li><li><code>float</code> (flottant, nombre à virgule) : <code>x = 2.5</code> (avec un <b>point</b>)</li>
<li><code>str</code> (chaîne de caractères) : <code>mot = "bonjour"</code></li><li><code>bool</code> (booléen) : <code>True</code> ou <code>False</code></li></ul></div>
<div class="box retenir"><b>Affectation et comparaison</b><code>a = a + 1</code> signifie « a prend la valeur a + 1 » (en langage naturel : $a\leftarrow a+1$). Pour <b>comparer</b>, on écrit <code>==</code> (égal), <code>!=</code> (différent), <code>&lt;</code>, <code>&lt;=</code>…<br>Opérations : <code>**</code> puissance, <code>%</code> reste de la division, <code>//</code> quotient entier.</div>

<h3>2. Instruction conditionnelle</h3>
<pre><code>if note &gt;= 10:
    print("admis")
elif note &gt;= 8:
    print("oral de rattrapage")
else:
    print("refusé")</code></pre>
<p>Les <b>deux-points</b> et le <b>décalage</b> (indentation) sont obligatoires : ils indiquent ce qui est dans le bloc.</p>

<h3>3. Boucles</h3>
<div class="box def"><b>Boucle bornée</b> (on sait combien de fois) : <code>for i in range(n):</code> répète $n$ fois, <code>i</code> prenant les valeurs $0, 1, \dots, n-1$. <code>range(a, b)</code> va de $a$ à $b-1$.</div>
<div class="box def"><b>Boucle non bornée</b> (on répète tant qu’une condition est vraie) : <code>while condition:</code>. Attention à faire évoluer la condition, sinon la boucle ne s’arrête jamais.</div>
<pre><code>s = 0
for k in range(1, 4):     # k vaut 1, puis 2, puis 3
    s = s + k
# s vaut 6

u = 1
n = 0
while u &lt; 100:            # tant que u est inférieur à 100
    u = 2 * u
    n = n + 1
# u vaut 128 et n vaut 7</code></pre>

<h3>4. Fonctions</h3>
<pre><code>def aire_rectangle(L, l):     # deux arguments
    return L * l

aire_rectangle(5, 3)          # appel : renvoie 15</code></pre>
<p><code>return</code> renvoie le résultat (la fonction s’arrête). C’est différent de <code>print</code>, qui ne fait qu’afficher.</p>

<h3>5. Le hasard</h3>
<pre><code>from random import random, randint
random()          # un flottant au hasard dans [0 ; 1[
randint(1, 6)     # un entier au hasard entre 1 et 6 (inclus) : un dé</code></pre>

<h3>6. Algorithmes du programme</h3>
<details class="demo"><summary>Encadrer $\sqrt2$ par balayage</summary>
<pre><code>def encadre_racine2(n):
    pas = 10**(-n)
    x = 1
    while x * x &lt; 2:
        x = x + pas
    return x - pas, x     # x - pas &lt; √2 ≤ x</code></pre></details>
<details class="demo"><summary>Première puissance qui dépasse un seuil</summary>
<pre><code>def premiere_puissance(q, seuil):
    n = 0
    while q**n &lt;= seuil:
        n = n + 1
    return n              # premier n tel que q**n &gt; seuil</code></pre></details>
<details class="demo"><summary>Tester si un nombre est multiple d’un autre / premier</summary>
<pre><code>def est_multiple(a, b):
    return a % b == 0

def est_premier(n):
    if n &lt; 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True</code></pre></details>
<details class="demo"><summary>Longueur approchée d’une portion de courbe</summary>
<p>On remplace la courbe par $n$ petits segments et on additionne leurs longueurs (Pythagore).</p>
<pre><code>from math import sqrt
def f(x):
    return x**2

def longueur(a, b, n):
    h = (b - a) / n
    L = 0
    for i in range(n):
        x1 = a + i * h
        x2 = x1 + h
        L = L + sqrt((x2 - x1)**2 + (f(x2) - f(x1))**2)
    return L     # longueur(0, 1, 1000) ≈ 1.4789</code></pre></details>
<details class="demo"><summary>Simuler une expérience (fréquence)</summary>
<pre><code>from random import random
def frequence(n, p):
    c = 0
    for i in range(n):
        if random() &lt; p:     # événement de probabilité p
            c = c + 1
    return c / n</code></pre></details>
""",
pieges=[
 r"En Python, les nombres décimaux s’écrivent avec un <b>point</b> : <code>2.5</code>, pas <code>2,5</code>.",
 r"<code>=</code> affecte une valeur, <code>==</code> compare. <code>if x = 3:</code> provoque une erreur.",
 r"<code>range(5)</code> donne 0, 1, 2, 3, 4 (cinq valeurs, mais 5 n’en fait pas partie).",
 r"<code>x**2</code> et non <code>x^2</code> pour une puissance.",
 r"Oublier l’indentation ou les deux-points après <code>if</code>, <code>for</code>, <code>while</code>, <code>def</code> : erreur de syntaxe.",
],
methodes=[
dict(t="Faire tourner un programme à la main", html=r"""
<p>On fait un tableau avec une colonne par variable et une ligne par étape.</p>
<pre><code>a = 3
b = 5
a = a + b
b = a - b</code></pre>
<table><tr><th>Étape</th><th>a</th><th>b</th></tr><tr><td>1</td><td>3</td><td>–</td></tr><tr><td>2</td><td>3</td><td>5</td></tr><tr><td>3</td><td>8</td><td>5</td></tr><tr><td>4</td><td>8</td><td>3</td></tr></table>
"""),
dict(t="Écrire une fonction à partir d’une formule", html=r"""
<div class="step"><span>1</span><div>Choisis un nom parlant et les arguments (les données).</div></div>
<div class="step"><span>2</span><div>Écris le calcul et renvoie le résultat avec <code>return</code>.</div></div>
<pre><code>def prix_ttc(ht):
    return ht * 1.2      # TVA de 20 %</code></pre>
"""),
dict(t="Choisir entre for et while", html=r"""
<ul><li>On connaît le <b>nombre de répétitions</b> (lancer 100 fois un dé, calculer 10 termes) : <code>for</code>.</li>
<li>On répète <b>jusqu’à ce que</b> quelque chose arrive (dépasser un seuil, obtenir un 6) : <code>while</code>.</li></ul>
<pre><code>from random import randint
def attente_six():
    n = 1
    while randint(1, 6) != 6:
        n = n + 1
    return n     # nombre de lancers pour obtenir le premier 6</code></pre>
"""),
],
exos=[
dict(lvl=1,type="qcm",q=r"Quel est le type de la valeur <code>3.0</code> ?",opts=["<code>float</code>","<code>int</code>","<code>str</code>","<code>bool</code>"],a=0,sol=r"Le point indique un flottant (nombre à virgule), même si la valeur est entière."),
dict(lvl=1,type="num",q=r"""Que vaut <code>b</code> à la fin ?<pre><code>a = 3
b = 5
a = a + b
b = a - b</code></pre>""",a=3,sol=r"$a$ devient 8, puis $b=8-5=3$."),
dict(lvl=1,type="num",q=r"""Que vaut <code>s</code> à la fin ?<pre><code>s = 0
for i in range(5):
    s = s + i</code></pre>""",a=10,sol=r"<code>i</code> prend les valeurs 0, 1, 2, 3, 4 : $s=0+1+2+3+4=10$."),
dict(lvl=1,type="qcm",q=r"Que fait <code>==</code> en Python ?",opts=["il teste l’égalité de deux valeurs","il affecte une valeur à une variable","il calcule un carré","il affiche un résultat"],a=0,sol=r"<code>==</code> compare et donne <code>True</code> ou <code>False</code>."),
dict(lvl=2,type="num",q=r"""Que vaut <code>n</code> à la fin ?<pre><code>u = 1
n = 0
while u &lt; 100:
    u = 2 * u
    n = n + 1</code></pre>""",a=7,sol=r"$u$ prend les valeurs 2, 4, 8, 16, 32, 64, 128 : 7 tours."),
dict(lvl=2,type="num",q=r"""Que renvoie <code>f(-2)</code> ?<pre><code>def f(x):
    return 3*x**2 - 1</code></pre>""",a=11,sol=r"$3\times(-2)^2-1=3\times4-1=11$. (<code>**</code> passe avant le signe.)"),
dict(lvl=2,type="qcm",q=r"""Que renvoie <code>appreciation(12)</code> ?<pre><code>def appreciation(note):
    if note &gt;= 16:
        return "Très bien"
    elif note &gt;= 12:
        return "Bien"
    elif note &gt;= 10:
        return "Assez bien"
    else:
        return "Insuffisant"</code></pre>""",opts=['"Bien"','"Assez bien"','"Très bien"','"Insuffisant"'],a=0,sol=r"$12\ge16$ est faux, $12\ge12$ est vrai : on renvoie « Bien » et la fonction s’arrête."),
dict(lvl=2,type="num",q=r"Combien de fois la boucle <code>for i in range(3, 8):</code> s’exécute-t-elle ?",a=5,sol=r"<code>i</code> vaut 3, 4, 5, 6, 7 : 5 fois."),
dict(lvl=2,type="qcm",q=r"Quelle condition teste si l’entier <code>n</code> est divisible par 7 ?",opts=["<code>n % 7 == 0</code>","<code>n / 7 == 0</code>","<code>n % 7 == 7</code>","<code>7 % n == 0</code>"],a=0,sol=r"Le reste de la division de <code>n</code> par 7 doit être nul."),
dict(lvl=3,type="num",q=r"""Que renvoie <code>premiere_puissance(1.5, 10)</code> ?<pre><code>def premiere_puissance(q, seuil):
    n = 0
    while q**n &lt;= seuil:
        n = n + 1
    return n</code></pre>""",a=6,hint=r"Calcule $1{,}5^5$ et $1{,}5^6$.",sol=r"$1{,}5^5\approx7{,}59\le10$ et $1{,}5^6\approx11{,}39>10$ : la fonction renvoie 6."),
dict(lvl=3,type="num",q=r"""Avec la fonction <code>encadre_racine2</code> de la fiche, <code>encadre_racine2(1)</code> renvoie deux nombres. Quel est le plus grand ?<pre><code>def encadre_racine2(n):
    pas = 10**(-n)
    x = 1
    while x * x &lt; 2:
        x = x + pas
    return x - pas, x</code></pre>""",a=1.5,tol=0.001,sol=r"Avec un pas de 0,1 : $1{,}4^2=1{,}96<2$ mais $1{,}5^2=2{,}25\ge2$. On s’arrête à $x=1{,}5$ ; elle renvoie $(1{,}4\,;1{,}5)$."),
dict(lvl=3,type="open",q=r"Écris une fonction <code>prix_ttc(ht)</code> qui renvoie le prix TTC d’un article, la TVA étant de 20 %.",sol=r"""<pre><code>def prix_ttc(ht):
    return ht * 1.2</code></pre>Augmenter de 20 %, c’est multiplier par 1,2."""),
dict(lvl=3,type="qcm",q=r"Dans un programme, <code>if random() &lt; 0.3:</code> permet de simuler…",opts=["un événement de probabilité 0,3","un événement de probabilité 0,7","un nombre entier entre 0 et 3","un événement impossible"],a=0,sol=r"<code>random()</code> est uniforme sur $[0\,;1[$ : il est inférieur à 0,3 dans 30 % des cas."),
dict(lvl=3,type="open",q=r"Écris une fonction qui simule des lancers de dé jusqu’à obtenir un 6, et renvoie le nombre de lancers effectués.",sol=r"""<pre><code>from random import randint
def attente_six():
    n = 1
    while randint(1, 6) != 6:
        n = n + 1
    return n</code></pre>On ne sait pas à l’avance combien de lancers il faudra : boucle <code>while</code>."""),
],
bilan=dict(titre="Devoir bilan — Algorithmique et Python",duree=50,calc=True,exos=[
dict(intro=r"<p>Variables et conditions.</p>",qs=[
 dict(q=r"""Donne les valeurs de <code>a</code> et <code>b</code> à la fin :<pre><code>a = 7
b = a * 2 - 3
a = b + a</code></pre>""",pts=2,sol=r"$b=14-3=11$, puis $a=11+7=18$."),
 dict(q=r"""Que renvoient <code>tarif(12)</code>, <code>tarif(30)</code> et <code>tarif(4)</code> ?<pre><code>def tarif(age):
    if age &lt; 12:
        return 5
    elif age &lt; 18:
        return 8
    else:
        return 11</code></pre>""",pts=2,sol=r"<code>tarif(12)</code> : $12<12$ faux, $12<18$ vrai → 8. <code>tarif(30)</code> → 11. <code>tarif(4)</code> → 5."),
 dict(q=r"Modifie la fonction pour que les personnes de 65 ans ou plus paient 7 €.",pts=2,sol=r"""<pre><code>def tarif(age):
    if age &lt; 12:
        return 5
    elif age &lt; 18:
        return 8
    elif age &gt;= 65:
        return 7
    else:
        return 11</code></pre>"""),
]),
dict(intro=r"<p>Boucles.</p>",qs=[
 dict(q=r"""Que vaut <code>s</code> à la fin ?<pre><code>s = 0
for k in range(1, 6):
    s = s + k**2</code></pre>""",pts=2,sol=r"$1+4+9+16+25=55$."),
 dict(q=r"""Un capital de 1 000 € rapporte 3 % par an. Explique ce que fait ce programme et donne la valeur affichée.<pre><code>c = 1000
n = 0
while c &lt; 1200:
    c = c * 1.03
    n = n + 1
print(n)</code></pre>""",pts=2.5,sol=r"Il compte le nombre d’années pour que le capital atteigne au moins 1 200 €. $1{,}03^6\approx1{,}194$ et $1{,}03^7\approx1{,}230$ : il affiche <b>7</b>."),
 dict(q=r"""Complète la fonction pour qu’elle renvoie le plus petit entier $n$ tel que $2^n$ dépasse strictement <code>seuil</code>, puis donne <code>plus_petit(1000)</code>.<pre><code>def plus_petit(seuil):
    n = 0
    while ............:
        n = ..........
    return n</code></pre>""",pts=2.5,sol=r"<code>while 2**n &lt;= seuil:</code> et <code>n = n + 1</code>. $2^9=512$ et $2^{10}=1\,024$ : <code>plus_petit(1000)</code> renvoie 10."),
]),
dict(intro=r"""<p>Simulation.</p><pre><code>from random import randint
def lancer():
    return randint(1, 6) + randint(1, 6)

def experience(N):
    c = 0
    for i in range(N):
        if lancer() == 7:
            c = c + 1
    return c / N</code></pre>""",qs=[
 dict(q=r"Que simule la fonction <code>lancer()</code> ?",pts=2,sol=r"Le lancer de deux dés équilibrés : elle renvoie la somme des deux résultats."),
 dict(q=r"Que renvoie <code>experience(N)</code> ?",pts=2,sol=r"La fréquence des sommes égales à 7 sur $N$ lancers de deux dés."),
 dict(q=r"<code>experience(10000)</code> renvoie environ 0,167. Explique ce résultat.",pts=3,sol=r"La probabilité d’obtenir une somme de 7 est $\frac{6}{36}=\frac16\approx0{,}167$ (6 cases sur 36 dans le tableau des sommes). D’après la loi des grands nombres, pour $N$ grand la fréquence est proche de la probabilité."),
]),
]),
)
