# Bot Tic-Tac-Toe Imbattable (MiniMax & Alpha-Beta)

Ce projet est un algorithme complet en Python conçu pour jouer au Tic-Tac-Toe de manière tactique et imbattable, pensé pour dominer des tournois algorithmiques. Il se base sur la théorie des jeux à l'aide de l'algorithme **MiniMax** couplé à la technique d'**élagage Alpha-Beta**.

## 🚀 Caractéristiques du Bot

- **Imbattable** : S'il peut gagner il gagne, si vous pouvez gagner il vous bloque, et sinon il met en place des pièges.
- **Micro-Optimisé pour les Tournois** : Conçu pour s'exécuter en quelques millisecondes grâce à l'Alpha-Beta et une profondeur paramétrée (`limit depth=4`), évitant que votre exécution ne ralentisse un serveur.
- **Fonction d'Heuristique Stratégique** :
  - Calcule automatiquement les chances de réaliser un "Fork" (technique des fourchettes = 2 menaces simultanées).
  - Priorise le contrôle du centre, puis des coins, avec des mathématiques claires.
- **Agnostique Dynamique** : Le code n'a pas besoin qu'on lui précise quel est le symbole qui caractérise une "case vide". Il le devine automatiquement grâce à sa fonction d'inférence. L'intégration est 100% "Plug & Play".

## 🛠️ Utilisation et Fichiers

1. `tictactoe_bot.py` : C'est le cœur de l'algorithme. Son point d'entrée principal est la fonction `get_move(board, player)`. Il est la seule chose dont vous avez besoin pour un tournoi de programmation.
   
2. `test_bot.py` : Entrez dans l'arène. Un script pour jouer vous-même dans la console contre la machine pour la tester en conditions réelles.

## 🎮 Jouer contre le Bot (Local)

Il vous suffit d'avoir Python d'installé. Dans votre terminal, lancez :

```bash
python test_bot.py
```

Vous jouez par défaut les `X` et le bot réagira avec les `O`. Tapez la ligne suivie de la colonne pour placer votre pion (exemple : `1 1` pour le centre). Bonne chance !
