from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import AsyncImage

class FeedApp(App):
    def build(self):
        root = FloatLayout()

        img = AsyncImage(
            source='https://picsum.photos/720/1280',
            allow_stretch=True,
            keep_ratio=False,
            size_hint=(1, 1),
            opacity=0.85
        )
        root.add_widget(img)

        side = BoxLayout(orientation='vertical', size_hint=(0.15, 0.4),
                         pos_hint={'right': 0.98, 'y': 0.15}, spacing=10)
        for icon in ['❤️', '💬', '↗️']:
            btn = Button(text=icon, font_size='28sp', background_normal='',
                         background_color=(0, 0, 0, 0.3))
            side.add_widget(btn)
        root.add_widget(side)

        info = Label(
            text='@usuario\nDescrição do vídeo...\n🎵 som original',
            halign='left', valign='bottom',
            size_hint=(0.8, 0.15), pos_hint={'x': 0.03, 'y': 0.12}
        )
        info.bind(size=info.setter('text_size'))
        root.add_widget(info)

        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.08),
                        pos_hint={'x': 0, 'y': 0})
        for t in ['🏠', '🔍', '➕', '📥', '👤']:
            nav.add_widget(Button(text=t, font_size='22sp',
                                  background_normal='',
                                  background_color=(0.1, 0.1, 0.1, 0.9)))
        root.add_widget(nav)

        return root

if __name__ == '__main__':
    FeedApp().run()
