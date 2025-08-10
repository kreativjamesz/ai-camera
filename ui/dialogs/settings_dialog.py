from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp

from ..components import CustomButton, CustomLabel, CustomInput

class SettingsDialog(Popup):
    """
    Settings Dialog Component - Similar to React/Vue settings modal components
    
    Provides a comprehensive settings dialog with various configuration options.
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        self.title = "Settings"
        self.size_hint = (0.9, 0.8)
        self.auto_dismiss = True
        
        self._setup_dialog()
    
    def _setup_dialog(self):
        """Setup dialog content and layout"""
        # Main container
        main_layout = BoxLayout(orientation='vertical', spacing=dp(20), padding=[dp(20), dp(20), dp(20), dp(20)])
        
        # Scrollable content
        scroll = ScrollView(size_hint=(1, 1))
        content_layout = BoxLayout(orientation='vertical', spacing=dp(15), size_hint=(1, None))
        content_layout.bind(minimum_height=content_layout.setter('height'))
        
        # Camera settings section
        camera_section = self._create_camera_section()
        content_layout.add_widget(camera_section)
        
        # AI settings section
        ai_section = self._create_ai_section()
        content_layout.add_widget(ai_section)
        
        # App settings section
        app_section = self._create_app_section()
        content_layout.add_widget(app_section)
        
        # Close button
        close_btn = CustomButton(
            text='Close',
            bg_color=(0.2, 0.6, 1, 1),
            size_hint=(1, None),
            height=dp(50)
        )
        close_btn.bind(on_press=self.dismiss)
        
        scroll.add_widget(content_layout)
        main_layout.add_widget(scroll)
        main_layout.add_widget(close_btn)
        
        self.content = main_layout
    
    def _create_camera_section(self):
        """Create camera settings section"""
        section = BoxLayout(orientation='vertical', spacing=dp(10), size_hint=(1, None), height=dp(200))
        
        # Section header
        header = CustomLabel(
            text='Camera Settings',
            text_color=(0.2, 0.6, 1, 1),
            font_size='18sp',
            size_hint=(1, None),
            height=dp(30)
        )
        
        # Resolution setting
        resolution_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        resolution_label = CustomLabel(text='Resolution:', size_hint=(0.4, 1))
        resolution_input = CustomInput(
            text='1920x1080',
            size_hint=(0.6, 1)
        )
        resolution_layout.add_widget(resolution_label)
        resolution_layout.add_widget(resolution_input)
        
        # Quality setting
        quality_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        quality_label = CustomLabel(text='Quality:', size_hint=(0.4, 1))
        quality_input = CustomInput(
            text='High',
            size_hint=(0.6, 1)
        )
        quality_layout.add_widget(quality_label)
        quality_layout.add_widget(quality_input)
        
        section.add_widget(header)
        section.add_widget(resolution_layout)
        section.add_widget(quality_layout)
        
        return section
    
    def _create_ai_section(self):
        """Create AI settings section"""
        section = BoxLayout(orientation='vertical', spacing=dp(10), size_hint=(1, None), height=dp(150))
        
        # Section header
        header = CustomLabel(
            text='AI Settings',
            text_color=(0.2, 0.8, 0.2, 1),
            font_size='18sp',
            size_hint=(1, None),
            height=dp(30)
        )
        
        # AI mode setting
        mode_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        mode_label = CustomLabel(text='AI Mode:', size_hint=(0.4, 1))
        mode_input = CustomInput(
            text='Auto',
            size_hint=(0.6, 1)
        )
        mode_layout.add_widget(mode_label)
        mode_layout.add_widget(mode_input)
        
        section.add_widget(header)
        section.add_widget(mode_layout)
        
        return section
    
    def _create_app_section(self):
        """Create app settings section"""
        section = BoxLayout(orientation='vertical', spacing=dp(10), size_hint=(1, None), height=dp(150))
        
        # Section header
        header = CustomLabel(
            text='App Settings',
            text_color=(0.8, 0.2, 0.8, 1),
            font_size='18sp',
            size_hint=(1, None),
            height=dp(30)
        )
        
        # Theme setting
        theme_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        theme_label = CustomLabel(text='Theme:', size_hint=(0.4, 1))
        theme_input = CustomInput(
            text='Light',
            size_hint=(0.6, 1)
        )
        theme_layout.add_widget(theme_label)
        theme_layout.add_widget(theme_input)
        
        section.add_widget(header)
        section.add_widget(theme_layout)
        
        return section
    
    @staticmethod
    def show():
        """Static method to show settings dialog"""
        dialog = SettingsDialog()
        dialog.open()
        return dialog
