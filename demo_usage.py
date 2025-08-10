#!/usr/bin/env python3
"""
Demo Usage - Shows how to use all the UI components
Similar to React/Vue component examples
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp

# Import our custom components
from ui.components import CustomButton, CustomLabel, CustomInput, CardWidget
from ui.screens import HomeScreen, CameraScreen, SettingsScreen, GalleryScreen, LoginScreen
from ui.layouts import ResponsiveLayout, CustomGrid
from ui.themes import DarkTheme, get_style
from ui.dialogs import ConfirmationDialog, SettingsDialog, ErrorDialog
from ui.animations import FadeAnimation, SlideAnimation

class DemoApp(App):
    """
    Demo App - Shows how components work together
    Similar to React/Vue app composition
    """
    
    def build(self):
        # Create screen manager
        sm = ScreenManager()
        
        # Add screens - Login first, then others
        sm.add_widget(LoginScreen())
        sm.add_widget(HomeScreen())
        sm.add_widget(CameraScreen())
        sm.add_widget(SettingsScreen())
        sm.add_widget(GalleryScreen())
        
        return sm

class ComponentDemoScreen(Screen):
    """
    Component Demo Screen - Shows individual component usage
    Similar to React/Vue component playground
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'component_demo'
        self._setup_screen()
    
    def _setup_screen(self):
        """Setup demo screen with all components"""
        # Main container
        main_layout = BoxLayout(orientation='vertical', spacing=dp(20), padding=[dp(20), dp(20), dp(20), dp(20)])
        
        # Title
        title = CustomLabel(
            text='Component Demo - See how components work!',
            text_color=(0.2, 0.6, 1, 1),
            font_size='24sp',
            size_hint=(1, None),
            height=dp(50)
        )
        main_layout.add_widget(title)
        
        # Component showcase
        showcase = self._create_component_showcase()
        main_layout.add_widget(showcase)
        
        # Animation demo
        animation_demo = self._create_animation_demo()
        main_layout.add_widget(animation_demo)
        
        # Theme demo
        theme_demo = self._create_theme_demo()
        main_layout.add_widget(theme_demo)
        
        # Dialog demo
        dialog_demo = self._create_dialog_demo()
        main_layout.add_widget(dialog_demo)
        
        self.add_widget(main_layout)
    
    def _create_component_showcase(self):
        """Create component showcase section"""
        section = BoxLayout(orientation='vertical', spacing=dp(15), size_hint=(1, None), height=dp(300))
        
        # Section header
        header = CustomLabel(
            text='Component Showcase',
            text_color=(0.2, 0.2, 0.2, 1),
            font_size='18sp',
            size_hint=(1, None),
            height=dp(30)
        )
        
        # Button showcase
        button_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        primary_btn = CustomButton(
            text='Primary Button',
            bg_color=(0.2, 0.6, 1, 1)
        )
        primary_btn.bind(on_press=self._on_button_click)
        
        secondary_btn = CustomButton(
            text='Secondary Button',
            bg_color=(0.8, 0.2, 0.2, 1)
        )
        secondary_btn.bind(on_press=self._on_button_click)
        
        button_layout.add_widget(primary_btn)
        button_layout.add_widget(secondary_btn)
        
        # Input showcase
        input_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        text_input = CustomInput(
            placeholder='Type something...',
            size_hint=(0.7, 1)
        )
        
        input_btn = CustomButton(
            text='Submit',
            bg_color=(0.2, 0.8, 0.2, 1),
            size_hint=(0.3, 1)
        )
        input_btn.bind(on_press=self._on_submit_input)
        
        input_layout.add_widget(text_input)
        input_layout.add_widget(input_btn)
        
        # Card showcase
        card = CardWidget(
            title='Demo Card',
            subtitle='This shows how cards work',
            size_hint=(1, None),
            height=dp(100)
        )
        
        section.add_widget(header)
        section.add_widget(button_layout)
        section.add_widget(input_layout)
        section.add_widget(card)
        
        return section
    
    def _create_animation_demo(self):
        """Create animation demo section"""
        section = BoxLayout(orientation='vertical', spacing=dp(15), size_hint=(1, None), height=dp(200))
        
        # Section header
        header = CustomLabel(
            text='Animation Demo',
            text_color=(0.2, 0.2, 0.2, 1),
            font_size='18sp',
            size_hint=(1, None),
            height=dp(30)
        )
        
        # Animation buttons
        anim_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        fade_btn = CustomButton(
            text='Fade Animation',
            bg_color=(0.8, 0.2, 0.8, 1)
        )
        fade_btn.bind(on_press=self._on_fade_animation)
        
        slide_btn = CustomButton(
            text='Slide Animation',
            bg_color=(0.2, 0.8, 0.8, 1)
        )
        slide_btn.bind(on_press=self._on_slide_animation)
        
        anim_layout.add_widget(fade_btn)
        anim_layout.add_widget(slide_btn)
        
        # Animated widget
        self.animated_widget = CustomLabel(
            text='Watch me animate!',
            text_color=(1, 1, 1, 1),
            bg_color=(0.6, 0.6, 0.6, 1),
            size_hint=(1, None),
            height=dp(60)
        )
        
        section.add_widget(header)
        section.add_widget(anim_layout)
        section.add_widget(self.animated_widget)
        
        return section
    
    def _create_theme_demo(self):
        """Create theme demo section"""
        section = BoxLayout(orientation='vertical', spacing=dp(15), size_hint=(1, None), height=dp(150))
        
        # Section header
        header = CustomLabel(
            text='Theme Demo',
            text_color=(0.2, 0.2, 0.2, 1),
            font_size='18sp',
            size_hint=(1, None),
            height=dp(30)
        )
        
        # Theme buttons
        theme_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        light_btn = CustomButton(
            text='Light Theme',
            bg_color=(0.9, 0.9, 0.9, 1),
            text_color=(0.2, 0.2, 0.2, 1)
        )
        light_btn.bind(on_press=self._on_light_theme)
        
        dark_btn = CustomButton(
            text='Dark Theme',
            bg_color=(0.2, 0.2, 0.2, 1),
            text_color=(1, 1, 1, 1)
        )
        dark_btn.bind(on_press=self._on_dark_theme)
        
        theme_layout.add_widget(light_btn)
        theme_layout.add_widget(dark_btn)
        
        # Theme preview
        self.theme_preview = CardWidget(
            title='Theme Preview',
            subtitle='This card changes with themes',
            size_hint=(1, None),
            height=dp(80)
        )
        
        section.add_widget(header)
        section.add_widget(theme_layout)
        section.add_widget(self.theme_preview)
        
        return section
    
    def _create_dialog_demo(self):
        """Create dialog demo section"""
        section = BoxLayout(orientation='vertical', spacing=dp(15), size_hint=(1, None), height=dp(150))
        
        # Section header
        header = CustomLabel(
            text='Dialog Demo',
            text_color=(0.2, 0.2, 0.2, 1),
            font_size='18sp',
            size_hint=(1, None),
            height=dp(30)
        )
        
        # Dialog buttons
        dialog_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        confirm_btn = CustomButton(
            text='Confirm Dialog',
            bg_color=(0.2, 0.6, 1, 1)
        )
        confirm_btn.bind(on_press=self._on_confirm_dialog)
        
        error_btn = CustomButton(
            text='Error Dialog',
            bg_color=(0.8, 0.2, 0.2, 1)
        )
        error_btn.bind(on_press=self._on_error_dialog)
        
        settings_btn = CustomButton(
            text='Settings Dialog',
            bg_color=(0.2, 0.8, 0.2, 1)
        )
        settings_btn.bind(on_press=self._on_settings_dialog)
        
        dialog_layout.add_widget(confirm_btn)
        dialog_layout.add_widget(error_btn)
        dialog_layout.add_widget(settings_btn)
        
        section.add_widget(header)
        section.add_widget(dialog_layout)
        
        return section
    
    # Event handlers
    def _on_button_click(self, instance):
        """Handle button clicks"""
        print(f"Button clicked: {instance.text}")
    
    def _on_submit_input(self, instance):
        """Handle input submission"""
        print("Input submitted!")
    
    def _on_fade_animation(self, instance):
        """Handle fade animation"""
        anim = FadeAnimation()
        anim.fade_toggle(self.animated_widget)
    
    def _on_slide_animation(self, instance):
        """Handle slide animation"""
        anim = SlideAnimation()
        anim.slide_toggle(self.animated_widget, 'left')
    
    def _on_light_theme(self, instance):
        """Apply light theme"""
        # Reset to default colors
        self.theme_preview.bg_color = (1, 1, 1, 1)
        self.theme_preview.border_color = (0.8, 0.8, 0.8, 1)
        print("Light theme applied")
    
    def _on_dark_theme(self, instance):
        """Apply dark theme"""
        # Apply dark theme colors
        DarkTheme.apply_to_component(self.theme_preview)
        print("Dark theme applied")
    
    def _on_confirm_dialog(self, instance):
        """Show confirmation dialog"""
        ConfirmationDialog.show(
            title="Confirm Action",
            message="Are you sure you want to proceed?",
            on_confirm=lambda: print("Confirmed!"),
            on_cancel=lambda: print("Cancelled!")
        )
    
    def _on_error_dialog(self, instance):
        """Show error dialog"""
        ErrorDialog.show(
            title="Error",
            message="Something went wrong!",
            details="Technical details: Component failed to load"
        )
    
    def _on_settings_dialog(self, instance):
        """Show settings dialog"""
        SettingsDialog.show()

if __name__ == '__main__':
    # Run the demo app
    DemoApp().run()
