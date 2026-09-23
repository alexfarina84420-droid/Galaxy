from kivy.uix.button import Button


def keyboard_closed(self):
    self._keyboard.unbind(on_key_down=self.on_keyboard_down)
    self._keyboard.unbind(on_key_up=self.on_keyboard_up)
    self._keyboard = None


def on_keyboard_down(self, keyboard, keycode, text, modifiers):
    if keycode[1] == 'left':
        self.current_speed_x = self.SPEED_X
    elif keycode[1] == 'right':
        self.current_speed_x = -self.SPEED_X
    elif keycode[1] == 'up':
        self.on_pause(self)
    return True


def on_keyboard_up(self, keyboard, keycode):
    self.current_speed_x = 0


def create_pause_button(self):

    self.pause_button = Button(
        size_hint=(.1,.15),
        pos_hint={'x': .85, 'y': .80},
        background_normal="images/pause.png",
        background_color=(1, 1, 1, 1),
        text="",
    )

    self.pause_button.bind(on_press=self.on_pause)

    self.add_widget(self.pause_button)


def create_control_buttons(self):
    """
    Crée et initialise les boutons de contrôle du vaisseau.

    Args:
        self: L'instance du jeu (accès aux attributs comme `SPEED_X`).

    Returns:
        None: Les boutons sont ajoutés directement au layout parent.

    TODO: Améliorer le design des boutons
    """

    button_color = (0.3, 0.2, 0.8, 0.3)
    button_size = (0.15, 0.3)
    button_background = ""

    # Bouton gauche
    self.left_button = Button(
        size_hint=button_size,
        pos_hint={'x': 0.05, 'y': 0.15},
        background_color=button_color,
        background_normal=button_background,
    )

    self.left_button.bind(
        on_press=lambda _: setattr(self, 'current_speed_x', self.SPEED_X),
        on_release=lambda _: setattr(self, 'current_speed_x', 0),
    )

    self.add_widget(self.left_button)

    # Bouton droit
    self.right_button = Button(
        size_hint=button_size,
        pos_hint={'x': 0.8, 'y': 0.15},
        background_color=button_color,
        background_normal=button_background,
    )

    self.right_button.bind(
        on_press=lambda _: setattr(self, 'current_speed_x', -self.SPEED_X),
        on_release=lambda _: setattr(self, 'current_speed_x', 0),
    )

    self.add_widget(self.right_button)


def on_touch_up(self, touch):
    self.current_speed_x = 0


