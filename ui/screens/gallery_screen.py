from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp

from ..components import CustomButton, CustomLabel, CardWidget

class GalleryScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'gallery'
        self._setup_screen()
    
    def _setup_screen(self):
        """Setup the gallery screen layout and components"""
        # Main container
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
            text='Photo Gallery',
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
        
        # Sample photos (in real app, these would be actual images)
        sample_photos = [
            {'title': 'Photo 1', 'subtitle': 'AI Enhanced'},
            {'title': 'Photo 2', 'subtitle': 'Portrait Mode'},
            {'title': 'Photo 3', 'subtitle': 'Landscape'},
            {'title': 'Photo 4', 'subtitle': 'Night Mode'},
        ]
        
        for photo in sample_photos:
            photo_card = CardWidget(
                title=photo['title'],
                subtitle=photo['subtitle'],
                size_hint=(1, None),
                height=dp(120)
            )
            content_layout.add_widget(photo_card)
        
        scroll.add_widget(content_layout)
        return scroll
    
    def _go_back(self, instance):
        print("Going back to home screen")
