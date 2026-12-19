from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.video import Video
from kivy.core.window import Window

class FeedApp(App):
    likes = 7117
    def build(self):
        Window.clearcolor = (0.02, 0.02, 0.02, 1)
        root = FloatLayout()

        video = Video(source='video.mp4', state='play', options={'eos': 'loop'},
                      size_hint=(1, 0.65), pos_hint={'x': 0, 'y': 0.2})
        root.add_widget(video)

        self.btn_like = Button(text=f'♥ {self.likes}', font_size='13sp',
                               size_hint=(0.2, 0.08), pos_hint={'right': 0.99, 'y': 0.55},
                               background_normal='', background_color=(0.9, 0.2, 0.2, 0.9))
        self.btn_like.bind(on_release=self.curtir)
        root.add_widget(self.btn_like)

        info = Label(text='@usuario\nDescrição do vídeo...\n♫ som original',
                     halign='left', font_size='13sp', color=(1, 1, 1, 1),
                     size_hint=(0.8, 0.15), pos_hint={'x': 0.03, 'y': 0.05})
        info.bind(size=info.setter('text_size'))
        root.add_widget(info)

        return root

    def curtir(self, i):
        self.likes += 1
        i.text = f'♥ {self.likes}'

if __name__ == '__main__':
    FeedApp().run()
