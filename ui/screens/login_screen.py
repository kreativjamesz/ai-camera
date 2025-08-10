from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp

from ..components import CustomButton, CustomLabel, CustomInput, CardWidget

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'login'
        self._setup_screen()
    
    def _setup_screen(self):
        """Setup the login screen layout"""
        # Main container with centered content
        main_layout = BoxLayout(
            orientation='vertical', 
            spacing=dp(20), 
            padding=[dp(40), dp(40), dp(40), dp(40)]
        )
        
        # Add some space at the top
        main_layout.add_widget(BoxLayout(size_hint=(1, 0.2)))
        
        # Login card
        login_card = self._create_login_card()
        main_layout.add_widget(login_card)
        
        # Add some space at the bottom
        main_layout.add_widget(BoxLayout(size_hint=(1, 0.2)))
        
        self.add_widget(main_layout)
    
    def _create_login_card(self):
        """Create the login form card"""
        card = CardWidget(
            title='Welcome Back!',
            subtitle='Sign in to your AI Camera App',
            size_hint=(1, None),
            height=dp(300)
        )
        
        # Login form content
        content = BoxLayout(
            orientation='vertical', 
            spacing=dp(20), 
            padding=[dp(30), dp(30), dp(30), dp(30)]
        )
        
        # Username field
        username_label = CustomLabel(
            text='Username:',
            text_color=(0.3, 0.3, 0.3, 1),
            font_size='16sp',
            size_hint=(1, None),
            height=dp(30)
        )
        content.add_widget(username_label)
        
        username_input = CustomInput(
            placeholder='Enter your username',
            size_hint=(1, None),
            height=dp(45),
            multiline=False
        )
        content.add_widget(username_input)
        
        # Password field
        password_label = CustomLabel(
            text='Password:',
            text_color=(0.3, 0.3, 0.3, 1),
            font_size='16sp',
            size_hint=(1, None),
            height=dp(30)
        )
        content.add_widget(password_label)
        
        password_input = CustomInput(
            placeholder='Enter your password',
            size_hint=(1, None),
            height=dp(45),
            multiline=False,
            password=True
        )
        content.add_widget(password_input)
        
        # Login button
        login_btn = CustomButton(
            text='Login',
            bg_color=(0.2, 0.7, 0.3, 1),
            size_hint=(1, None),
            height=dp(50)
        )
        login_btn.bind(on_press=self._on_login)
        content.add_widget(login_btn)
        
        card.set_content(content)
        return card
    
    def _on_login(self, instance):
        """Handle login button press"""
        print("Login button pressed!")
        # Here you would implement actual login logic
        # For now, just print a message
        print("Login successful! Redirecting to home...")
        # In a real app, you'd use: self.manager.current = 'home'
