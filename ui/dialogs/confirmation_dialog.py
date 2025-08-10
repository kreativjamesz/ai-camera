from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp

from ..components import CustomButton, CustomLabel

class ConfirmationDialog(Popup):
    """
    Confirmation Dialog Component - Similar to React/Vue modal components
    
    Provides a reusable confirmation dialog with customizable
    title, message, and action buttons.
    """
    
    def __init__(self, title="Confirm", message="Are you sure?", 
                 confirm_text="Yes", cancel_text="No", **kwargs):
        super().__init__(**kwargs)
        
        self.title = title
        self.size_hint = (0.8, 0.4)
        self.auto_dismiss = False
        
        self._setup_dialog(message, confirm_text, cancel_text)
    
    def _setup_dialog(self, message, confirm_text, cancel_text):
        """Setup dialog content and layout"""
        # Main container
        main_layout = BoxLayout(orientation='vertical', spacing=dp(20), padding=[dp(20), dp(20), dp(20), dp(20)])
        
        # Message
        message_label = CustomLabel(
            text=message,
            text_color=(0.2, 0.2, 0.2, 1),
            font_size='16sp',
            size_hint=(1, None),
            height=dp(60)
        )
        
        # Button container
        button_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        # Cancel button
        cancel_btn = CustomButton(
            text=cancel_text,
            bg_color=(0.7, 0.7, 0.7, 1),
            size_hint=(0.5, 1)
        )
        cancel_btn.bind(on_press=self._on_cancel)
        
        # Confirm button
        confirm_btn = CustomButton(
            text=confirm_text,
            bg_color=(0.2, 0.6, 1, 1),
            size_hint=(0.5, 1)
        )
        confirm_btn.bind(on_press=self._on_confirm)
        
        # Add widgets
        button_layout.add_widget(cancel_btn)
        button_layout.add_widget(confirm_btn)
        
        main_layout.add_widget(message_label)
        main_layout.add_widget(button_layout)
        
        self.content = main_layout
        
        # Store callbacks
        self._confirm_callback = None
        self._cancel_callback = None
    
    def set_callbacks(self, on_confirm=None, on_cancel=None):
        """Set callback functions - similar to React/Vue event handlers"""
        self._confirm_callback = on_confirm
        self._cancel_callback = on_cancel
    
    def _on_confirm(self, instance):
        """Handle confirm button press"""
        if self._confirm_callback:
            self._confirm_callback()
        self.dismiss()
    
    def _on_cancel(self, instance):
        """Handle cancel button press"""
        if self._cancel_callback:
            self._cancel_callback()
        self.dismiss()
    
    @staticmethod
    def show(title="Confirm", message="Are you sure?", 
             confirm_text="Yes", cancel_text="No",
             on_confirm=None, on_cancel=None):
        """Static method to show dialog - similar to React/Vue modal helpers"""
        dialog = ConfirmationDialog(title, message, confirm_text, cancel_text)
        dialog.set_callbacks(on_confirm, on_cancel)
        dialog.open()
        return dialog
