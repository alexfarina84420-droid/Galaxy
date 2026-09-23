
from kivy.core.audio import SoundLoader

stage = 2 #0 / 1 / 2 (voir les different "background" dans les images)

THEME = [
    {
        "background": "images/stage_1/background.jpg",

        "background_music": "audio/stage_1/music.wav",
        "introduction": "audio/stage_1/galaxy.wav",
        "increase_speed": "audio/stage_1/increase_speed.wav",
        "level_up": "audio/stage_1/level_up.wav",
        "begin": "audio/stage_1/begin.wav",
        "gameover_impact": "audio/stage_1/gameover_impact.wav",
        "gameover_voice": "audio/stage_1/gameover_voice.wav",
        "restart": "audio/stage_1/restart.wav",

        "font_1": "fonts/stage_1/font_1.ttf",
        "font_2": "fonts/stage_1/font_2.ttf",

        "menu_title": "G   A   L   A   X   Y"
    },
    {
        "background": "images/stage_2/background.png",

        "background_music": "audio/stage_2/music.wav",
        "introduction": "audio/stage_2/blackhole.wav",
        "increase_speed": "audio/stage_2/increase_speed.wav",
        "level_up": "audio/stage_2/level_up.wav",
        "begin": "audio/stage_2/begin.wav",
        "gameover_impact": "audio/stage_2/gameover_impact.wav",
        "gameover_voice": "audio/stage_2/gameover_voice.wav",
        "restart": "audio/stage_2/restart.wav",

        "font_1": "fonts/stage_2/font_1.ttf",
        "font_2": "fonts/stage_2/font_2.ttf",

        "menu_title": "B  L  A  C  K    H  O  L  E"
    },
    {
        "background": "images/stage_3/background.png",

        "background_music": "audio/stage_3/music.wav",
        "introduction": "audio/stage_2/blackhole.wav",
        "increase_speed": "audio/stage_2/increase_speed.wav",
        "level_up": "audio/stage_2/level_up.wav",
        "begin": "audio/stage_2/begin.wav",
        "gameover_impact": "audio/stage_2/gameover_impact.wav",
        "gameover_voice": "audio/stage_2/gameover_voice.wav",
        "restart": "audio/stage_2/restart.wav",

        "font_1": "fonts/stage_2/font_1.ttf",
        "font_2": "fonts/stage_2/font_2.ttf",

        "menu_title": "B  L  A  C  K    H  O  L  E"
    }
]

def init_theme(self):

    self.sound_begin = SoundLoader.load(THEME[stage]["begin"])
    self.sound_introduction = SoundLoader.load(THEME[stage]["introduction"])
    self.sound_gameover_impact = SoundLoader.load(THEME[stage]["gameover_impact"])
    self.sound_gameover_voice = SoundLoader.load(THEME[stage]["gameover_voice"])
    self.sound_restart = SoundLoader.load(THEME[stage]["restart"])
    self.sound_level_up = SoundLoader.load(THEME[stage]["level_up"])
    self.sound_increase_speed = SoundLoader.load(THEME[stage]["increase_speed"])
    self.sound_background_music = SoundLoader.load(THEME[stage]["background_music"])

    self.sound_background_music.volume = 1
    self.sound_begin.volume = 0.5
    self.sound_introduction.volume = 0.5
    self.sound_gameover_impact.volume = 0.3
    self.sound_gameover_voice.volume = 0.5
    self.sound_restart.volume = 0.5
    self.sound_level_up.volume = 0.25
    self.sound_increase_speed.volume = 0.25

    self.image_source = f"{THEME[stage]['background']}"

    self.font_1 = f"{THEME[stage]['font_1']}"
    self.font_2 = f"{THEME[stage]['font_2']}"

    self.menu_title = f"{THEME[stage]['menu_title']}"


def level_up_music(self):
    self.sound_increase_speed.play()
    self.sound_level_up.play()


def play_voice_game_over(self, dt):
    if self.state_game_over:
        self.sound_gameover_voice.play()
