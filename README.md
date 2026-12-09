# P3 - be:bi baby-monitor avec deux micro:bit
Moniteur de bébé à deux cartes micro:bit V2 communicant par radio:
- La carte bébé mesure son agitation, detecte les chutes,joue une berceuse pour calmer bébé, mesure la température et reçois ma quantité de lait.
- La carte parent affiche les états du bébé, déclenche les alarmes et permet de saisir les doses de lait.


## Équipe

matteo-unif: Matteo Franzoni

Jeremie3112: Jérémie Steelandt

Quiko: Hasnaa Oulad Chouiayakh

## Fonctionalités

 Fonctionnalité | Carte bébé | Carte parent |
|---|---|---|
| **Agitation** | Mesure et envoie l'état : calme, agité, très agité (avec musique) | Affiche l'état du bébé |
| **Chute** | Détecte la chute libre et envoie une alerte | Crâne + son, jusqu'à acquittement |
| **Lien radio** | Renvoie son état toutes les 5 s | Visage confus si rien reçu depuis 15 s |
| **Doses de lait** | Reçoit et affiche le total | Saisit, supprime, remet à zéro, affiche le total |
| **Température** | Mesure toutes les 4 s et envoie | Icône + son selon le niveau de danger |


## Installation
Une carte à la fois ( branchez en une seule), puis ufs ls pour vérifier.

carte bébé:
```
ufs put g18_radio_module.py
ufs put gestion_eveil_baby.py
ufs put gestion_biberon_baby.py
ufs put gestion_temp_bebe.py
ufs put gestion_main_baby.py main.py
```
carte parent:
```
ufs put g18_radio_module.py
ufs put gestion_eveil_parent.py
ufs put gestion_biberon_parent.py
ufs put gestion_temp_parent.py
ufs put gestion_main_parent.py main.py
```

Appuyez ensuite surle bouton reset au dos de la carte.
Ne flashez pas le fichier hex après la copie, cela efface les fichiers.
Pour supprimer un fichier: ufs rm <nom>

## Utilisation
** carte parent**
| Action | Effet |
|---|---|
| Bouton **A** | Ajoute 10 ml à la dose |
| Bouton **B** | Retire 10 ml (jamais en dessous de 0) |
| **Secouer**, puis **A** dans les 3 s | Remet la dose à zéro (A confirme) |
| **Toucher le logo** | Fait défiler la dose totale |
| Bouton **A** pendant l'alarme de chute | Acquitte l'alarme (n'ajoute pas de dose) |

** carte bébé **
| Action | Effet |
|---|---|
| **Toucher le logo** | Fait défiler la dose reçue du parent (`NO` si aucune reçue) |
| Bouton **A** | Fait défiler la température |

## Visages ##
| Visage | Signification |
|---|---|
| Content | Bébé calme |
| Triste (+ musique) | Bébé agité |
| En colère (+ musique) | Bébé très agité |
| Crâne (+ son) | Chute détectée |
| Endormi | En attente du premier message (parent) |
| Confus | Plus de nouvelles du bébé depuis 15 s (parent) |
| Petit carré / carré / triangle (+ son) / visage meh (:/) | Température : danger 1 / 2 / 3 / 4 (parent) |

Et la première icône sur les deux Micro:bit est un petit cœur pour le bébé et un grand pour le parent durant l'handshake initial

## Fonctionnement ##

### Detection de l'agitation ###
À chaque mesure , on calcule la variation de l'accélération :
```
variation = |x - x_précédent| + |y - y_précédent| + |z - z_précédent|
```
On fais la moyenne des 10 dernières variation (1 seconde), les seuils sont venus initiallement de nos enregistrements (fichiers), puis ont été adapté lors des testes. Le lissage évite qu'un seul geste brusque déclenche l'alarme.

### Chute ###
La carte bébé utilise le geste 'freefall' de l'accélérometre et envoie le message 'chute' deux fois.

### Lait ###
Les données du lait sont sauvegardé dans un fichier interne `dose.txt`. Ce qui permet de recommencer une session sans perdre la valeur.

### Protocoles radio ###
Canal 18, groupe 18, clé partagée. Chaque message a un **type** (entier) et un contenu texte :

| Type | Sens | Contenu | Quand |
|---|---|---|---|
| 1 | — | réservé (handshake du module radio) | — |
| 2 | bébé → parent | `calme`, `agite`, `tres agite` ou `chute` | au changement, puis toutes les 5 s |
| 3 | parent → bébé | dose totale en ml (ex. `30`) | à chaque changement, puis toutes les 5 s |
| 5 | bébé → parent | `température,danger` (ex. `25,1`) | toutes les 4 s |

Le type 4 n'est pas utilisé

## Limites connus ##
- temperature() mesure la temperature de puce , souvent quelques degrés en dessus de la température de la pièce.
- La radio n'as pas d'accusé de reception , le chiffrement vigenere est faible (suffisant pour le scope de ce projet).
- La detection de chute depend du geste 'free fall' : une chute courte ou retenue peux passer inaperçue.



