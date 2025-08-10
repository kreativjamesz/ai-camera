from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, ColorProperty, NumericProperty
from kivy.metrics import dp

class CardWidget(BoxLayout):
    """
    Card Widget Component - Similar to React/Vue card components
    
    Props:
        title: Card title
        subtitle: Card subtitle
        bg_color: Background color (RGBA)
        border_color: Border color (RGBA)
        elevation: Shadow depth
        padding: Internal padding
        border_radius: Corner radius
    """
    
    # Properties (similar to React props)
    title = StringProperty('Card Title')
    subtitle = StringProperty('Card Subtitle')
    bg_color = ColorProperty((1, 1, 1, 1))          # White
    border_color = ColorProperty((0.8, 0.8, 0.8, 1)) # Light gray
    elevation = NumericProperty(dp(2))
    padding = NumericProperty([dp(16), dp(16)])  # Fixed: 2 values (horizontal, vertical)
    border_radius = NumericProperty(dp(8))
    content = None  # Will store the content widget
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.spacing = dp(8)
        self._setup_card()
    
    def _setup_card(self):
        """Setup card appearance and layout"""
        # Set size hints
        self.size_hint = (1, None)
        self.height = dp(120)
        
        # Add shadow effect
        self._draw_shadow()
        
        # Add border
        self._draw_border()
        
        # Add content
        self._add_content()
    
    def _draw_shadow(self):
        """Draw shadow effect"""
        self.canvas.before.clear()
        with self.canvas.before:
            from kivy.graphics import Color, RoundedRectangle
            
            # Shadow
            Color(0, 0, 0, 0.1)
            RoundedRectangle(
                pos=(self.x + self.elevation, self.y - self.elevation),
                size=self.size,
                radius=[self.border_radius]
            )
    
    def _draw_border(self):
        """Draw card border and background"""
        self.canvas.after.clear()
        with self.canvas.after:
            from kivy.graphics import Color, RoundedRectangle, Line
            
            # Background
            Color(*self.bg_color)
            RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[self.border_radius]
            )
            
            # Border
            Color(*self.border_color)
            Line(
                rounded_rectangle=(self.x, self.y, self.width, self.height, self.border_radius),
                width=1
            )
    
    def _add_content(self):
        """Add card content"""
        from kivy.uix.label import Label
        
        # Title
        title_label = Label(
            text=self.title,
            size_hint=(1, None),
            height=dp(24),
            color=(0.2, 0.2, 0.2, 1),
            font_size='18sp',
            bold=True
        )
        
        # Subtitle
        subtitle_label = Label(
            text=self.subtitle,
            size_hint=(1, None),
            height=dp(20),
            color=(0.5, 0.5, 0.5, 1),
            font_size='14sp'
        )
        
        # Add widgets
        self.add_widget(title_label)
        self.add_widget(subtitle_label)
        
        # Store references for updates
        self.title_label = title_label
        self.subtitle_label = subtitle_label
        
        # Add external content if provided
        if self.content:
            self.add_widget(self.content)
    
    def update_props(self, **kwargs):
        """Update card properties - similar to React setState"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        
        # Update content
        if hasattr(self, 'title_label'):
            self.title_label.text = self.title
        if hasattr(self, 'subtitle_label'):
            self.subtitle_label.text = self.subtitle
        
        # Redraw
        self._draw_shadow()
        self._draw_border()
    
    def set_content(self, content_widget):
        """Set external content for the card"""
        if self.content:
            self.remove_widget(self.content)
        self.content = content_widget
        if content_widget:
            self.add_widget(content_widget)
