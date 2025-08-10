from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp

from ..components import CustomButton, CustomLabel

class ErrorDialog(Popup):
    """
    Error Dialog Component - Similar to React/Vue error modal components
    
    Provides a user-friendly error dialog with customizable
    error message and action buttons.
    """
    
    def __init__(self, title="Error", message="An error occurred", 
                 details="", show_details=False, **kwargs):
        super().__init__(**kwargs)
        
        self.title = title
        self.size_hint = (0.8, 0.5)
        self.auto_dismiss = True
        
        self._setup_dialog(message, details, show_details)
    
    def _setup_dialog(self, message, details, show_details):
        """Setup dialog content and layout"""
        # Main container
        main_layout = BoxLayout(orientation='vertical', spacing=dp(20), padding=[dp(20), dp(20), dp(20), dp(20)])
        
        # Error icon (emoji for simplicity)
        icon_label = CustomLabel(
            text='❌',
            font_size='48sp',
            size_hint=(1, None),
            height=dp(60)
        )
        
        # Error message
        message_label = CustomLabel(
            text=message,
            text_color=(0.8, 0.2, 0.2, 1),
            font_size='16sp',
            size_hint=(1, None),
            height=dp(40)
        )
        
        # Error details (optional)
        details_label = None
        if details and show_details:
            details_label = CustomLabel(
                text=details,
                text_color=(0.5, 0.5, 0.5, 1),
                font_size='12sp',
                size_hint=(1, None),
                height=dp(60)
            )
        
        # Button container
        button_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        # Close button
        close_btn = CustomButton(
            text='Close',
            bg_color=(0.8, 0.2, 0.2, 1),
            size_hint=(1, 1)
        )
        close_btn.bind(on_press=self.dismiss)
        
        # Add widgets
        main_layout.add_widget(icon_label)
        main_layout.add_widget(message_label)
        
        if details_label:
            main_layout.add_widget(details_label)
        
        button_layout.add_widget(close_btn)
        main_layout.add_widget(button_layout)
        
        self.content = main_layout
    
    @staticmethod
    def show(title="Error", message="An error occurred", 
             details="", show_details=False):
        """Static method to show error dialog"""
        dialog = ErrorDialog(title, message, details, show_details)
        dialog.open()
        return dialog
    
    @staticmethod
    def show_simple(message="An error occurred"):
        """Show a simple error dialog"""
        return ErrorDialog.show(message=message)
    
    @staticmethod
    def show_with_details(message="An error occurred", details="Technical details here"):
        """Show error dialog with technical details"""
        return ErrorDialog.show(message=message, details=details, show_details=True)
