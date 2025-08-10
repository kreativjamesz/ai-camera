#!/usr/bin/env python3
"""
Simple Login App - Using login_screen.py for debugging
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp

# Set window size for better testing
Window.size = (400, 600)

class SimpleLoginApp(App):
    def build(self):
        # Create screen manager
        sm = ScreenManager()
        
        try:
            # Try to import and use login_screen.py
            print("🔄 Trying to import LoginScreen from login_screen.py...")
            from ui.screens.login_screen import LoginScreen
            print("✅ Successfully imported LoginScreen!")
            
            # Add login screen from login_screen.py
            sm.add_widget(LoginScreen())
            print("✅ Successfully added LoginScreen to app!")
            
        except ImportError as e:
            print(f"❌ Import Error: {e}")
            self._show_error_screen(sm, "Import Error", f"Could not import LoginScreen:\n{e}")
            
        except Exception as e:
            print(f"❌ Runtime Error: {e}")
            self._show_error_screen(sm, "Runtime Error", f"Error creating LoginScreen:\n{e}")
            
        return sm
    
    def _show_error_screen(self, sm, title, message):
        """Show error screen when something goes wrong"""
        from kivy.uix.screenmanager import Screen
        
        class ErrorScreen(Screen):
            def __init__(self, **kwargs):
                super().__init__(**kwargs)
                self.name = 'error'
                
                layout = BoxLayout(
                    orientation='vertical',
                    spacing=dp(20),
                    padding=[dp(40), dp(40), dp(40), dp(40)]
                )
                
                # Error title
                title_label = Label(
                    text=title,
                    font_size='24sp',
                    color=(0.8, 0.2, 0.2, 1),
                    size_hint=(1, None),
                    height=dp(40)
                )
                layout.add_widget(title_label)
                
                # Error message
                message_label = Label(
                    text=message,
                    font_size='14sp',
                    color=(0.3, 0.3, 0.3, 1),
                    size_hint=(1, None),
                    height=dp(200),
                    text_size=(None, None),
                    halign='left',
                    valign='top'
                )
                layout.add_widget(message_label)
                
                # Instructions
                instructions = Label(
                    text="Check the console for detailed error information.\n\nThis helps us identify exactly where the bug is!",
                    font_size='12sp',
                    color=(0.5, 0.5, 0.5, 1),
                    size_hint=(1, None),
                    height=dp(80)
                )
                layout.add_widget(instructions)
                
                self.add_widget(layout)
        
        sm.add_widget(ErrorScreen())

if __name__ == "__main__":
    SimpleLoginApp().run()
