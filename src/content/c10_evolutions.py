CH = dict(
id="evolutions", part="stats",
title="Proportions et évolutions",
sub="Proportions · pourcentage de pourcentage · taux d’évolution · coefficient multiplicateur · évolutions successives et réciproques",
objectifs=[
 "Calculer une proportion, une partie connaissant le tout, le tout connaissant une partie.",
 "Calculer une proportion de proportion (pourcentage de pourcentage).",
 "Calculer une variation absolue, un taux d’évolution, un coefficient multiplicateur, et passer de l’un à l’autre.",
 "Traduire « augmenter de $t\\,\\%$ » par « multiplier par $1+\\frac{t}{100}$ ».",
 "Calculer un taux global après des évolutions successives, et un taux réciproque.",
],
fiche=r"""
<h3>1. Proportions</h3>
<div class="box def"><b>Définition</b>Si une sous-population $A$ a $n_A$ éléments dans une population $E$ de $n_E$ éléments, la <b>proportion</b> de $A$ dans $E$ est $p=\dfrac{n_A}{n_E}$. C’est un nombre entre 0 et 1, qu’on peut écrire en pourcentage.</div>
<div class="box retenir"><b>À retenir</b>$$\text{partie}=p\times\text{tout}\qquad\qquad\text{tout}=\frac{\text{partie}}{p}$$</div>
<div class="box prop"><b>Proportion de proportion</b>Si $A\subset B\subset E$ : $p_{A\text{ dans }E}=p_{A\text{ dans }B}\times p_{B\text{ dans }E}$.<br>Exemple : 60 % des élèves sont des filles, et 25 % des filles font de la musique. Alors $0{,}25\times0{,}6=0{,}15$ : 15 % des élèves sont des filles musiciennes.</div>

<h3>2. Évolutions</h3>
<p>Une grandeur passe d’une valeur de départ $V_1$ à une valeur d’arrivée $V_2$ ($V_1\neq0$).</p>
<div class="box def"><b>Définitions</b>
<ul><li><b>Variation absolue</b> : $V_2-V_1$ (dans l’unité de la grandeur).</li>
<li><b>Taux d’évolution</b> : $t=\dfrac{V_2-V_1}{V_1}$ (souvent en %, positif pour une hausse, négatif pour une baisse).</li>
<li><b>Coefficient multiplicateur</b> : $CM=\dfrac{V_2}{V_1}$, donc $V_2=CM\times V_1$.</li></ul></div>
<div class="box retenir"><b>Le lien essentiel</b>$$CM=1+t$$
<ul><li>Augmenter de $5\,\%$, c’est multiplier par $1{,}05$.</li><li>Diminuer de $5\,\%$, c’est multiplier par $0{,}95$.</li><li>Augmenter de $100\,\%$, c’est doubler ($\times2$).</li></ul></div>

<h3>3. Évolutions successives</h3>
<div class="box prop"><b>Propriété</b>Pour des évolutions successives, on <b>multiplie</b> les coefficients multiplicateurs : $CM_{\text{global}}=CM_1\times CM_2$. Le taux global vaut $CM_{\text{global}}-1$.</div>
<div class="box ex"><b>Exemple</b>Une hausse de 20 % puis une baisse de 20 % : $1{,}2\times0{,}8=0{,}96$, soit une <b>baisse de 4 %</b> (et non 0 % !).</div>

<h3>4. Évolution réciproque</h3>
<div class="box prop"><b>Propriété</b>L’évolution qui ramène à la valeur de départ a pour coefficient $\dfrac{1}{CM}$.</div>
<div class="box ex"><b>Exemple</b>Après une hausse de 25 % ($\times1{,}25$), pour revenir au prix initial : $\frac1{1{,}25}=0{,}8$, soit une baisse de 20 %.</div>
""",
pieges=[
 r"Les pourcentages successifs ne s’additionnent pas : $+20\,\%$ puis $-20\,\%$ ne donne pas $0\,\%$ mais $-4\,\%$.",
 r"Le taux se calcule par rapport à la valeur de <b>départ</b> : $\dfrac{V_2-V_1}{V_1}$, on divise par $V_1$.",
 r"Pour retrouver un prix avant une hausse de 20 %, on <b>divise</b> par 1,2 ; on ne retire pas 20 % du nouveau prix.",
 r"Un coefficient multiplicateur inférieur à 1 correspond à une baisse : $0{,}85$ = baisse de 15 %, pas de 85 %.",
],
methodes=[
dict(t="Calculer une proportion, une partie, le tout", html=r"""
<div class="box ex"><b>Exemples</b>
<ul><li>12 élèves sur 30 sont internes : $\frac{12}{30}=0{,}4=40\,\%$.</li>
<li>15 % de 240 : $0{,}15\times240=36$.</li>
<li>30 % d’une classe représente 9 élèves : tout $=\frac{9}{0{,}3}=30$ élèves.</li></ul></div>
"""),
dict(t="Calculer un taux d’évolution", html=r"""
<div class="step"><span>1</span><div>Repère la valeur de départ $V_1$ et d’arrivée $V_2$.</div></div>
<div class="step"><span>2</span><div>Calcule $\dfrac{V_2}{V_1}$ (le coefficient), puis enlève 1 (le taux).</div></div>
<div class="box ex"><b>Exemple</b>Un prix passe de 80 € à 92 €. $\frac{92}{80}=1{,}15$, donc $t=0{,}15=+15\,\%$.</div>
"""),
dict(t="Retrouver la valeur de départ", html=r"""
<div class="box ex"><b>Exemple</b>Après une hausse de 20 %, un article coûte 54 €. $V_1\times1{,}2=54$ donc $V_1=\frac{54}{1{,}2}=45$ €.</div>
"""),
dict(t="Évolutions successives et réciproques", html=r"""
<div class="step"><span>1</span><div>Traduis chaque évolution en coefficient multiplicateur.</div></div>
<div class="step"><span>2</span><div>Multiplie-les (successives) ou prends l’inverse (réciproque).</div></div>
<div class="step"><span>3</span><div>Reviens au taux : $t=CM-1$.</div></div>
<div class="box ex"><b>Exemple</b>Trois hausses de 10 % : $1{,}1^3=1{,}331$, soit $+33{,}1\,\%$. Pour annuler une hausse de 60 % : $\frac1{1{,}6}=0{,}625$, soit une baisse de 37,5 %.</div>
"""),
],
exos=[
dict(lvl=1,type="num",q=r"12 élèves sur 30 sont internes. Quel pourcentage cela représente-t-il ?",a=40,unit="%",sol=r"$\frac{12}{30}=0{,}4=40\,\%$."),
dict(lvl=1,type="num",q=r"Calcule 15 % de 240.",a=36,sol=r"$0{,}15\times240=36$."),
dict(lvl=1,type="num",q=r"Par quel nombre multiplie-t-on un prix qui augmente de 7 % ?",a=1.07,sol=r"$1+0{,}07=1{,}07$."),
dict(lvl=1,type="num",q=r"Par quel nombre multiplie-t-on un prix qui baisse de 12 % ?",a=0.88,sol=r"$1-0{,}12=0{,}88$."),
dict(lvl=2,type="num",q=r"Un prix passe de 80 € à 92 €. Quel est le taux d’évolution, en % ?",a=15,unit="%",sol=r"$\frac{92-80}{80}=0{,}15$."),
dict(lvl=2,type="num",q=r"Après une hausse de 20 %, un article coûte 54 €. Quel était son prix initial ?",a=45,unit="€",hint=r"Prix initial × 1,2 = 54.",sol=r"$\frac{54}{1{,}2}=45$ €. (Enlever 20 % de 54 donnerait 43,20 € : faux !)"),
dict(lvl=2,type="num",q=r"Une hausse de 20 % est suivie d’une baisse de 20 %. Quel est le taux global, en % ?",a=-4,unit="%",sol=r"$1{,}2\times0{,}8=0{,}96$ : $-4\,\%$."),
dict(lvl=2,type="num",q=r"60 % des élèves d’un lycée sont des filles, et 25 % des filles font de la musique. Quel pourcentage des élèves sont des filles qui font de la musique ?",a=15,unit="%",sol=r"$0{,}25\times0{,}6=0{,}15$."),
dict(lvl=2,type="qcm",q=r"Une baisse de 30 % suivie d’une hausse de 30 % correspond à :",opts=[r"une baisse de 9 %","aucune évolution",r"une hausse de 9 %",r"une baisse de 6 %"],a=0,sol=r"$0{,}7\times1{,}3=0{,}91$ : baisse de 9 %."),
dict(lvl=2,type="num",q=r"Un prix augmente de 25 %. Quelle évolution (en %) permet de revenir au prix de départ ?",a=-20,unit="%",sol=r"$\frac1{1{,}25}=0{,}8$ : baisse de 20 %."),
dict(lvl=3,type="num",q=r"Une population augmente de 10 % par an pendant 3 ans. Quel est le taux global, en % ?",a=33.1,unit="%",sol=r"$1{,}1^3=1{,}331$ : $+33{,}1\,\%$ (et non 30 %)."),
dict(lvl=3,type="num",q=r"Un lycée compte 400 élèves ; 35 % sont en Seconde, et 20 % des Secondes font du latin. Combien d’élèves de Seconde font du latin ?",a=28,sol=r"$400\times0{,}35\times0{,}2=28$."),
dict(lvl=3,type="qcm",q=r"Un prix a doublé. Son taux d’évolution est :",opts=[r"$+100\,\%$",r"$+200\,\%$",r"$+50\,\%$",r"$+2\,\%$"],a=0,sol=r"$CM=2=1+t$, donc $t=1=100\,\%$."),
dict(lvl=3,type="num",q=r"Quelle baisse (en %) annule une hausse de 60 % ?",a=-37.5,unit="%",sol=r"$\frac1{1{,}6}=0{,}625$, soit $-37{,}5\,\%$."),
],
bilan=dict(titre="Devoir bilan — Proportions et évolutions",duree=50,calc=True,exos=[
dict(intro=r"<p>Un lycée compte 1 200 élèves. 30 % sont en Seconde, et 55 % des élèves de Seconde sont des filles.</p>",qs=[
 dict(q=r"Combien y a-t-il d’élèves en Seconde ?",pts=1.5,sol=r"$0{,}3\times1\,200=360$."),
 dict(q=r"Combien y a-t-il de filles en Seconde ?",pts=1.5,sol=r"$0{,}55\times360=198$."),
 dict(q=r"Quel pourcentage des élèves du lycée sont des filles de Seconde ?",pts=1.5,sol=r"$0{,}55\times0{,}3=0{,}165=16{,}5\,\%$ (ou $\frac{198}{1\,200}$)."),
 dict(q=r"450 élèves du lycée sont demi-pensionnaires. Quelle proportion, en % ?",pts=1.5,sol=r"$\frac{450}{1\,200}=0{,}375=37{,}5\,\%$."),
]),
dict(intro=r"<p>En janvier, un vélo coûte 450 €. Son prix augmente de 8 % en mars, puis baisse de 15 % pendant les soldes.</p>",qs=[
 dict(q=r"Calcule le prix en mars.",pts=1.5,sol=r"$450\times1{,}08=486$ €."),
 dict(q=r"Calcule le prix pendant les soldes.",pts=1.5,sol=r"$486\times0{,}85=413{,}10$ €."),
 dict(q=r"Calcule le taux d’évolution global entre janvier et les soldes.",pts=2,sol=r"$1{,}08\times0{,}85=0{,}918$ : baisse de 8,2 %."),
 dict(q=r"Quel taux d’évolution permettrait de revenir de 413,10 € à 450 € ? (arrondi à 0,01 %)",pts=1.5,sol=r"$\frac{450}{413{,}1}\approx1{,}0893$ : hausse d’environ 8,93 %."),
 dict(q=r"Explique pourquoi l’évolution globale n’est pas $+8-15=-7\,\%$.",pts=1.5,sol=r"La baisse de 15 % s’applique au prix de mars (486 €), pas au prix de janvier : les taux ne s’additionnent pas, ce sont les coefficients qui se multiplient."),
]),
dict(intro=r"<p>Le nombre d’abonnés d’une chaîne vidéo passe de 12 000 à 15 000 en un an.</p>",qs=[
 dict(q=r"Calcule la variation absolue.",pts=1.5,sol=r"$15\,000-12\,000=3\,000$ abonnés."),
 dict(q=r"Calcule le taux d’évolution.",pts=1.5,sol=r"$\frac{3\,000}{12\,000}=0{,}25=25\,\%$."),
 dict(q=r"Donne le coefficient multiplicateur.",pts=1.5,sol=r"$\frac{15\,000}{12\,000}=1{,}25$."),
 dict(q=r"Si le taux reste le même l’année suivante, combien d’abonnés y aura-t-il ?",pts=1.5,sol=r"$15\,000\times1{,}25=18\,750$."),
]),
]),
)
