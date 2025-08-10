# Styles Configuration
# Similar to CSS classes or React/Vue style systems

from .colors import *

# Typography Styles
TEXT_STYLES = {
    'h1': {
        'font_size': '32sp',
        'color': TEXT_PRIMARY,
        'bold': True
    },
    'h2': {
        'font_size': '24sp',
        'color': TEXT_PRIMARY,
        'bold': True
    },
    'h3': {
        'font_size': '20sp',
        'color': TEXT_PRIMARY,
        'bold': True
    },
    'body': {
        'font_size': '16sp',
        'color': TEXT_PRIMARY,
        'bold': False
    },
    'caption': {
        'font_size': '14sp',
        'color': TEXT_SECONDARY,
        'bold': False
    },
    'button': {
        'font_size': '16sp',
        'color': WHITE,
        'bold': True
    }
}

# Button Styles
BUTTON_STYLES = {
    'primary': {
        'bg_color': PRIMARY_COLOR,
        'text_color': WHITE,
        'size_hint': (None, None),
        'size': (200, 50),
        'border_radius': 8
    },
    'secondary': {
        'bg_color': SECONDARY_COLOR,
        'text_color': WHITE,
        'size_hint': (None, None),
        'size': (200, 50),
        'border_radius': 8
    },
    'outline': {
        'bg_color': TRANSPARENT,
        'text_color': PRIMARY_COLOR,
        'border_color': PRIMARY_COLOR,
        'size_hint': (None, None),
        'size': (200, 50),
        'border_radius': 8
    },
    'small': {
        'bg_color': PRIMARY_COLOR,
        'text_color': WHITE,
        'size_hint': (None, None),
        'size': (120, 40),
        'border_radius': 6
    }
}

# Card Styles
CARD_STYLES = {
    'default': {
        'bg_color': BG_CARD,
        'border_color': GRAY_LIGHT,
        'elevation': 2,
        'border_radius': 8,
        'padding': 16
    },
    'elevated': {
        'bg_color': BG_CARD,
        'border_color': GRAY_LIGHT,
        'elevation': 4,
        'border_radius': 12,
        'padding': 20
    },
    'outlined': {
        'bg_color': TRANSPARENT,
        'border_color': PRIMARY_COLOR,
        'elevation': 0,
        'border_radius': 8,
        'padding': 16
    }
}

# Input Styles
INPUT_STYLES = {
    'default': {
        'bg_color': WHITE,
        'text_color': TEXT_PRIMARY,
        'border_color': GRAY,
        'font_size': '16sp',
        'padding': 12,
        'border_radius': 6
    },
    'focused': {
        'bg_color': WHITE,
        'text_color': TEXT_PRIMARY,
        'border_color': PRIMARY_COLOR,
        'font_size': '16sp',
        'padding': 12,
        'border_radius': 6
    },
    'error': {
        'bg_color': WHITE,
        'text_color': TEXT_PRIMARY,
        'border_color': ERROR_COLOR,
        'font_size': '16sp',
        'padding': 12,
        'border_radius': 6
    }
}

# Layout Styles
LAYOUT_STYLES = {
    'container': {
        'spacing': 20,
        'padding': 20
    },
    'section': {
        'spacing': 15,
        'padding': 15
    },
    'card_container': {
        'spacing': 10,
        'padding': 10
    }
}

def get_style(style_type, variant='default'):
    """Get style configuration - similar to React/Vue theme system"""
    if style_type == 'text':
        return TEXT_STYLES.get(variant, TEXT_STYLES['body'])
    elif style_type == 'button':
        return BUTTON_STYLES.get(variant, BUTTON_STYLES['primary'])
    elif style_type == 'card':
        return CARD_STYLES.get(variant, CARD_STYLES['default'])
    elif style_type == 'input':
        return INPUT_STYLES.get(variant, INPUT_STYLES['default'])
    elif style_type == 'layout':
        return LAYOUT_STYLES.get(variant, LAYOUT_STYLES['container'])
    else:
        return {}
