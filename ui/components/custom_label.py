from kivy.uix.label import Label
from kivy.properties import StringProperty, ColorProperty, NumericProperty
from kivy.metrics import dp

class CustomLabel(Label):
    """
    Custom Label Component - Similar to React/Vue text components
    
    Props:
        text: Label text
        text_color: Text color (RGBA)
        bg_color: Background color (RGBA)
        font_size: Font size in sp
        padding: Padding around text
        border_radius: Border radius for background
    """
    
    # Properties (similar to React props)
    text = StringProperty('Default Text')
    text_color = ColorProperty((1, 1, 1, 1))    # White
    bg_color = ColorProperty((0.1, 0.1, 0.1, 0.8))  # Dark with transparency
    font_size = NumericProperty('18sp')
    padding = NumericProperty([dp(10), dp(10)])
    border_radius = NumericProperty(dp(5))
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._setup_label()
    
    def _setup_label(self):
        """Setup label appearance"""
        # Set properties
        self.color = self.text_color
        self.font_size = self.font_size
        
        # Background styling (if you want to add canvas instructions)
        self.canvas.before.clear()
        with self.canvas.before:
            from kivy.graphics import Color, RoundedRectangle
            Color(*self.bg_color)
            RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[self.border_radius]
            )
        
        # Bind size changes to update background
        self.bind(size=self._update_background, pos=self._update_background)
    
    def _update_background(self, instance, value):
        """Update background when size/position changes"""
        self.canvas.before.clear()
        with self.canvas.before:
            from kivy.graphics import Color, RoundedRectangle
            Color(*self.bg_color)
            RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[self.border_radius]
            )
    
    def update_props(self, **kwargs):
        """Update label properties - similar to React setState"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self._setup_label()
