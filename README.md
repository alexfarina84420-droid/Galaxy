# Galaxy

Jeu en 3D simulée réalisé en Python avec Kivy : un vaisseau file sur un
terrain généré aléatoirement, de plus en plus vite. Il faut rester sur
les tuiles le plus longtemps possible.

Projet de formation Python, enrichi : système de 15 niveaux, voix
générées, boutons tactiles pour téléphone. Une version JavaScript
jouable dans le navigateur, avec classement public, est sur le
portfolio (dépôt `vitrine`, dossier `galaxy/`).

## Installation (PC)

Il faut Python 3.11 (ou plus récent).

```bash
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
```

## Lancement

```bash
python main.py
```

Commandes au clavier : flèches gauche / droite pour tourner, flèche
haut pour mettre en pause. Le meilleur score est enregistré dans
`game_data.json` (fichier créé au premier lancement, non versionné).

### Problème de son sous Linux (écran noir ou sons muets)

- N'installe pas `ffpyplayer` dans le venv : les versions récentes
  (4.5.x) ne lisent pas les WAV du jeu (« Channel layout change is not
  supported »). Sans lui, Kivy utilise son lecteur SDL2 intégré.
- Avec SDL2, le pilote audio par défaut bloque le jeu sur un écran noir.
  `main.py` force donc `SDL_AUDIODRIVER=alsa` avant d'importer Kivy : ne
  pas retirer cette ligne. (Ne pas ajouter `PULSE_LATENCY_MSEC` : ça
  coupe le son.)

## Compilation Android (APK)

La compilation se fait sous Linux avec Buildozer :

```bash
pip install buildozer
buildozer init                  # crée buildozer.spec (à faire une fois)
```

Dans `buildozer.spec`, renseigner au minimum :

- `title = Galaxy` et `package.name = galaxy` ;
- `source.include_exts = py,png,jpg,kv,ttf,wav` (pour embarquer les sons et les polices) ;
- `requirements = python3,kivy==2.3.1` ;
- `icon.filename = images/galaxy_icon.png` et `presplash.filename = images/galaxy_splash.png` ;
- `orientation = landscape`.

Puis :

```bash
buildozer -v android debug      # l'APK est créé dans le dossier bin/
```

## Organisation

| Fichier | Rôle |
|---|---|
| `main.py` | boucle du jeu, terrain, vaisseau, score |
| `levels.py` | les 15 niveaux (scores et vitesses) |
| `user_actions.py` | clavier, boutons tactiles, bouton pause |
| `menu.py`, `menu.kv` | menu START / PAUSE / GAME OVER |
| `galaxy.kv` | affichage (score, niveau, barre de progression) |
| `theme.py` | sons, image de fond, polices |
| `transforms.py` | effet de perspective |
