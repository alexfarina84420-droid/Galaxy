from kivy.core.audio import SoundLoader

# ---------------------------------------------------------------------------
# THÈME DU JEU
# ---------------------------------------------------------------------------
# Le jeu n'a plus qu'un seul thème : "Galaxy" (l'ancien thème 1).
# Ce dictionnaire regroupe tous les chemins vers les fichiers du thème
# (image de fond, sons, polices) et le titre affiché dans le menu.
# Pour changer un son ou une image, il suffit de modifier le chemin ici.
THEME = {
    "background": "images/background.jpg",

    "background_music": "audio/music.wav",
    "introduction": "audio/galaxy.wav",
    "increase_speed": "audio/increase_speed.wav",
    "level_up": "audio/level_up.wav",
    "begin": "audio/begin.wav",
    "gameover_impact": "audio/gameover_impact.wav",
    "gameover_voice": "audio/gameover_voice.wav",
    "restart": "audio/restart.wav",

    "font_1": "fonts/font_1.ttf",
    "font_2": "fonts/font_2.ttf",

    "menu_title": "G   A   L   A   X   Y"
}


def init_theme(self):
    """
    Charge le thème dans le jeu : sons, image de fond, polices et titre.

    Cette fonction est "importée" dans MainWidget (voir main.py), donc
    `self` est l'objet MainWidget : on lui ajoute directement les sons
    et les chemins dont il a besoin.

    Args:
        self: l'instance de MainWidget.
    """
    # SoundLoader.load() lit un fichier audio et renvoie un objet "son"
    # qu'on pourra ensuite lancer avec .play() et arrêter avec .stop()
    self.sound_begin = SoundLoader.load(THEME["begin"])
    self.sound_introduction = SoundLoader.load(THEME["introduction"])
    self.sound_gameover_impact = SoundLoader.load(THEME["gameover_impact"])
    self.sound_gameover_voice = SoundLoader.load(THEME["gameover_voice"])
    self.sound_restart = SoundLoader.load(THEME["restart"])
    self.sound_level_up = SoundLoader.load(THEME["level_up"])
    self.sound_increase_speed = SoundLoader.load(THEME["increase_speed"])
    self.sound_background_music = SoundLoader.load(THEME["background_music"])

    # Volume de chaque son, entre 0 (muet) et 1 (volume maximum)
    self.sound_background_music.volume = 1
    self.sound_begin.volume = 0.5
    self.sound_introduction.volume = 0.5
    self.sound_gameover_impact.volume = 0.3
    self.sound_gameover_voice.volume = 0.5
    self.sound_restart.volume = 0.5
    self.sound_level_up.volume = 0.25
    self.sound_increase_speed.volume = 0.25

    # Chemins utilisés par les fichiers .kv (fond d'écran et polices)
    self.image_source = THEME["background"]
    self.font_1 = THEME["font_1"]
    self.font_2 = THEME["font_2"]

    self.menu_title = THEME["menu_title"]


def level_up_music(self):
    """Joue les deux sons de passage au niveau supérieur."""
    self.sound_increase_speed.play()
    self.sound_level_up.play()


def play_voice_game_over(self, dt):
    """
    Joue la voix "game over", appelée 1 seconde après la collision
    (via Clock.schedule_once dans main.py).

    Args:
        dt: temps écoulé, fourni automatiquement par Kivy (non utilisé).
    """
    # On vérifie qu'on est toujours en game over : si le joueur a déjà
    # relancé une partie entre-temps, on ne joue pas la voix.
    if self.state_game_over:
        self.sound_gameover_voice.play()
