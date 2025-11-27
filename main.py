from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.behaviors import ButtonBehavior
from kivy.graphics import Color, RoundedRectangle #(this is all for mobile runnning...)


class Hero:
    def __init__(self, name, image, info):
        self.name = name
        self.image = image
        self.info = info


class HeroCard(ButtonBehavior, BoxLayout):
    def __init__(self, hero, **kwargs):
        super().__init__(**kwargs)
        self.hero = hero
        self.orientation = 'vertical'
        self.size_hint_y = None
        self.height = 250
        self.padding = 10
        self.spacing = 5

        with self.canvas.before:
            Color(0.9, 0.9, 0.95, 1)
            self.rect = RoundedRectangle(radius=[20], pos=self.pos, size=self.size)

        self.bind(pos=self.update_rect, size=self.update_rect)

        self.img = Image(source=hero.image, size_hint=(1, None), height=150)
        self.name_label = Label(text=hero.name, font_size=18, bold=True, size_hint_y=None, height=30)
        self.info_label = Label(text=hero.info, font_size=14, size_hint_y=None, height=40)

        self.add_widget(self.img)
        self.add_widget(self.name_label)
        self.add_widget(self.info_label)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class LocalHeroesApp(App):
    def build(self):
        self.heroes = [
            Hero("Bhagat Singh", "bhagat_singh.jpg", "Freedom fighter."),
            Hero("Rani Lakshmibai", "rani_lakshmibai.jpg", "Queen of Jhansi."),
            Hero("Subhash Chandra Bose", "subhash_bose.jpg", "Leader of INA."),
            Hero("Mahatma Gandhi", "gandhi.jpg", "Father of the nation."),
            Hero("Sardar Vallabhbhai Patel", "patel.jpg", "Iron Man of India."),
            Hero("Kalpana Chawla", "kalpana.jpg", "First Indian woman in space."),
            Hero("Dr. A.P.J. Abdul Kalam", "kalam.jpg", "Missile scientist & President."),
        ]

        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.search_input = TextInput(
            hint_text="Search heroes...",
            size_hint_y=None,
            height=50,
            multiline=False,
            font_size=16
        )
        self.search_input.bind(text=self.on_search)
        main_layout.add_widget(self.search_input)

        add_btn = Button(text="Add Hero", size_hint_y=None, height=50, background_color=(0.3,0.5,0.8,1))
        add_btn.bind(on_release=self.open_add_hero_popup)
        main_layout.add_widget(add_btn)

        self.scrollview = ScrollView()
        self.grid = GridLayout(cols=2, spacing=10, padding=5, size_hint_y=None)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        self.scrollview.add_widget(self.grid)
        main_layout.add_widget(self.scrollview)

        self.load_heroes()
        return main_layout

    def load_heroes(self, filter_text=""):
        self.grid.clear_widgets()
        for hero in self.heroes:
            if filter_text.lower() in hero.name.lower():
                card = HeroCard(hero)
                card.bind(on_release=lambda x, h=hero: self.show_hero_info(h))
                self.grid.add_widget(card)

    def on_search(self, instance, value):
        self.load_heroes(filter_text=value)

    def show_hero_info(self, hero):
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        img = Image(source=hero.image, size_hint=(1, None), height=250)
        content.add_widget(img)
        content.add_widget(Label(text=hero.name, font_size=22, bold=True, size_hint_y=None, height=40))
        content.add_widget(Label(text=hero.info, font_size=16))
        close_btn = Button(text="Close", size_hint_y=None, height=50, background_color=(0.8,0.3,0.3,1))
        content.add_widget(close_btn)

        popup = Popup(title=hero.name, content=content, size_hint=(0.9, 0.7))
        close_btn.bind(on_release=popup.dismiss)
        popup.open()

    def open_add_hero_popup(self, instance):
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        self.name_input = TextInput(hint_text="Hero Name", size_hint_y=None, height=40)
        self.info_input = TextInput(hint_text="Hero Info", size_hint_y=None, height=80)
        self.img_input = TextInput(hint_text="Image filename (put in folder)", size_hint_y=None, height=40)
        save_btn = Button(text="Save", size_hint_y=None, height=50, background_color=(0.3,0.5,0.8,1))
        content.add_widget(self.name_input)
        content.add_widget(self.info_input)
        content.add_widget(self.img_input)
        content.add_widget(save_btn)

        self.add_popup = Popup(title="Add Hero", content=content, size_hint=(0.9,0.7))
        save_btn.bind(on_release=self.save_hero)
        self.add_popup.open()

    def save_hero(self, instance):
        name = self.name_input.text
        info = self.info_input.text
        image = self.img_input.text
        if name and image:
            self.heroes.append(Hero(name, image, info))
            self.load_heroes()
            self.add_popup.dismiss()

if __name__ == "__main__":
    LocalHeroesApp().run()
