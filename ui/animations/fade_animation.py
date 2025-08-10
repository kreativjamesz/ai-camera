from kivy.animation import Animation
from kivy.properties import NumericProperty
from kivy.metrics import dp

class FadeAnimation:
    """
    Fade Animation Component - Similar to React/Vue animation libraries
    
    Provides fade in/out animations for UI components.
    """
    
    def __init__(self, duration=0.3):
        self.duration = duration
    
    def fade_in(self, widget, callback=None):
        """Fade in animation - similar to React/Vue fadeIn"""
        # Start with 0 opacity
        widget.opacity = 0
        
        # Create fade in animation
        anim = Animation(opacity=1, duration=self.duration)
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def fade_out(self, widget, callback=None):
        """Fade out animation - similar to React/Vue fadeOut"""
        # Start with current opacity
        current_opacity = widget.opacity
        
        # Create fade out animation
        anim = Animation(opacity=0, duration=self.duration)
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def fade_toggle(self, widget, callback=None):
        """Toggle fade animation"""
        if widget.opacity > 0:
            return self.fade_out(widget, callback)
        else:
            return self.fade_in(widget, callback)
    
    def cross_fade(self, old_widget, new_widget, callback=None):
        """Cross fade between two widgets - similar to React/Vue transition"""
        # Position new widget over old one
        new_widget.opacity = 0
        
        # Fade out old, fade in new
        fade_out_anim = Animation(opacity=0, duration=self.duration)
        fade_in_anim = Animation(opacity=1, duration=self.duration)
        
        # Chain animations
        fade_out_anim.bind(on_complete=lambda *args: fade_in_anim.start(new_widget))
        
        if callback:
            fade_in_anim.bind(on_complete=callback)
        
        fade_out_anim.start(old_widget)
        return fade_out_anim
    
    @staticmethod
    def quick_fade(widget, duration=0.15):
        """Quick fade animation for micro-interactions"""
        anim = FadeAnimation(duration)
        return anim.fade_toggle(widget)
    
    @staticmethod
    def slow_fade(widget, duration=0.6):
        """Slow fade animation for dramatic effects"""
        anim = FadeAnimation(duration)
        return anim.fade_toggle(widget)
