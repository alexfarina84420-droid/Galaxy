LEVELS_DATA = [
    {
        "level": 1,
        "min_score": 0,
        "max_score": 400,
        "speed_y": 1.10
    },
    {
        "level": 2,
        # CORRECTION : 400 (et non 300), pour commencer là où finit le
        # niveau 1. Avec 300, la barre de progression du niveau 2
        # démarrait déjà remplie au quart.
        "min_score": 400,
        "max_score": 700,
        "speed_y": 1.15
    },
    {
        "level": 3,
        "min_score": 700,
        "max_score": 1200,
        "speed_y": 1.20
    },
    {
        "level": 4,
        "min_score": 1200,
        "max_score": 1800,
        "speed_y": 1.23
    },
    {
        "level": 5,
        "min_score": 1800,
        "max_score": 2500,
        "speed_y": 1.27
    },
    {
        "level": 6,
        "min_score": 2500,
        "max_score": 3400,
        "speed_y": 1.33
    },
    {
        "level": 7,
        "min_score": 3400,
        "max_score": 4400,
        "speed_y": 1.38
    },
    {
        "level": 8,
        "min_score": 4400,
        "max_score": 5500,
        "speed_y": 1.46
    },
    {
        "level": 9,
        "min_score": 5500,
        "max_score": 6800,
        "speed_y": 1.55
    },
    {
        "level": 10,
        "min_score": 6800,
        "max_score": 8200,
        "speed_y": 1.65
    },
    {
        "level": 11,
        "min_score": 8200,
        "max_score": 9800,
        "speed_y": 1.76
    },
    {
        "level": 12,
        "min_score": 9800,
        "max_score": 11500,
        "speed_y": 1.88
    },
    {
        "level": 13,
        "min_score": 11500,
        "max_score": 13500,
        "speed_y": 2.01
    },
    {
        "level": 14,
        "min_score": 13500,
        "max_score": 16000,
        "speed_y": 2.15
    },
    {
        "level": 15,
        "min_score": 16000,
        "max_score": None,
        "speed_y": 2.30
    },
]

def get_config_level(level_number):
    """Renvoie la configuration d'un niveau (numéro à partir de 1).
    Au-delà du dernier niveau, renvoie le dernier.

    CORRECTION : l'ancienne version faisait min(level_number, len - 1),
    puis retirait encore 1. Le niveau 15 n'était donc jamais renvoyé :
    au-delà de 16 000 points, le jeu restait sur la configuration du
    niveau 14 (max 16 000) et montait d'un niveau à CHAQUE ligne.
    """
    index = min(level_number, len(LEVELS_DATA))
    return LEVELS_DATA[index - 1]




