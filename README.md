🧽 SpongeBob and Mr. Salta3 !
Un jeu 2D développé en Python avec Pygame où tu contrôles SpongeBob et dois éviter Mr. Salta3 tout en collectant des billets !

🎮 Aperçu du jeu

SpongeBob se déplace dans toute la fenêtre
Mr. Salta3 te suit avec un délai (il mémorise tes mouvements !)
Collecte un maximum de 💰 billets pour augmenter ton score
Évite les ⚠️ obstacles qui te font perdre une vie
Tu as 3 vies — si Mr. Salta3 te touche, c'est Game Over !


📋 Prérequis

Python 3.x
Pygame


⚙️ Installation
bashpip install pygame

▶️ Lancer le jeu
bashpython main.py

🕹️ Contrôles
ToucheAction← Flèche gaucheSe déplacer à gauche→ Flèche droiteSe déplacer à droite↑ Flèche hautSe déplacer en haut↓ Flèche basSe déplacer en basÉchapQuitter le jeu

📁 Structure du projet
jeu_pygame/
│
├── main.py              # Fichier principal du jeu
├── Objet.py             # Classe Objet (sprites)
├── best_score.txt       # Sauvegarde du meilleur score
├── README.md
│
└── assets/
    ├── back.jpg         # Fond du jeu
    ├── intro.jpg        # Fond de l'écran d'accueil
    ├── end_back.jpg     # Fond de l'écran Game Over
    ├── sponge.png       # Sprite SpongeBob
    ├── mr.png           # Sprite Mr. Salta3
    ├── money.png        # Sprite billet
    ├── obs.png          # Sprite obstacle
    ├── vie.png          # Icône vie
    ├── son_back.mp3     # Musique de fond
    ├── game_over.mp3    # Son Game Over
    ├── bonus.mp3        # Son collecte billet
    └── mistake.mp3      # Son collision obstacle

🧠 Mécaniques principales

IA de poursuite : Mr. Salta3 suit les positions passées de SpongeBob grâce à un historique (deque de 360 positions) avec un délai de 90 frames
Spawn dynamique : Les billets et obstacles apparaissent aléatoirement pendant la partie
Sauvegarde : Le meilleur score est sauvegardé dans best_score.txt
3 états de jeu : intro → jeu → gameover


🛠️ Technologies

Python 3
Pygame (affichage, son, événements)
collections.deque (historique de positions)
random (spawn aléatoire)


👤 Auteur
Arij Fekih

