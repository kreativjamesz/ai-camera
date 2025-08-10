from kivy.uix.button import Button
from kivy.properties import StringProperty, ColorProperty, NumericProperty
from kivy.metrics import dp

class CustomButton(Button):
    """
    Custom Button Component - Similar to React/Vue button components
    
    Props:
        text: Button text
        bg_color: Background color (RGBA)
        text_color: Text color (RGBA)
        size_hint_x: Width hint
        size_hint_y: Height hint
        font_size: Font size in sp
    """
    
    # Properties (similar to React props)
    text = StringProperty('Click Me')
    bg_color = ColorProperty((0.2, 0.6, 1, 1))  # Blue
    text_color = ColorProperty((1, 1, 1, 1))    # White
    size_hint_x = NumericProperty(None)
    size_hint_y = NumericProperty(None)
    font_size = NumericProperty('16sp')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._setup_button()
    
    def _setup_button(self):
        """Setup button appearance and behavior"""
        # Set properties
        self.background_color = self.bg_color
        self.color = self.text_color
        self.font_size = self.font_size
        
        # Size and positioning
        if self.size_hint_x is None:
            self.size_hint_x = None
            self.width = dp(200)
        if self.size_hint_y is None:
            self.size_hint_y = None
            self.height = dp(50)
        
        # Bind events
        self.bind(on_press=self._on_press)
        self.bind(on_release=self._on_release)
    
    def _on_press(self, instance):
        """Handle button press - similar to React onClick"""
        # You can emit custom events here
        print(f"Button '{self.text}' pressed!")
    
    def _on_release(self, instance):
        """Handle button release"""
        print(f"Button '{self.text}' released!")
    
    def update_props(self, **kwargs):
        """Update button properties - similar to React setState"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self._setup_button()
