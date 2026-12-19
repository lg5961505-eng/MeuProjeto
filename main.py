from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

class FeedApp(App):
    likes = 7117
    coments = 1180
    salvos = 1272
    envios = 543

    def build(self):
        Window.clearcolor = (0.02, 0.02, 0.02, 1)
        root = FloatLayout()

        # Fundo "vídeo" (sem interceptar toque)
        video = Label(text='[vídeo em tela cheia]',
                      font_size='18sp', color=(0.35, 0.35, 0.35, 1),
                      size_hint=(1, 0.6), pos_hint={'x': 0, 'y': 0.2})
        video.disabled = True  # não intercepta toque
        root.add_widget(video)

        # Topo: abas (com ação de trocar texto)
        top = BoxLayout(orientation='horizontal', size_hint=(1, 0.07),
                        pos_hint={'x': 0, 'y': 0.93}, spacing=2)
        self.aba_atual = 'Para você'
        for txt in ['Seguindo', 'Para você', 'Loja']:
            b = Button(text=txt, font_size='14sp',
                       background_normal='', background_color=(0, 0, 0, 0),
                       color=(1, 1, 1, 1) if txt == 'Para você' else (0.6, 0.6, 0.6, 1))
            b.bind(on_release=lambda inst, t=txt: self.trocar_aba(inst, t))
            top.add_widget(b)
        root.add_widget(top)

        # Botões laterais (funcionais)
        side = BoxLayout(orientation='vertical', size_hint=(0.18, 0.45),
                         pos_hint={'right': 0.99, 'y': 0.17}, spacing=6)

        self.btn_like = Button(text=f'♥ {self.likes}', font_size='13sp',
                               background_normal='', background_color=(0.9, 0.2, 0.2, 0.9),
                               color=(1, 1, 1, 1))
        self.btn_like.bind(on_release=self.curtir)
        side.add_widget(self.btn_like)

        self.btn_coment = Button(text=f'Coment. {self.coments}', font_size='11sp',
                                 background_normal='', background_color=(0, 0, 0, 0.5),
                                 color=(1, 1, 1, 1))
        self.btn_coment.bind(on_release=self.comentar)
        side.add_widget(self.btn_coment)

        self.btn_salvar = Button(text=f'Salvar {self.salvos}', font_size='11sp',
                                 background_normal='', background_color=(0, 0, 0, 0.5),
                                 color=(1, 1, 1, 1))
        self.btn_salvar.bind(on_release=self.salvar)
        side.add_widget(self.btn_salvar)

        self.btn_enviar = Button(text=f'Enviar {self.envios}', font_size='11sp',
                                 background_normal='', background_color=(0, 0, 0, 0.5),
                                 color=(1, 1, 1, 1))
        self.btn_enviar.bind(on_release=self.enviar)
        side.add_widget(self.btn_enviar)

        root.add_widget(side)

        # Texto do usuário/descrição
        info = Label(
            text='@usuario\nDescrição do vídeo... mais\n♫ som original - usuario',
            halign='left', valign='bottom', font_size='13sp',
            size_hint=(0.8, 0.16), pos_hint={'x': 0.03, 'y': 0.1})
        info.bind(size=info.setter('text_size'))
        info.disabled = True
        root.add_widget(info)

        # Barra inferior (funcional)
        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09),
                        pos_hint={'x': 0, 'y': 0}, spacing=2)
        for txt in ['Início', 'Amigos', '+', 'Mensagens', 'Perfil']:
            if txt == '+':
                b = Button(text='+', font_size='26sp',
                           background_normal='', background_color=(0.1, 0.7, 0.8, 1),
                           color=(1, 1, 1, 1))
            else:
                b = Button(text=txt, font_size='12sp',
                           background_normal='', background_color=(0.05, 0.05, 0.05, 1),
                           color=(1, 1, 1, 1) if txt == 'Início' else (0.6, 0.6, 0.6, 1))
            b.bind(on_release=lambda inst, t=txt: self.navegar(t))
            nav.add_widget(b)
        root.add_widget(nav)

        self.root_ref = root
        return root

    def curtir(self, instance):
        self.likes += 1
        instance.text = f'♥ {self.likes}'

    def comentar(self, instance):
        self.coments += 1
        instance.text = f'Coment. {self.coments}'

    def salvar(self, instance):
        self.salvos += 1
        instance.text = f'Salvar {self.salvos}'

    def enviar(self, instance):
        self.envios += 1
        instance.text = f'Enviar {self.envios}'

    def trocar_aba(self, instance, txt):
        self.aba_atual = txt
        instance.color = (1, 1, 1, 1)

    def navegar(self, txt):
        if txt == '+':
            self.likes += 1
            self.btn_like.text = f'♥ {self.likes}'

if __name__ == '__main__':
    FeedApp().run()
