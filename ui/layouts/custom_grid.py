from kivy.uix.gridlayout import GridLayout
from kivy.properties import NumericProperty, ListProperty
from kivy.metrics import dp

class CustomGrid(GridLayout):
    """
    Custom Grid Layout Component - Similar to React/Vue grid components
    
    Provides flexible grid layout with customizable columns and spacing.
    """
    
    columns = NumericProperty(2)
    spacing_x = NumericProperty(dp(10))
    spacing_y = NumericProperty(dp(10))
    padding_x = NumericProperty(dp(10))
    padding_y = NumericProperty(dp(10))
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._setup_grid()
    
    def _setup_grid(self):
        """Setup grid properties"""
        self.cols = self.columns
        self.spacing = [self.spacing_x, self.spacing_y]
        self.padding = [self.padding_x, self.padding_y]
        
        # Bind property changes
        self.bind(columns=self._on_columns_change)
        self.bind(spacing_x=self._on_spacing_change)
        self.bind(spacing_y=self._on_spacing_change)
    
    def _on_columns_change(self, instance, value):
        """Handle column count changes"""
        self.cols = value
    
    def _on_spacing_change(self, instance, value):
        """Handle spacing changes"""
        self.spacing = [self.spacing_x, self.spacing_y]
    
    def add_widget_to_grid(self, widget, row=None, col=None):
        """Add widget to specific grid position"""
        if row is not None and col is not None:
            # Add to specific position
            self.add_widget(widget)
            # Note: Kivy GridLayout doesn't support direct row/col positioning
            # This is a limitation compared to React/Vue grid systems
        else:
            # Add to next available position
            self.add_widget(widget)
    
    def clear_grid(self):
        """Clear all widgets from grid"""
        self.clear_widgets()
    
    def get_grid_info(self):
        """Get current grid information"""
        return {
            'columns': self.cols,
            'widgets_count': len(self.children),
            'spacing': self.spacing,
            'padding': self.padding
        }
