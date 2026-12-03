from _pc import lewis

def _tp():
    rows = [
        [(1, "H"), None, None, None, None, None, None, (2, "He")],
        [(3, "Li"), (4, "Be"), (5, "B"), (6, "C"), (7, "N"), (8, "O"), (9, "F"), (10, "Ne")],
        [(11, "Na"), (12, "Mg"), (13, "Al"), (14, "Si"), (15, "P"), (16, "S"), (17, "Cl"), (18, "Ar")],
    ]
    cols = ["1", "2", "13", "14", "15", "16", "17", "18"]
    h = '<table class="tp"><tr><th></th>' + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
    for i, r in enumerate(rows):
        h += f"<tr><th>{i+1}</th>"
        for j, c in enumerate(r):
            if c is None:
                h += '<td style="border:0"></td>'
            else:
                fam = ' style="background:var(--hl)"' if j == 7 else (' style="background:var(--soft)"' if j in (0, 6) and c[0] != 1 else "")
                h += f'<td{fam}><small style="font-size:11px;color:var(--mut)">{c[0]}</small><br><b>{c[1]}</b></td>'
        h += "</tr>"
    return h + "</table>"

TP = _tp()
H2O = lewis(220, 130, [(110, 52, "O"), (52, 100, "H"), (168, 100, "H")], [(0, 1, 1), (0, 2, 1)], [(0, 55), (0, 125)], "Schéma de Lewis de l’eau : O lié à deux H, deux doublets non liants sur O", 220)
NH3 = lewis(220, 140, [(110, 58, "N"), (50, 96, "H"), (170, 96, "H"), (110, 122, "H")], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], [(0, 90)], "Schéma de Lewis de l’ammoniac : N lié à trois H, un doublet non liant", 220)
CH4 = lewis(200, 170, [(100, 85, "C"), (100, 24, "H"), (100, 146, "H"), (36, 85, "H"), (164, 85, "H")], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], [], "Schéma de Lewis du méthane : C lié à quatre H", 200)
CO2 = lewis(260, 100, [(130, 50, "C"), (60, 50, "O"), (200, 50, "O")], [(0, 1, 2), (0, 2, 2)], [(1, 90), (1, 270), (2, 90), (2, 270)], "Schéma de Lewis du dioxyde de carbone : O=C=O avec deux doublets non liants sur chaque O", 260)
HCL = lewis(200, 100, [(60, 50, "H"), (130, 50, "Cl")], [(0, 1, 1)], [(1, 90), (1, 270), (1, 0)], "Schéma de Lewis du chlorure d’hydrogène : H–Cl avec trois doublets non liants sur Cl", 200)
N2 = lewis(220, 100, [(80, 50, "N"), (150, 50, "N")], [(0, 1, 3)], [(0, 180), (1, 0)], "Schéma de Lewis du diazote : triple liaison, un doublet non liant sur chaque N", 220)
CONF = r"""<table class="stack"><tr><th>Atome</th><th>$Z$</th><th>Configuration</th><th>Électrons de valence</th></tr>
<tr><td>H</td><td>1</td><td>$1s^1$</td><td>1</td></tr><tr><td>C</td><td>6</td><td>$1s^2\,2s^2\,2p^2$</td><td>4</td></tr>
<tr><td>O</td><td>8</td><td>$1s^2\,2s^2\,2p^4$</td><td>6</td></tr><tr><td>Ne</td><td>10</td><td>$1s^2\,2s^2\,2p^6$</td><td>8</td></tr>
<tr><td>Na</td><td>11</td><td>$1s^2\,2s^2\,2p^6\,3s^1$</td><td>1</td></tr><tr><td>Cl</td><td>17</td><td>$1s^2\,2s^2\,2p^6\,3s^2\,3p^5$</td><td>7</td></tr></table>"""
IONS = r"""<table class="stack"><tr><th>Ion</th><th>Nom</th><th>Comment il se forme</th></tr>
<tr><td>$\mathrm{H^+}$</td><td>ion hydrogène</td><td>H perd 1 électron</td></tr>
<tr><td>$\mathrm{Na^+}$, $\mathrm{K^+}$</td><td>ions sodium, potassium</td><td>perdent 1 électron (configuration du néon, de l’argon)</td></tr>
<tr><td>$\mathrm{Mg^{2+}}$, $\mathrm{Ca^{2+}}$</td><td>ions magnésium, calcium</td><td>perdent 2 électrons</td></tr>
<tr><td>$\mathrm{F^-}$, $\mathrm{Cl^-}$</td><td>ions fluorure, chlorure</td><td>gagnent 1 électron (configuration du néon, de l’argon)</td></tr></table>"""

CH = dict(
id="pcelectrons", part="matiere",
title="Électrons, tableau périodique, ions et molécules",
sub="Configuration électronique · électrons de valence · familles · ions monoatomiques · composés ioniques · schémas de Lewis",
objectifs=[
 "Écrire la configuration électronique d’un atome ($Z\\le18$) avec les sous-couches 1s, 2s, 2p, 3s, 3p.",
 "Trouver les électrons de valence et relier la configuration à la position dans le tableau périodique (période, colonne, bloc s ou p).",
 "Connaître les familles : alcalins, halogènes, gaz nobles.",
 "Expliquer la formation des ions $\\mathrm{H^+}$, $\\mathrm{Na^+}$, $\\mathrm{K^+}$, $\\mathrm{Ca^{2+}}$, $\\mathrm{Mg^{2+}}$, $\\mathrm{Cl^-}$, $\\mathrm{F^-}$ par la stabilité des gaz nobles.",
 "Écrire la formule d’un composé ionique grâce à l’électroneutralité ; utiliser le vocabulaire atome, molécule, cation, anion.",
 "Établir un schéma de Lewis (doublets liants et non liants) pour des molécules simples ; relier liaison et énergie.",
],
fiche=r"""
<h3>1. Configuration électronique</h3>
<p>Les électrons se répartissent dans des <b>sous-couches</b>, qu’on remplit dans l’ordre : $1s$ (2 électrons maximum), $2s$ (2), $2p$ (6), $3s$ (2), $3p$ (6). On écrit le nombre d’électrons en exposant.</p>
<div class="box ex"><b>Exemple</b>Oxygène, $Z=8$ : $1s^2\,2s^2\,2p^4$ (2 + 2 + 4 = 8 électrons).</div>
<div class="box def"><b>Électrons de valence</b>Ce sont les électrons de la <b>dernière couche</b> occupée (le nombre $n$ le plus grand). Pour l’oxygène : couche 2, avec $2+4=6$ électrons de valence.</div>
""" + CONF + r"""

<h3>2. Le tableau périodique</h3>
<p>Les éléments sont rangés par $Z$ croissant. La <b>période</b> (ligne) correspond à la dernière couche $n$ occupée ; dans une même <b>colonne</b>, les atomes ont le même nombre d’électrons de valence et des propriétés chimiques voisines : c’est une <b>famille</b>.</p>
""" + TP + r"""
<div class="box retenir"><b>Familles à connaître</b>
<ul><li>Colonne 1 (sauf H) : <b>alcalins</b> (Li, Na, K…), 1 électron de valence.</li>
<li>Colonne 17 : <b>halogènes</b> (F, Cl…), 7 électrons de valence.</li>
<li>Colonne 18 : <b>gaz nobles</b> (He, Ne, Ar), couche externe pleine : très stables, ils ne réagissent presque pas.</li></ul>
Bloc s : colonnes 1 et 2 (dernière sous-couche s) ; bloc p : colonnes 13 à 18.</div>

<h3>3. Les ions monoatomiques</h3>
<div class="box prop"><b>Règle de stabilité</b>Un atome gagne ou perd des électrons pour acquérir la configuration électronique du <b>gaz noble le plus proche</b> (2 électrons externes pour l’hélium : <b>règle du duet</b> ; 8 pour les autres : <b>règle de l’octet</b>).</div>
<div class="box ex"><b>Exemples</b>Na ($1s^2\,2s^2\,2p^6\,3s^1$) perd 1 électron → $\mathrm{Na^+}$ ($1s^2\,2s^2\,2p^6$, comme le néon). Cl ($\dots3s^2\,3p^5$) gagne 1 électron → $\mathrm{Cl^-}$ (comme l’argon).</div>
""" + IONS + r"""
<div class="box def"><b>Vocabulaire</b>Un <b>cation</b> est un ion positif (il a perdu des électrons), un <b>anion</b> un ion négatif (il en a gagné). Une <b>espèce chimique</b> est un ensemble d’entités identiques : atomes, molécules ou ions.</div>
<div class="box prop"><b>Composés ioniques</b>Un solide ionique (comme le sel) est <b>électriquement neutre</b> : il contient autant de charges + que de charges −. Ions $\mathrm{Ca^{2+}}$ et $\mathrm{Cl^-}$ : il faut deux $\mathrm{Cl^-}$ pour un $\mathrm{Ca^{2+}}$, donc la formule est $\mathrm{CaCl_2}$.</div>

<h3>4. Les molécules et le schéma de Lewis</h3>
<p>Dans une <b>molécule</b>, des atomes mettent en commun des électrons de valence par paires : chaque <b>liaison covalente</b> est un <b>doublet liant</b> (un trait entre les atomes). Les paires d’électrons de valence qui ne sont pas partagées sont des <b>doublets non liants</b> (traits autour de l’atome, en rouge ici).</p>
<div class="box retenir"><b>Nombre de liaisons</b>Chaque atome forme assez de liaisons pour obtenir un duet (H) ou un octet (C, N, O, Cl…) : H forme 1 liaison, O 2, N 3, C 4, Cl 1.</div>
<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:4px 24px">""" + H2O + NH3 + CH4 + CO2 + HCL + N2 + r"""</div>
<p style="text-align:center;font-size:14.5px;color:var(--mut)">Eau, ammoniac, méthane, dioxyde de carbone, chlorure d’hydrogène, diazote.</p>
<div class="box prop"><b>Énergie de liaison</b>Une molécule est plus stable que les atomes séparés : pour <b>casser</b> une liaison, il faut <b>fournir</b> de l’énergie (l’énergie de liaison). Plus elle est grande, plus la liaison est solide.</div>
""",
pieges=[
 r"On remplit $2s$ avant $2p$ et $3s$ avant $3p$, sans dépasser 2 électrons pour une sous-couche s et 6 pour une sous-couche p.",
 r"Les électrons de valence sont ceux de la dernière <b>couche</b> (tout le « 2 » ou tout le « 3 »), pas seulement de la dernière sous-couche : pour O, c’est $2s^2\,2p^4$, soit 6.",
 r"Un cation a <b>perdu</b> des électrons (charge +), un anion en a <b>gagné</b> (charge −). Le noyau, lui, ne change pas.",
 r"Dans un schéma de Lewis, on dessine tous les doublets non liants : les oublier est l’erreur la plus fréquente.",
],
methodes=[
dict(t="Écrire une configuration électronique", html=r"""
<div class="step"><span>1</span><div>Écris la liste des sous-couches : $1s\ 2s\ 2p\ 3s\ 3p$.</div></div>
<div class="step"><span>2</span><div>Distribue les $Z$ électrons dans l’ordre : 2, 2, 6, 2, 6…</div></div>
<div class="step"><span>3</span><div>Vérifie que la somme des exposants vaut $Z$.</div></div>
<div class="box ex"><b>Exemple</b>Soufre, $Z=16$ : $1s^2\,2s^2\,2p^6\,3s^2\,3p^4$ (somme 16). Dernière couche $n=3$ : $2+4=6$ électrons de valence. Période 3, colonne 16.</div>
"""),
dict(t="Prévoir l’ion formé par un atome", html=r"""
<div class="step"><span>1</span><div>Écris la configuration et compte les électrons de valence.</div></div>
<div class="step"><span>2</span><div>1, 2 ou 3 électrons de valence : l’atome les <b>perd</b> (cation). 5, 6 ou 7 : il en <b>gagne</b> pour arriver à 8 (anion).</div></div>
<div class="step"><span>3</span><div>Écris l’ion avec sa charge : $\mathrm{Mg}$ (2 électrons de valence) → $\mathrm{Mg^{2+}}$ ; $\mathrm{F}$ (7) → $\mathrm{F^-}$.</div></div>
"""),
dict(t="Écrire la formule d’un composé ionique", html=r"""
<p>On associe les ions de façon que la somme des charges soit nulle, puis on écrit le cation en premier.</p>
<div class="box ex"><b>Exemples</b>$\mathrm{Na^+}$ et $\mathrm{Cl^-}$ : $\mathrm{NaCl}$. $\mathrm{Mg^{2+}}$ et $\mathrm{F^-}$ : $\mathrm{MgF_2}$. $\mathrm{Na^+}$ et $\mathrm{O^{2-}}$ : $\mathrm{Na_2O}$.</div>
"""),
dict(t="Construire un schéma de Lewis", html=r"""
<div class="step"><span>1</span><div>Pour chaque atome, compte ses électrons de valence et déduis le nombre de liaisons qu’il doit former (H : 1, O : 2, N : 3, C : 4, Cl : 1).</div></div>
<div class="step"><span>2</span><div>Relie les atomes par des traits (liaisons) en respectant ces nombres.</div></div>
<div class="step"><span>3</span><div>Complète avec les doublets non liants pour que chaque atome (sauf H) soit entouré de 4 doublets en tout (octet).</div></div>
<div class="box ex"><b>Exemple : l’eau</b>O a 6 électrons de valence : 2 liaisons + 2 doublets non liants. Chaque H : 1 liaison (duet).</div>
""" + H2O),
],
exos=[
dict(lvl=1,type="qcm",q=r"Configuration électronique de l’oxygène ($Z=8$) :",opts=[r"$1s^2\,2s^2\,2p^4$",r"$1s^2\,2s^2\,2p^6$",r"$1s^2\,2s^6$",r"$1s^2\,2p^6$"],a=0,sol=r"On remplit $1s$ (2), $2s$ (2), puis $2p$ avec les 4 électrons restants."),
dict(lvl=1,type="num",q=r"Combien d’électrons de valence possède le chlore ($Z=17$) ?",a=7,sol=r"$1s^2\,2s^2\,2p^6\,3s^2\,3p^5$ : couche 3 avec $2+5=7$ électrons."),
dict(lvl=1,type="qcm",q=r"Lequel de ces atomes est un gaz noble ?",opts=["Ne","Na","Cl","O"],a=0,sol=r"Le néon (colonne 18) a sa couche externe pleine : $1s^2\,2s^2\,2p^6$."),
dict(lvl=1,type="qcm",q=r"Quel ion forme le sodium ($Z=11$) ?",opts=[r"$\mathrm{Na^+}$",r"$\mathrm{Na^-}$",r"$\mathrm{Na^{2+}}$",r"$\mathrm{Na^{2-}}$"],a=0,sol=r"$\dots3s^1$ : il perd son unique électron de valence pour avoir la configuration du néon."),
dict(lvl=1,type="qcm",q=r"Quel ion forme le chlore ($Z=17$) ?",opts=[r"$\mathrm{Cl^-}$",r"$\mathrm{Cl^+}$",r"$\mathrm{Cl^{7+}}$",r"$\mathrm{Cl^{2-}}$"],a=0,sol=r"7 électrons de valence : il en gagne 1 pour atteindre l’octet (configuration de l’argon)."),
dict(lvl=2,type="qcm",q=r"Le magnésium ($Z=12$) forme l’ion :",opts=[r"$\mathrm{Mg^{2+}}$",r"$\mathrm{Mg^+}$",r"$\mathrm{Mg^{2-}}$",r"$\mathrm{Mg^{6-}}$"],a=0,sol=r"$1s^2\,2s^2\,2p^6\,3s^2$ : il perd ses 2 électrons de valence."),
dict(lvl=2,type="num",q=r"Dans la molécule d’eau, combien y a-t-il de doublets liants et de doublets non liants ?"+H2O,fields=["Liants","Non liants"],a=[2,2],sol=r"Deux liaisons O–H (2 doublets liants) et deux doublets non liants sur l’oxygène."),
dict(lvl=2,type="qcm",q=r"Formule du composé ionique formé d’ions calcium $\mathrm{Ca^{2+}}$ et chlorure $\mathrm{Cl^-}$ :",opts=[r"$\mathrm{CaCl_2}$",r"$\mathrm{CaCl}$",r"$\mathrm{Ca_2Cl}$",r"$\mathrm{CaCl_3}$"],a=0,sol=r"Électroneutralité : deux charges − pour compenser une charge 2+."),
dict(lvl=2,type="num",q=r"Combien de doublets non liants porte l’atome d’azote dans l’ammoniac $\mathrm{NH_3}$ ?",a=1,sol=r"N a 5 électrons de valence : 3 liaisons N–H et 1 doublet non liant (octet : 4 doublets)."+NH3),
dict(lvl=2,type="qcm",q=r"Un atome a pour configuration $1s^2\,2s^2\,2p^6\,3s^2\,3p^5$. Où se trouve-t-il dans le tableau ?",opts=["3e période, colonne 17 (halogènes)","2e période, colonne 7","3e période, colonne 5","3e période, colonne 18"],a=0,sol=r"Dernière couche $n=3$ : période 3. 7 électrons de valence : colonne 17. C’est le chlore."),
dict(lvl=2,type="qcm",q=r"Pourquoi les gaz nobles réagissent-ils très peu ?",opts=["leur couche externe est pleine (duet ou octet)","ils n’ont pas d’électrons","leur noyau est très lourd","ils sont toujours gazeux"],a=0,sol=r"Leur configuration est déjà stable : ils n’ont pas besoin de gagner, perdre ou partager des électrons."),
dict(lvl=3,type="num",q=r"Combien de doublets liants y a-t-il dans la molécule de dioxyde de carbone $\mathrm{CO_2}$ (O=C=O) ?",a=4,sol=r"Deux doubles liaisons : $2\times2=4$ doublets liants (et 4 doublets non liants, 2 sur chaque O)."+CO2),
dict(lvl=3,type="qcm",q=r"Pour séparer une molécule de dihydrogène $\mathrm{H_2}$ en deux atomes H, il faut :",opts=["fournir de l’énergie","que la molécule libère de l’énergie","aucune énergie","ajouter un électron"],a=0,sol=r"Une liaison est stable : la casser nécessite de fournir l’énergie de liaison."),
dict(lvl=3,type="open",q=r"Établis le schéma de Lewis du méthane $\mathrm{CH_4}$ en justifiant.",sol=r"C ($1s^2\,2s^2\,2p^2$) a 4 électrons de valence : il forme 4 liaisons pour avoir l’octet. Chaque H forme 1 liaison (duet). C est au centre, relié à 4 H, sans doublet non liant."+CH4),
],
bilan=dict(titre="Devoir bilan — Électrons, ions et molécules",duree=55,calc=False,exos=[
dict(intro=r"<p>On étudie les atomes F ($Z=9$), Na ($Z=11$), Mg ($Z=12$), Cl ($Z=17$) et Ar ($Z=18$).</p>",qs=[
 dict(q=r"Écris la configuration électronique de chacun de ces atomes.",pts=2.5,sol=r"F : $1s^2\,2s^2\,2p^5$ ; Na : $1s^2\,2s^2\,2p^6\,3s^1$ ; Mg : $1s^2\,2s^2\,2p^6\,3s^2$ ; Cl : $1s^2\,2s^2\,2p^6\,3s^2\,3p^5$ ; Ar : $1s^2\,2s^2\,2p^6\,3s^2\,3p^6$. (0,5 point chacune)"),
 dict(q=r"Lesquels appartiennent à la même famille ? Laquelle ?",pts=1.5,sol=r"F et Cl : 7 électrons de valence, colonne 17, famille des halogènes."),
 dict(q=r"Lequel est un gaz noble ? Pourquoi est-il stable ?",pts=1.5,sol=r"L’argon : sa couche externe contient 8 électrons (octet)."),
 dict(q=r"Donne la période et la colonne du magnésium.",pts=1.5,sol=r"Période 3 (dernière couche $n=3$), colonne 2 (2 électrons de valence)."),
]),
dict(intro=r"<p>Ions et composés ioniques.</p>",qs=[
 dict(q=r"Quel ion forme chacun des atomes Na, Mg, F et Cl ? Justifie avec la règle de l’octet.",pts=3,sol=r"Na perd 1 électron → $\mathrm{Na^+}$ ; Mg perd 2 électrons → $\mathrm{Mg^{2+}}$ (configuration du néon). F gagne 1 électron → $\mathrm{F^-}$ (néon) ; Cl gagne 1 électron → $\mathrm{Cl^-}$ (argon)."),
 dict(q=r"Écris la formule du fluorure de magnésium.",pts=1.5,sol=r"$\mathrm{MgF_2}$ : deux $\mathrm{F^-}$ compensent la charge d’un $\mathrm{Mg^{2+}}$."),
 dict(q=r"Écris la formule du chlorure de sodium et explique pourquoi le solide est neutre.",pts=1.5,sol=r"$\mathrm{NaCl}$ : autant d’ions $\mathrm{Na^+}$ que d’ions $\mathrm{Cl^-}$, les charges se compensent."),
]),
dict(intro=r"<p>Molécules.</p>",qs=[
 dict(q=r"Établis le schéma de Lewis de l’eau $\mathrm{H_2O}$ et donne le nombre de doublets liants et non liants.",pts=2,sol=H2O+r"2 doublets liants, 2 doublets non liants (sur O)."),
 dict(q=r"Établis le schéma de Lewis du chlorure d’hydrogène $\mathrm{HCl}$.",pts=2,sol=HCL+r"Une liaison H–Cl et 3 doublets non liants sur Cl."),
 dict(q=r"Vérifie que les règles du duet et de l’octet sont respectées dans $\mathrm{H_2O}$.",pts=1.5,sol=r"Chaque H a 1 doublet (2 électrons) : duet. O est entouré de 2 doublets liants + 2 non liants = 4 doublets (8 électrons) : octet."),
 dict(q=r"Faut-il fournir ou récupérer de l’énergie pour séparer une molécule d’eau en atomes ? Pourquoi ?",pts=1.5,sol=r"Il faut en fournir : les atomes liés sont plus stables que les atomes isolés ; casser les liaisons demande de l’énergie."),
]),
]),
)
