from kivy.uix.boxlayout import BoxLayout
from kivy.properties import NumericProperty
from kivy.metrics import dp

class ResponsiveLayout(BoxLayout):
    """
    Responsive Layout Component - Similar to React/Vue responsive containers
    
    Automatically adjusts layout based on screen size and orientation.
    """
    
    breakpoint_small = NumericProperty(dp(600))
    breakpoint_medium = NumericProperty(dp(900))
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._setup_responsive()
    
    def _setup_responsive(self):
        """Setup responsive behavior"""
        self.bind(size=self._on_size_change)
        self.bind(pos=self._on_pos_change)
    
    def _on_size_change(self, instance, value):
        """Handle size changes for responsive behavior"""
        width, height = value
        
        if width < self.breakpoint_small:
            self._apply_small_layout()
        elif width < self.breakpoint_medium:
            self._apply_medium_layout()
        else:
            self._apply_large_layout()
    
    def _on_pos_change(self, instance, value):
        """Handle position changes"""
        pass
    
    def _apply_small_layout(self):
        """Apply small screen layout"""
        self.orientation = 'vertical'
        self.spacing = dp(10)
        self.padding = dp(10)
    
    def _apply_medium_layout(self):
        """Apply medium screen layout"""
        self.orientation = 'vertical'
        self.spacing = dp(15)
        self.padding = dp(20)
    
    def _apply_large_layout(self):
        """Apply large screen layout"""
        self.orientation = 'horizontal'
        self.spacing = dp(20)
        self.padding = dp(30)
