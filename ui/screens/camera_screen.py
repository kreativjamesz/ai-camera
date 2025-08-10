from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.metrics import dp

# Import our custom components
from ..components import CustomButton, CustomLabel

class CameraScreen(Screen):
    """
    Camera Screen Component - Similar to React/Vue page components
    
    This screen demonstrates camera functionality and real-time
    image processing capabilities.
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'camera'
        self._setup_screen()
    
    def _setup_screen(self):
        """Setup the camera screen layout and components"""
        # Main container
        main_layout = BoxLayout(orientation='vertical', spacing=dp(20), padding=[dp(20), dp(20), dp(20), dp(20)])
        
        # Header
        header = self._create_header()
        main_layout.add_widget(header)
        
        # Camera view area
        camera_area = self._create_camera_area()
        main_layout.add_widget(camera_area)
        
        # Camera controls
        controls = self._create_camera_controls()
        main_layout.add_widget(controls)
        
        # Navigation
        navigation = self._create_navigation()
        main_layout.add_widget(navigation)
        
        self.add_widget(main_layout)
    
    def _create_header(self):
        """Create camera screen header"""
        header_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(60))
        
        # Back button
        back_btn = CustomButton(
            text='← Back',
            bg_color=(0.5, 0.5, 0.5, 1),
            size_hint=(None, 1),
            width=dp(80)
        )
        back_btn.bind(on_press=self._go_back)
        
        # Title
        title = CustomLabel(
            text='Camera',
            text_color=(0.2, 0.2, 0.2, 1),
            font_size='20sp',
            size_hint=(1, 1)
        )
        
        # Settings button
        settings_btn = CustomButton(
            text='⚙️',
            bg_color=(0.7, 0.7, 0.7, 1),
            size_hint=(None, 1),
            width=dp(50)
        )
        settings_btn.bind(on_press=self._open_settings)
        
        header_layout.add_widget(back_btn)
        header_layout.add_widget(title)
        header_layout.add_widget(settings_btn)
        
        return header_layout
    
    def _create_camera_area(self):
        """Create camera view area"""
        camera_layout = BoxLayout(orientation='vertical', size_hint=(1, 1))
        
        # Camera preview (placeholder for now)
        camera_preview = Image(
            source='',  # Will be set when camera is active
            size_hint=(1, 1),
            allow_stretch=True,
            keep_ratio=True
        )
        
        # Overlay for camera controls
        overlay = BoxLayout(orientation='vertical', size_hint=(1, 1))
        
        # AI detection info
        ai_info = CustomLabel(
            text='AI Detection: Ready',
            text_color=(0, 1, 0, 1),
            bg_color=(0, 0, 0, 0.5),
            size_hint=(None, None),
            size=(dp(200), dp(30)),
            pos_hint={'center_x': 0.5, 'top': 0.95}
        )
        
        overlay.add_widget(ai_info)
        camera_layout.add_widget(camera_preview)
        camera_layout.add_widget(overlay)
        
        # Store references
        self.camera_preview = camera_preview
        self.ai_info = ai_info
        
        return camera_layout
    
    def _create_camera_controls(self):
        """Create camera control buttons"""
        controls_layout = BoxLayout(orientation='horizontal', spacing=dp(20), size_hint=(1, None), height=dp(80))
        
        # Capture button
        capture_btn = CustomButton(
            text='📸',
            bg_color=(1, 0.2, 0.2, 1),
            size_hint=(None, None),
            size=(dp(80), dp(80))
        )
        capture_btn.bind(on_press=self._capture_photo)
        
        # Switch camera button
        switch_btn = CustomButton(
            text='🔄',
            bg_color=(0.2, 0.6, 1, 1),
            size_hint=(None, None),
            size=(dp(60), dp(60))
        )
        switch_btn.bind(on_press=self._switch_camera)
        
        # Flash button
        flash_btn = CustomButton(
            text='⚡',
            bg_color=(1, 1, 0.2, 1),
            size_hint=(None, None),
            size=(dp(60), dp(60))
        )
        flash_btn.bind(on_press=self._toggle_flash)
        
        controls_layout.add_widget(switch_btn)
        controls_layout.add_widget(capture_btn)
        controls_layout.add_widget(flash_btn)
        
        return controls_layout
    
    def _create_navigation(self):
        """Create bottom navigation"""
        nav_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        # Mode selection
        modes = ['Photo', 'Video', 'Portrait', 'AI']
        mode_buttons = []
        
        for mode in modes:
            btn = CustomButton(
                text=mode,
                bg_color=(0.7, 0.7, 0.7, 1),
                size_hint=(1, 1)
            )
            btn.bind(on_press=lambda x, m=mode: self._change_mode(m))
            mode_buttons.append(btn)
            nav_layout.add_widget(btn)
        
        return nav_layout
    
    # Event handlers
    def _go_back(self, instance):
        """Go back to previous screen"""
        print("Going back to home screen")
        # self.manager.current = 'home'
    
    def _open_settings(self, instance):
        """Open camera settings"""
        print("Opening camera settings")
    
    def _capture_photo(self, instance):
        """Capture a photo"""
        print("Capturing photo...")
        self.ai_info.text = 'AI Detection: Processing...'
        self.ai_info.text_color = (1, 1, 0, 1)
    
    def _switch_camera(self, instance):
        """Switch between front/back camera"""
        print("Switching camera...")
    
    def _toggle_flash(self, instance):
        """Toggle camera flash"""
        print("Toggling flash...")
    
    def _change_mode(self, mode):
        """Change camera mode"""
        print(f"Changing to {mode} mode")
        self.ai_info.text = f'AI Detection: {mode} Mode'
