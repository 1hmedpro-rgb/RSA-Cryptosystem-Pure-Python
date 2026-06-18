# RSA-Cryptosystem-Pure-Python

## Contexte & Objectif
Ce projet a été développé initialement en local dans un but purement pédagogique (pour approfondir mes compétences en Python et comprendre les maths derrière les algorithmes). Après avoir validé le code et les tests sur ma machine, j'ai décidé de le publier sur GitHub pour structurer mon portfolio et partager mon implémentation from scratch.

## Objectifs pédagogiques

En TD on avait fait l'algorithme d'Euclide étendu sur papier pour calculer des coefficients de Bézout, et je trouvais ça intéressant que ça serve concrètement à trouver une clé privée. J'avais du mal à voir le lien entre les maths "théoriques" du cours et une vraie application, donc j'ai décidé de tout implanter de zéro pour le visualiser.

L'autre objectif c'était de comprendre pourquoi RSA est considéré comme sûr : pas juste écrire "c'est difficile de factoriser de grands nombres" dans un examen, mais vraiment toucher du doigt pourquoi le déchiffrement est impossible sans la clé privée.

## Pourquoi RSA est difficile à casser ?

La clé publique contient $n = p \times q$ (produit de deux grands premiers). Pour retrouver la clé privée, il faudrait factoriser $n$, ce qui est **computationnellement infaisable** pour des nombres suffisamment grands. C'est le problème de la factorisation, et c'est là-dessus que repose toute la sécurité de RSA.

## Comment ça marche

```mermaid
graph LR
    A[Texte clair] -->|chiffrement avec clé publique| B[Texte chiffré]
    B -->|déchiffrement avec clé privée| C[Texte clair]
```

La formule de chiffrement : $c = m^e \mod n$

La formule de déchiffrement : $m = c^d \mod n$

Les clés $(e, d, n)$ sont générées à partir de deux nombres premiers $p$ et $q$.

## Défis rencontrés & Solutions

**Python explose sur les grands exposants**

Le chiffrement RSA repose sur $c = m^e \mod n$. Le problème : si $e = 65537$ et $m$ est un entier quelconque, Python essaie d'abord de calculer $m^{65537}$ en entier avant d'appliquer le modulo. Pour des messages un peu longs, c'est un nombre avec des dizaines de milliers de chiffres. Le programme devenait inutilisable.

J'ai résolu ça avec l'**exponentiation rapide** (square-and-multiply) : au lieu de faire $e$ multiplications, on décompose $e$ en binaire et on fait au maximum $\log_2(e)$ étapes, en appliquant le modulo à chaque étape pour garder les nombres petits. Le résultat est identique mais le calcul est expéditif.

**L'inverse modulaire peut être négatif**

L'algorithme d'Euclide étendu retourne les coefficients de Bézout, mais selon les valeurs de $e$ et $\phi(n)$, le coefficient $u$ peut être négatif. Au début je ne vérifiais pas ça et j'obtenais un $d$ négatif, ce qui rendait le déchiffrement incorrect (on obtenait n'importe quoi à la place du message original). La correction est simple : `d = u % phi` force toujours un résultat dans $[0, \phi - 1]$.

## Lancer la démo

```bash
python main.py
```

Résultat attendu dans le terminal :
```
=== RSA en Python pur ===

Cle publique  (e, n) : (65537, 3233)
Cle privee    (d, n) : (2753, 3233)

Message original : 'Bonjour !'
Message chiffre  : [2191, 1840, 2191, 2419, 2191, 2191, 2031, ...]
Message déchiffré : 'Bonjour !'

OK - déchiffrement réussi.
```

## Structure

```
├── src/
│   └── core.py       # Euclide étendu, exp. rapide, génération de clés, chiffrement
├── tests/
│   └── test_core.py  # tests unitaires
├── main.py           # script de démo
└── requirements.txt
```

## Tests

```bash
pip install -r requirements.txt
pytest
```
