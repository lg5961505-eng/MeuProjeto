from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.core.window import Window

class FeedApp(App):
    likes = 0

    def build(self):
        Window.clearcolor = (0.02, 0.02, 0.02, 1)

        root = FloatLayout()

        # Topo: abas
        top = BoxLayout(orientation='horizontal', size_hint=(1, 0.07),
                        pos_hint={'x': 0, 'y': 0.93}, spacing=2)
        for txt in ['Seguindo', 'Para você', 'Loja']:
            btn = Button(text=txt, font_size='14sp',
                         background_normal='', background_color=(0, 0, 0, 0),
                         color=(1, 1, 1, 1) if txt == 'Para você' else (0.6, 0.6, 0.6, 1))
            top.add_widget(btn)
        root.add_widget(top)

        # "Vídeo" central (fundo cinza escuro com "vídeo simulado")
        video = Label(text='[vídeo em tela cheia]',
                      font_size='18sp', color=(0.35, 0.35, 0.35, 1),
                      size_hint=(1, 0.6), pos_hint={'x': 0, 'y': 0.2})
        root.add_widget(video)

        # Botões laterais
        side = BoxLayout(orientation='vertical', size_hint=(0.16, 0.45),
                         pos_hint={'right': 0.99, 'y': 0.17}, spacing=6)

        self.like_btn = Button(text='♥ 7117', font_size='13sp',
                               background_normal='', background_color=(0.9, 0.2, 0.2, 0.85),
                               color=(1, 1, 1, 1))
        self.like_btn.bind(on_release=self.curtir)
        side.add_widget(self.like_btn)

        for txt in ['Coment. 1180', 'Salvar 1272', 'Enviar 543']:
            b = Button(text=txt, font_size='11sp',
                       background_normal='', background_color=(0, 0, 0, 0.4),
                       color=(1, 1, 1, 1))
            side.add_widget(b)
        root.add_widget(side)

        # Texto do usuário/descrição
        info = Label(
            text='@usuario\nDescrição do vídeo... mais\n♫ som original - usuario',
            halign='left', valign='bottom', font_size='13sp',
            size_hint=(0.8, 0.16), pos_hint={'x': 0.03, 'y': 0.1}
        )
        info.bind(size=info.setter('text_size'))
        root.add_widget(info)

        # Barra inferior
        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09),
                        pos_hint={'x': 0, 'y': 0}, spacing=2)
        for i, txt in enumerate(['Início', 'Amigos', '+', 'Mensagens', 'Perfil']):
            if txt == '+':
                b = Button(text='+', font_size='26sp',
                           background_normal='', background_color=(0.1, 0.7, 0.8, 1),
                           color=(1, 1, 1, 1))
            else:
                b = Button(text=txt, font_size='12sp',
                           background_normal='', background_color=(0.05, 0.05, 0.05, 1),
                           color=(1, 1, 1, 1) if txt == 'Início' else (0.6, 0.6, 0.6, 1))
            nav.add_widget(b)
        root.add_widget(nav)

        return root

    def curtir(self, instance):
        self.likes += 1
        instance.text = f'♥ {7117 + self.likes}'

if __name__ == '__main__':
    FeedApp().run()
