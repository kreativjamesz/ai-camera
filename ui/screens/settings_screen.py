from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.switch import Switch
from kivy.uix.slider import Slider
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.properties import BooleanProperty, NumericProperty, StringProperty

from ..components import CustomButton, CustomLabel, CustomInput, CardWidget

class SettingsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'settings'
        self._setup_screen()
    
    def _setup_screen(self):
        main_layout = BoxLayout(orientation='vertical', spacing=dp(20), padding=[dp(20), dp(20), dp(20), dp(20)])
        
        header = self._create_header()
        main_layout.add_widget(header)
        
        content = self._create_content()
        main_layout.add_widget(content)
        
        self.add_widget(main_layout)
    
    def _create_header(self):
        header_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(60))
        
        back_btn = CustomButton(
            text='← Back',
            bg_color=(0.5, 0.5, 0.5, 1),
            size_hint=(None, 1),
            width=dp(80)
        )
        back_btn.bind(on_press=self._go_back)
        
        title = CustomLabel(
            text='Settings',
            text_color=(0.2, 0.2, 0.2, 1),
            font_size='20sp',
            size_hint=(1, 1)
        )
        
        header_layout.add_widget(back_btn)
        header_layout.add_widget(title)
        
        return header_layout
    
    def _create_content(self):
        scroll = ScrollView(size_hint=(1, 1))
        content_layout = BoxLayout(orientation='vertical', spacing=dp(15), size_hint=(1, None))
        content_layout.bind(minimum_height=content_layout.setter('height'))
        
        # Camera settings
        camera_card = self._create_camera_settings()
        content_layout.add_widget(camera_card)
        
        # AI settings
        ai_card = self._create_ai_settings()
        content_layout.add_widget(ai_card)
        
        # App settings
        app_card = self._create_app_settings()
        content_layout.add_widget(app_card)
        
        # Save button
        save_btn = CustomButton(
            text='Save Settings',
            bg_color=(0.2, 0.7, 0.3, 1),
            size_hint=(1, None),
            height=dp(50)
        )
        save_btn.bind(on_press=self._save_settings)
        content_layout.add_widget(save_btn)
        
        scroll.add_widget(content_layout)
        return scroll
    
    def _create_camera_settings(self):
        card = CardWidget(
            title='Camera Settings',
            subtitle='Configure camera behavior',
            size_hint=(1, None),
            height=dp(200)
        )
        
        content = BoxLayout(orientation='vertical', spacing=dp(10), padding=[dp(15), dp(15), dp(15), dp(15)])
        
        # Camera resolution
        res_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        res_label = CustomLabel(text='Resolution:', size_hint=(0.4, 1))
        res_input = CustomInput(
            text='1920x1080',
            size_hint=(0.6, 1),
            multiline=False
        )
        res_layout.add_widget(res_label)
        res_layout.add_widget(res_input)
        content.add_widget(res_layout)
        
        # Auto-focus toggle
        focus_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        focus_label = CustomLabel(text='Auto-focus:', size_hint=(0.7, 1))
        focus_switch = Switch(active=True, size_hint=(0.3, 1))
        focus_layout.add_widget(focus_label)
        focus_layout.add_widget(focus_switch)
        content.add_widget(focus_layout)
        
        # Flash toggle
        flash_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        flash_label = CustomLabel(text='Flash:', size_hint=(0.7, 1))
        flash_switch = Switch(active=False, size_hint=(0.3, 1))
        flash_layout.add_widget(flash_label)
        flash_layout.add_widget(flash_switch)
        content.add_widget(flash_layout)
        
        card.content = content
        return card
    
    def _create_ai_settings(self):
        card = CardWidget(
            title='AI Settings',
            subtitle='Configure AI detection',
            size_hint=(1, None),
            height=dp(200)
        )
        
        content = BoxLayout(orientation='vertical', spacing=dp(10), padding=[dp(15), dp(15), dp(15), dp(15)])
        
        # AI detection toggle
        ai_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        ai_label = CustomLabel(text='AI Detection:', size_hint=(0.7, 1))
        ai_switch = Switch(active=True, size_hint=(0.3, 1))
        ai_layout.add_widget(ai_label)
        ai_layout.add_widget(ai_switch)
        content.add_widget(ai_layout)
        
        # Detection confidence
        conf_layout = BoxLayout(orientation='vertical', size_hint=(1, None), height=dp(60))
        conf_label = CustomLabel(text='Detection Confidence: 0.8', size_hint=(1, 0.5))
        conf_slider = Slider(min=0.1, max=1.0, value=0.8, size_hint=(1, 0.5))
        conf_slider.bind(value=lambda instance, value: conf_label.setter('text')(conf_label, f'Detection Confidence: {value:.1f}'))
        conf_layout.add_widget(conf_label)
        conf_layout.add_widget(conf_slider)
        content.add_widget(conf_layout)
        
        # Model selection
        model_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        model_label = CustomLabel(text='AI Model:', size_hint=(0.4, 1))
        model_input = CustomInput(
            text='yolov8n.pt',
            size_hint=(0.6, 1),
            multiline=False
        )
        model_layout.add_widget(model_label)
        model_layout.add_widget(model_input)
        content.add_widget(model_layout)
        
        card.content = content
        return card
    
    def _create_app_settings(self):
        card = CardWidget(
            title='App Settings',
            subtitle='General app preferences',
            size_hint=(1, None),
            height=dp(200)
        )
        
        content = BoxLayout(orientation='vertical', spacing=dp(15), padding=[dp(15), dp(15), dp(15), dp(15)])
        
        # Dark mode toggle
        theme_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        theme_label = CustomLabel(text='Dark Mode:', size_hint=(0.7, 1))
        theme_switch = Switch(active=False, size_hint=(0.3, 1))
        theme_layout.add_widget(theme_label)
        theme_layout.add_widget(theme_switch)
        content.add_widget(theme_layout)
        
        # Language selection
        lang_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        lang_label = CustomLabel(text='Language:', size_hint=(0.4, 1))
        lang_input = CustomInput(
            text='English',
            size_hint=(0.6, 1),
            multiline=False
        )
        lang_layout.add_widget(lang_label)
        lang_layout.add_widget(lang_input)
        content.add_widget(lang_layout)
        
        # Auto-save toggle
        save_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        save_label = CustomLabel(text='Auto-save:', size_hint=(0.7, 1))
        save_switch = Switch(active=True, size_hint=(0.3, 1))
        save_layout.add_widget(save_label)
        save_layout.add_widget(save_switch)
        content.add_widget(save_layout)
        
        card.content = content
        return card
    
    def _save_settings(self, instance):
        print("Settings saved successfully!")
        # Here you would implement actual settings persistence
        # For now, just print a message
    
    def _go_back(self, instance):
        print("Going back to home screen")
        # Here you would implement navigation back to home screen
