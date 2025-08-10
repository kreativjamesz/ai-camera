# Dark Theme Configuration
# Similar to React/Vue theme switching systems

from .colors import *

class DarkTheme:
    """
    Dark Theme Class - Similar to React/Vue theme providers
    
    Provides dark color scheme and styling for the application.
    """
    
    # Dark theme colors
    DARK_COLORS = {
        'primary': (0.4, 0.8, 1, 1),      # Light blue
        'primary_dark': (0.2, 0.6, 0.8, 1),
        'primary_light': (0.6, 0.9, 1, 1),
        
        'secondary': (1, 0.4, 0.4, 1),    # Light red
        'secondary_dark': (0.8, 0.3, 0.3, 1),
        'secondary_light': (1, 0.6, 0.6, 1),
        
        'accent': (0.4, 1, 0.4, 1),       # Light green
        'accent_dark': (0.3, 0.8, 0.3, 1),
        'accent_light': (0.6, 1, 0.6, 1),
        
        'background': (0.1, 0.1, 0.1, 1), # Dark background
        'surface': (0.15, 0.15, 0.15, 1),  # Dark surface
        'card': (0.2, 0.2, 0.2, 1),       # Dark card
        
        'text_primary': (1, 1, 1, 1),      # White text
        'text_secondary': (0.8, 0.8, 0.8, 1), # Light gray text
        'text_disabled': (0.5, 0.5, 0.5, 1),  # Gray text
        
        'border': (0.3, 0.3, 0.3, 1),     # Dark border
        'divider': (0.2, 0.2, 0.2, 1),    # Darker divider
        
        'success': (0.4, 1, 0.4, 1),      # Light green
        'warning': (1, 0.9, 0.4, 1),      # Light yellow
        'error': (1, 0.4, 0.4, 1),        # Light red
        'info': (0.4, 0.8, 1, 1)          # Light blue
    }
    
    @classmethod
    def get_color(cls, color_name):
        """Get dark theme color - similar to React/Vue theme hooks"""
        return cls.DARK_COLORS.get(color_name, cls.DARK_COLORS['text_primary'])
    
    @classmethod
    def get_all_colors(cls):
        """Get all dark theme colors"""
        return cls.DARK_COLORS.copy()
    
    @classmethod
    def apply_to_component(cls, component):
        """Apply dark theme to a component - similar to React/Vue theme context"""
        if hasattr(component, 'bg_color'):
            component.bg_color = cls.DARK_COLORS['surface']
        
        if hasattr(component, 'text_color'):
            component.text_color = cls.DARK_COLORS['text_primary']
        
        if hasattr(component, 'border_color'):
            component.border_color = cls.DARK_COLORS['border']
        
        # Recursively apply to child widgets
        for child in component.children:
            cls.apply_to_component(child)
    
    @classmethod
    def create_dark_button(cls, **kwargs):
        """Create a button with dark theme applied"""
        from ..components.custom_button import CustomButton
        
        button = CustomButton(**kwargs)
        cls.apply_to_component(button)
        return button
    
    @classmethod
    def create_dark_label(cls, **kwargs):
        """Create a label with dark theme applied"""
        from ..components.custom_label import CustomLabel
        
        label = CustomLabel(**kwargs)
        cls.apply_to_component(label)
        return label
    
    @classmethod
    def create_dark_card(cls, **kwargs):
        """Create a card with dark theme applied"""
        from ..components.card_widget import CardWidget
        
        card = CardWidget(**kwargs)
        cls.apply_to_component(card)
        return card
