from kivy.uix.textinput import TextInput
from kivy.properties import StringProperty, ColorProperty, NumericProperty, BooleanProperty
from kivy.metrics import dp

class CustomInput(TextInput):
    """
    Custom Input Component - Similar to React/Vue input components
    
    Props:
        placeholder: Placeholder text
        text_color: Text color (RGBA)
        bg_color: Background color (RGBA)
        border_color: Border color (RGBA)
        font_size: Font size in sp
        is_valid: Validation state
        error_message: Error message to display
    """
    
    # Properties (similar to React props)
    placeholder = StringProperty('Enter text...')
    text_color = ColorProperty((0, 0, 0, 1))        # Black
    bg_color = ColorProperty((1, 1, 1, 1))          # White
    border_color = ColorProperty((0.7, 0.7, 0.7, 1)) # Gray
    font_size = NumericProperty('16sp')
    is_valid = BooleanProperty(True)
    error_message = StringProperty('')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._setup_input()
    
    def _setup_input(self):
        """Setup input appearance and behavior"""
        # Set properties
        self.color = self.text_color
        self.font_size = self.font_size
        self.hint_text = self.placeholder
        self.hint_text_color = (0.5, 0.5, 0.5, 1)
        
        # Size and positioning
        self.size_hint = (1, None)
        self.height = dp(40)
        self.padding = [dp(10), dp(10)]
        
        # Bind events
        self.bind(text=self._on_text_change)
        self.bind(focus=self._on_focus_change)
        
        # Draw border
        self._draw_border()
    
    def _draw_border(self):
        """Draw border around input"""
        self.canvas.after.clear()
        with self.canvas.after:
            from kivy.graphics import Color, Line, Rectangle
            
            # Background
            Color(*self.bg_color)
            Rectangle(pos=self.pos, size=self.size)
            
            # Border
            border_color = (1, 0, 0, 1) if not self.is_valid else self.border_color
            Color(*border_color)
            Line(rectangle=(self.x, self.y, self.width, self.height), width=2)
    
    def _on_text_change(self, instance, value):
        """Handle text changes - similar to React onChange"""
        # You can add validation logic here
        self._validate_input(value)
        self._draw_border()
    
    def _on_focus_change(self, instance, value):
        """Handle focus changes"""
        if value:  # Focus gained
            self.border_color = (0.2, 0.6, 1, 1)  # Blue when focused
        else:      # Focus lost
            self.border_color = (0.7, 0.7, 0.7, 1)  # Gray when not focused
        self._draw_border()
    
    def _validate_input(self, text):
        """Validate input text"""
        # Example validation - you can customize this
        if len(text) < 3:
            self.is_valid = False
            self.error_message = 'Text must be at least 3 characters'
        else:
            self.is_valid = True
            self.error_message = ''
    
    def update_props(self, **kwargs):
        """Update input properties - similar to React setState"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self._setup_input()
