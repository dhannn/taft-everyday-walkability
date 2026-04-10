import math

class Styles:
    PALETTE = {
        'background': '#f0efef',

        'black': '#232323',
        'black-light': '#595a5a',

        'dark-gray': '#848484',
        'gray': '#c9c9c9',
        'light-gray': '#e5e5e5',
        

        'dark-yellow': '#cccc32',
        'yellow': '#f9f06d',
        'light-yellow': '#fbf49c',

        'dark-blue': '#33afcb',
        'blue': '#69c9ca',
        'light-blue': '#a8dce0',

        'dark-red': '#f26767',
        'red': '#f6989a',
        'light-red': '#fbcccd',
    }

    ROAD_WIDTH = {
        'major': 8,
        'minor': 4
    }

    # SIDEWALK_WIDTH =  {stri: 1.4 ** (1.15 * (num + 1)) for num, stri in enumerate([ f'W{wclass}' for wclass in range(0, 6)]) }
    SIDEWALK_OPACITY = {
        'HI': 0.8,
        'MD': 0.5,
        'LO': 0.4
    }
    
    SIDEWALK_WIDTH = {
        'W0': 0.5,
        'W1': 1,
        'W2': 1.5,
        'W3': 4,
        'W4': 7.5,
        'W5': 12,
    }
    
    OBS_SIZE = {
        'W1': 2.0 ** 1.8,
        'W2': 4.0 ** 1.8,
        'W3': 8.0 ** 1.8,
        'W4': 16.0 **1.8
    }

    BUILDING_COLOR = {
        'educational': '#69c9ca',
        'commercial': "#cccc32",
        'residential': '#33afcb',
        'others': '#c9c9c9'
    }
