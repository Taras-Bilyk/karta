from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.core.audio import SoundLoader
from kivy.uix.image import Image

music_on_background = SoundLoader.load('sound/jaKarta.ogg')
music_on_background.play()
music_on_background.loop = True
music_on_background.volume = 1

class КартиApp(App):
    def build(self):
        self.layout = FloatLayout(size_hint=(1, 1),
                                  pos_hint={'x': 0, 'y': 0})
        self.image = Image(source='img/karta.png',
                      allow_stretch=True,
                      keep_ratio=False,
                      size_hint=(1, 1),
                      pos_hint={'x': 0, 'y': 0})
        self.layout.add_widget(self.image)


        return self.layout

КартиApp().run()



