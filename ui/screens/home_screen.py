from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp

# Import our custom components
from ..components import CustomButton, CustomLabel, CardWidget

class HomeScreen(Screen):
    """
    Home Screen Component - Similar to React/Vue page components
    
    This screen demonstrates how to compose multiple components
    and handle navigation between screens.
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'home'  # Screen identifier
        self._setup_screen()
    
    def _setup_screen(self):
        """Setup the home screen layout and components"""
        # Main container
        main_layout = BoxLayout(orientation='vertical', spacing=dp(20), padding=[dp(20), dp(20), dp(20), dp(20)])
        
        # Header section
        header = self._create_header()
        main_layout.add_widget(header)
        
        # Content section with scroll
        content = self._create_content()
        main_layout.add_widget(content)
        
        # Navigation section
        navigation = self._create_navigation()
        main_layout.add_widget(navigation)
        
        self.add_widget(main_layout)
    
    def _create_header(self):
        """Create header section"""
        header_layout = BoxLayout(orientation='vertical', size_hint=(1, None), height=dp(100))
        
        # Title
        title = CustomLabel(
            text='AI Camera App',
            text_color=(0.2, 0.6, 1, 1),
            font_size='24sp',
            size_hint=(1, None),
            height=dp(40)
        )
        
        # Subtitle
        subtitle = CustomLabel(
            text='Welcome to your smart camera companion',
            text_color=(0.5, 0.5, 0.5, 1),
            font_size='16sp',
            size_hint=(1, None),
            height=dp(30)
        )
        
        header_layout.add_widget(title)
        header_layout.add_widget(subtitle)
        
        return header_layout
    
    def _create_content(self):
        """Create scrollable content section"""
        # Scrollable container
        scroll = ScrollView(size_hint=(1, 1))
        content_layout = BoxLayout(orientation='vertical', spacing=dp(15), size_hint=(1, None))
        content_layout.bind(minimum_height=content_layout.setter('height'))
        
        # Feature cards
        features = [
            {'title': 'Smart Camera', 'subtitle': 'AI-powered photo capture'},
            {'title': 'Photo Gallery', 'subtitle': 'Organize your memories'},
            {'title': 'Settings', 'subtitle': 'Customize your experience'}
        ]
        
        for feature in features:
            card = CardWidget(
                title=feature['title'],
                subtitle=feature['subtitle'],
                size_hint=(1, None),
                height=dp(100)
            )
            content_layout.add_widget(card)
        
        scroll.add_widget(content_layout)
        return scroll
    
    def _create_navigation(self):
        """Create navigation buttons"""
        nav_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(60))
        
        # Navigation buttons
        camera_btn = CustomButton(
            text='Camera',
            bg_color=(0.2, 0.8, 0.2, 1),
            size_hint=(0.5, 1)
        )
        camera_btn.bind(on_press=self._go_to_camera)
        
        gallery_btn = CustomButton(
            text='Gallery',
            bg_color=(0.8, 0.2, 0.8, 1),
            size_hint=(0.5, 1)
        )
        gallery_btn.bind(on_press=self._go_to_gallery)
        
        nav_layout.add_widget(camera_btn)
        nav_layout.add_widget(gallery_btn)
        
        return nav_layout
    
    def _go_to_camera(self, instance):
        """Navigate to camera screen"""
        print("Navigating to camera screen")
        # In a real app, you'd use: self.manager.current = 'camera'
    
    def _go_to_gallery(self, instance):
        """Navigate to gallery screen"""
        print("Navigating to gallery screen")
        # In a real app, you'd use: self.manager.current = 'gallery'
