import os
# Sous Linux, le son de Kivy (SDL2) bloque le jeu (écran noir) avec le
# pilote audio par défaut : on force ALSA, qui passe par PulseAudio/PipeWire.
# À placer AVANT tout import de Kivy.
os.environ.setdefault("SDL_AUDIODRIVER", "alsa")


from kivy.config import Config
screen_height = 440
screen_width = 956
Config.set('graphics', 'height', screen_height)
Config.set('graphics', 'width', screen_width)

import random
from kivy.storage.jsonstore import JsonStore
from kivy.app import App
from kivy.clock import Clock
from kivy.utils import platform
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.relativelayout import RelativeLayout
from kivy.properties import NumericProperty, StringProperty, ObjectProperty
from kivy.graphics.context_instructions import Color
from kivy.graphics.vertex_instructions import Line, Triangle, Quad

from levels import get_config_level, LEVELS_DATA
from theme import init_theme

Builder.load_file("menu.kv")

class MainWidget(RelativeLayout):
    from theme import level_up_music, play_voice_game_over
    from transforms import transform, transform_perspective, transform_2d
    from user_actions import keyboard_closed, on_keyboard_down, on_keyboard_up, create_control_buttons, create_pause_button

    menu_widget = ObjectProperty()
    left_button = ObjectProperty()
    right_button = ObjectProperty()
    pause_button = ObjectProperty()

    perspective_point_x = NumericProperty(0)
    perspective_point_y = NumericProperty(0)

    current_level = NumericProperty(1)
    highest_score = NumericProperty(0)
    score = NumericProperty(0)
    level_max_score = NumericProperty(0)
    level_min_score = NumericProperty(0)

    
    V_NB_LINES = 12
    V_LINES_SPACING = .35 # percentage in screen width
    vertical_lines = []

    H_NB_LINES = 8
    H_LINES_SPACING = .25 # percentage in screen width
    horizontal_lines = []

    SPEED_Y = 1
    current_offset_y = 0
    current_y_loop = 0

    SPEED_X = 3
    current_speed_x = 0
    current_offset_x = 0

    NB_TILES = 8
    tiles_color = Color(0.78, 0.49, 1.00)
    tiles = []
    tiles_coordinates = []

    NB_PRE_FILL_TILES = 10

    SHIP_WIDTH = 0.1
    SHIP_HEIGHT = 0.035
    SHIP_BASE_Y = 0.04
    ship_coordinates = [(0, 0), (0, 0), (0, 0)]
    ship_color = Color(0, 0, 0)
    ship = None

    state_game_over = False
    state_game_has_started = False

    state_game_pause = False
    state_speed_y_pause = 0

    #-----THEME-----

    menu_title = StringProperty()
    menu_button_title = StringProperty("START")

    sound_begin = None
    sound_introduction = None
    sound_gameover_impact = None
    sound_gameover_voice = None
    sound_restart = None
    sound_level_up = None
    sound_increase_speed = None
    sound_highest_score = None

    image_source = None

    font_1 = None
    font_2 = None

    def __init__(self, **kwargs):
        super(MainWidget, self).__init__(**kwargs)
        init_theme(self)
        self.init_vertical_lines()
        self.init_horizontal_lines()
        self.init_tiles()
        self.init_ship()
        self.reset_game()
        self.store = JsonStore("game_data.json")
        self.load_highest_score()
        if self.is_desktop():
            self._keyboard = Window.request_keyboard(self.keyboard_closed, self)
            self._keyboard.bind(on_key_down=self.on_keyboard_down)
            self._keyboard.bind(on_key_up=self.on_keyboard_up)
        else:
            self.create_control_buttons()

        Clock.schedule_interval(self.update, 1/60)
        self.sound_introduction.play()


    def reset_game(self):
        self.current_offset_y = 0
        self.current_y_loop = 0
        self.current_speed_x = 0
        self.current_offset_x = 0
        self.tiles_coordinates = []
        self.pre_fill_tiles_coordinates()
        self.generate_tiles_coordinates()
        self.score = self.current_y_loop*10
        self.player_level = 1
        self.state_game_over = False


    def load_highest_score(self):
        if self.store.exists('scores'):
            self.highest_score = self.store.get('scores')['best']
        else:
            self.highest_score = 0


    def save_highest_score(self):
        self.store.put('scores', best=self.highest_score)


    @staticmethod
    def is_desktop():
        """
        Vérifie si le jeu est lancé sur une plateforme bureau (PC/MAC/LINUX)
        Utilise 'kivy.utils.platform' pour dinstinguer les plateformes

        :returns:
            bool: True si desktop, False si mobile (Android/iOS)
        """
        if platform in ('linux', 'win', "macosx"):
            return True
        return False


    def on_parent(self, widget, parent):
        print("ON PARENT W:" + str(self.width) + " H:" + str(self.height))


    def on_pause(self, widget):
        # CORRECTION : avant le premier START, le bouton pause n'existe
        # pas encore (self.pause_button vaut None). Appuyer sur la flèche
        # haut faisait planter le jeu (AttributeError). On ignore donc la
        # pause tant que la partie n'a pas commencé.
        if not self.state_game_has_started:
            print("NO PAUSE BEFORE START")
            return

        if self.state_game_over:
            print("NO PAUSE DURING GAME OVER")

        else:
            if not self.state_game_pause:
                self.state_game_pause = True
                self.pause_button.disabled = True
                self.pause_button.opacity = 0
                self.sound_background_music.stop()
                self.state_speed_y_pause = self.SPEED_Y
                self.SPEED_Y = 0
                self.SPEED_X = 0
                self.menu_title = ""
                self.menu_button_title = "PAUSE"
                self.menu_widget.opacity = 1
                print("PAUSE")
            else:
                print("ALREADY IN PAUSE")

    def on_resume(self):
        self.pause_button.disabled = False
        self.pause_button.opacity = 1


    def on_size(self, *args):
        pass


    def on_perspective_point_x(self, widget, value):
        pass


    def on_perspective_point_y(self, widget, value):
        pass


    def apply_config_level(self):
        config = get_config_level(self.current_level)

        self.level_min_score = config["min_score"]
        # CORRECTION : le dernier niveau n'a pas de score maximum (None).
        # Une NumericProperty refuse None, et la barre de progression
        # (galaxy.kv) fait un calcul avec cette valeur. On met donc
        # "min + 1" : la barre s'affiche pleine, et on_score ne cherche
        # plus à monter de niveau (voir le test du dernier niveau).
        if config["max_score"] is None:
            self.level_max_score = config["min_score"] + 1
        else:
            self.level_max_score = config["max_score"]
        self.SPEED_Y = config["speed_y"]
        if self.current_level != 1:
            self.level_up_music()
            self.ship_color.rgb = (0.37, 0.80, 1)
            Clock.schedule_once(self.reset_ship_color, 2)


    def on_score(self, widget, value):
        if self.score < 20:
            self.current_level = 1
            self.apply_config_level()
        else:
            # CORRECTION : on ne monte plus au-delà du dernier niveau
            dernier_niveau = self.current_level >= len(LEVELS_DATA)
            if not dernier_niveau and self.score >= self.level_max_score:
                self.current_level += 1
                self.apply_config_level()


    def init_ship(self):
        with self.canvas:
            self.ship_color = Color(0, 0, 0)
            self.ship = Triangle()


    def reset_ship_color(self, dt):
        self.ship_color.rgb = (0, 0, 0)


    def update_ship(self):
        center_x = self.width/2
        base_y = self.SHIP_BASE_Y * self.height
        half_width = self.SHIP_WIDTH * self.width / 2
        ship_height = self.SHIP_HEIGHT * self.height

        self.ship_coordinates[0] = (center_x-half_width, base_y)
        self.ship_coordinates[1] = (center_x, base_y+ship_height)
        self.ship_coordinates[2] = (center_x+half_width, base_y)

        x1, y1 = self.transform(*self.ship_coordinates[0])
        x2, y2 = self.transform(*self.ship_coordinates[1])
        x3, y3 = self.transform(*self.ship_coordinates[2])

        self.ship.points = [x1, y1, x2, y2, x3, y3]


    def check_ship_collisions(self):
        for i in range(0, len(self.tiles_coordinates)):
            ti_x, ti_y = self.tiles_coordinates[i]
            if ti_y > self.current_y_loop + 1:
                return False
            if self.check_ship_collision_with_tile(ti_x, ti_y):
                return True
        return False


    def check_ship_collision_with_tile(self, ti_x, ti_y):
        xmin, ymin = self.get_tile_coordinates(ti_x, ti_y)
        xmax, ymax = self.get_tile_coordinates(ti_x+1, ti_y+1)
        for i in range(0, 3):
            px, py = self.ship_coordinates[i]
            if xmin <= px <= xmax and ymin <= py <= ymax:
                return True
        return False


    def init_tiles(self):
        with self.canvas:
            Color(1, 1, 1)
            for i in range(0, self.NB_TILES):
                self.tiles.append(Quad())


    def pre_fill_tiles_coordinates(self):
        for i in range(0, self.NB_PRE_FILL_TILES):
            self.tiles_coordinates.append((0, i))


    def generate_tiles_coordinates(self):
        last_x = 0
        last_y = 0

        for i in range(len(self.tiles_coordinates)-1, -1, -1):
            if self.tiles_coordinates[i][1] < self.current_y_loop:
                del self.tiles_coordinates[i]

        if len(self.tiles_coordinates) > 0:
            last_coordinate = self.tiles_coordinates[-1]
            last_x = last_coordinate[0]
            last_y = last_coordinate[1]+1
        
        for i in range(len(self.tiles_coordinates), self.NB_TILES):
            start_index = -int(self.V_NB_LINES/2)+1
            end_index = start_index + self.V_NB_LINES-1

            # 0 -> avant
            # 1 -> droite
            # 2 -> gauche

            self.tiles_coordinates.append((last_x, last_y))

            r = random.randint(0, 2)

            if last_x <= start_index:
                r = 1

            if last_x +1 >= end_index:
                r = 2

            if r == 1:
                last_x += 1
                self.tiles_coordinates.append((last_x, last_y))
                last_y += 1
                self.tiles_coordinates.append((last_x, last_y))

            if r == 2:
                last_x -= 1
                self.tiles_coordinates.append((last_x, last_y))
                last_y += 1
                self.tiles_coordinates.append((last_x, last_y))

            last_y += 1
        

    def init_vertical_lines(self):
        with self.canvas:
            Color(1, 1, 1)
            for i in range(0, self.V_NB_LINES):
                self.vertical_lines.append(Line())


    def init_horizontal_lines(self):
        with self.canvas:
            Color(1, 1, 1)
            for i in range(0, self.H_NB_LINES):
                self.horizontal_lines.append(Line())


    def get_line_x_from_index(self, index):
        central_line_x = self.perspective_point_x
        spacing = self.V_LINES_SPACING * self.width
        offset = index-0.5
        line_x = central_line_x + offset*spacing + self.current_offset_x
        return line_x


    def get_line_y_from_index(self, index):
        spacing_y = self.H_LINES_SPACING * self.height
        line_y = index * spacing_y - self.current_offset_y
        return line_y


    def get_tile_coordinates(self, ti_x, ti_y):
        ti_y = ti_y - self.current_y_loop
        x = self.get_line_x_from_index(ti_x)
        y = self.get_line_y_from_index(ti_y)
        return x, y


    def update_tiles(self):    
        for i in range(0, self.NB_TILES):
            tile = self.tiles[i]
            tiles_coordinates = self.tiles_coordinates[i]

            xmin, ymin = self.get_tile_coordinates(tiles_coordinates[0], tiles_coordinates[1])
            xmax, ymax = self.get_tile_coordinates(tiles_coordinates[0]+1, tiles_coordinates[1]+1)

            x1, y1 = self.transform(xmin, ymin)
            x2, y2 = self.transform(xmin, ymax)
            x3, y3 = self.transform(xmax, ymax)
            x4, y4 = self.transform(xmax, ymin)

            tile.points = [x1, y1, x2, y2, x3, y3, x4, y4]


    def update_vertical_lines(self):
        start_index = -int(self.V_NB_LINES/2)+1
        for i in range(start_index, start_index+self.V_NB_LINES):
            line_x = self.get_line_x_from_index(i)
            x1, y1 = self.transform(line_x, 0)
            x2, y2 = self.transform(line_x, self.height)
            self.vertical_lines[i].points = [x1, y1, x2, y2]


    def update_horizontal_lines(self):
        start_index = -int(self.V_NB_LINES/2)+1
        end_index = start_index + self.V_NB_LINES-1

        xmin = self.get_line_x_from_index(start_index)
        xmax = self.get_line_x_from_index(end_index)

        for i in range(0, self.H_NB_LINES):
            line_y = self.get_line_y_from_index(i)
            x1, y1 = self.transform(xmin, line_y)
            x2, y2 = self.transform(xmax, line_y)
            self.horizontal_lines[i].points = [x1, y1, x2, y2]
    

    def update(self, dt):
        print(dt)
        time_factor = dt*60
        self.update_vertical_lines()
        self.update_horizontal_lines()
        self.update_tiles()
        self.update_ship()

        if not self.state_game_over and self.state_game_has_started:
            speed_y = self.SPEED_Y * self.height / 100
            self.current_offset_y += speed_y * time_factor

            spacing_y = self.H_LINES_SPACING * self.height
            while self.current_offset_y >= spacing_y:
                self.current_offset_y -= spacing_y
                self.current_y_loop += 1
                self.score = self.current_y_loop*10
                self.generate_tiles_coordinates()

            speed_x = self.current_speed_x * self.width / 100
            self.current_offset_x += speed_x * time_factor

        if not self.check_ship_collisions() and not self.state_game_over:
           self.state_game_over = True
           self.sound_background_music.stop()
           self.sound_gameover_impact.play()


           if self.score > self.highest_score:
               self.highest_score = self.score
               self.save_highest_score()

           self.menu_title = "G  A  M  E    O  V  E  R"
           self.menu_button_title = "RESTART"
           self.menu_widget.opacity = 1

           self.pause_button.disabled = True
           self.pause_button.opacity = 0

           Clock.schedule_once(self.play_voice_game_over, 1)
           print("GAME OVER")


    def on_menu_buton_pressed(self):
        if self.state_game_pause:
            self.menu_widget.opacity = 0
            self.SPEED_Y = self.state_speed_y_pause
            self.state_speed_y_pause = 0
            self.SPEED_X = 3
            print("REPRISE")
            self.on_resume()
            self.state_game_pause = False

        else:
            if self.state_game_over:
                self.sound_restart.play()
                self.on_resume()
            else:
                self.sound_begin.play()

                if not self.state_game_pause:
                    self.create_pause_button()

            self.reset_game()
            self.state_game_has_started = True
            self.menu_widget.opacity = 0

        self.sound_background_music.loop = True
        self.sound_background_music.play()


class GalaxyApp(App):
    pass


GalaxyApp().run()