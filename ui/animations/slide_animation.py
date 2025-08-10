from kivy.animation import Animation
from kivy.properties import NumericProperty
from kivy.metrics import dp

class SlideAnimation:
    """
    Slide Animation Component - Similar to React/Vue animation libraries
    
    Provides slide in/out animations for UI components.
    """
    
    def __init__(self, duration=0.3):
        self.duration = duration
    
    def slide_in_left(self, widget, callback=None):
        """Slide in from left - similar to React/Vue slideInLeft"""
        # Store original position
        original_x = widget.x
        
        # Start position (off-screen left)
        widget.x = -widget.width
        
        # Create slide animation
        anim = Animation(x=original_x, duration=self.duration, transition='out_back')
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def slide_in_right(self, widget, callback=None):
        """Slide in from right - similar to React/Vue slideInRight"""
        # Store original position
        original_x = widget.x
        
        # Start position (off-screen right)
        widget.x = widget.parent.width if widget.parent else 800
        
        # Create slide animation
        anim = Animation(x=original_x, duration=self.duration, transition='out_back')
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def slide_in_up(self, widget, callback=None):
        """Slide in from bottom - similar to React/Vue slideInUp"""
        # Store original position
        original_y = widget.y
        
        # Start position (off-screen bottom)
        widget.y = -widget.height
        
        # Create slide animation
        anim = Animation(y=original_y, duration=self.duration, transition='out_back')
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def slide_in_down(self, widget, callback=None):
        """Slide in from top - similar to React/Vue slideInDown"""
        # Store original position
        original_y = widget.y
        
        # Start position (off-screen top)
        widget.y = widget.parent.height if widget.parent else 600
        
        # Create slide animation
        anim = Animation(y=original_y, duration=self.duration, transition='out_back')
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def slide_out_left(self, widget, callback=None):
        """Slide out to left"""
        # Create slide animation
        anim = Animation(x=-widget.width, duration=self.duration, transition='in_back')
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def slide_out_right(self, widget, callback=None):
        """Slide out to right"""
        target_x = widget.parent.width if widget.parent else 800
        
        # Create slide animation
        anim = Animation(x=target_x, duration=self.duration, transition='in_back')
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def slide_out_up(self, widget, callback=None):
        """Slide out to top"""
        target_y = widget.parent.height if widget.parent else 600
        
        # Create slide animation
        anim = Animation(y=target_y, duration=self.duration, transition='in_back')
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def slide_out_down(self, widget, callback=None):
        """Slide out to bottom"""
        # Create slide animation
        anim = Animation(y=-widget.height, duration=self.duration, transition='in_back')
        
        if callback:
            anim.bind(on_complete=callback)
        
        anim.start(widget)
        return anim
    
    def slide_toggle(self, widget, direction='left', callback=None):
        """Toggle slide animation"""
        if direction == 'left':
            if widget.x < 0:
                return self.slide_in_left(widget, callback)
            else:
                return self.slide_out_left(widget, callback)
        elif direction == 'right':
            if widget.x > 0:
                return self.slide_in_right(widget, callback)
            else:
                return self.slide_out_right(widget, callback)
    
    @staticmethod
    def quick_slide(widget, direction='left', duration=0.15):
        """Quick slide animation for micro-interactions"""
        anim = SlideAnimation(duration)
        return anim.slide_toggle(widget, direction)
    
    @staticmethod
    def slow_slide(widget, direction='left', duration=0.6):
        """Slow slide animation for dramatic effects"""
        anim = SlideAnimation(duration)
        return anim.slide_toggle(widget, direction)
