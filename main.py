from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

USUARIOS = [
    ("gossip.slz13", "35 seguidores · 46 curtidas"),
    ("filmescortess", "120 seguidores · 36 curtidas"),
    ("gossip.lg", "28 mil seguidores · 942,6 mil curtidas"),
]

VIDEOS = [
    ("Acaba de sair a segunda pesquisa do Instituto Ver...", "♥ 172"),
    ("GOSSIP SILVES URGENTE: Médico de Bolsonaro diz ...", "♥ 119,5 mil"),
    ("urgente gossip silves desativa perfil tik tok ...", "♥ 0"),
    ("GOSSIP SILVES URGENTE: Médico de Bolsonaro diz ...", "♥ 119,7 mil"),
]

class FeedScreen(Screen):
    likes = 7117
    coments = 1180
    salvos = 1272
    envios = 543

    def __init__(self, **kw):
        super().__init__(**kw)
        root = FloatLayout()

        video = Label(text='[vídeo em tela cheia]', font_size='18sp',
                      color=(0.35, 0.35, 0.35, 1),
                      size_hint=(1, 0.6), pos_hint={'x': 0, 'y': 0.2})
        video.disabled = True
        root.add_widget(video)

        top = BoxLayout(orientation='horizontal', size_hint=(1, 0.07),
                        pos_hint={'x': 0, 'y': 0.93}, spacing=2)
        for txt in ['Seguindo', 'Para você', 'Loja']:
            b = Button(text=txt, font_size='14sp', background_normal='',
                       background_color=(0, 0, 0, 0),
                       color=(1, 1, 1, 1) if txt == 'Para você' else (0.6, 0.6, 0.6, 1))
            top.add_widget(b)
        root.add_widget(top)

        side = BoxLayout(orientation='vertical', size_hint=(0.18, 0.45),
                         pos_hint={'right': 0.99, 'y': 0.17}, spacing=6)
        self.btn_like = Button(text=f'♥ {self.likes}', font_size='13sp',
                               background_normal='', background_color=(0.9, 0.2, 0.2, 0.9))
        self.btn_like.bind(on_release=self.curtir)
        side.add_widget(self.btn_like)

        self.btn_coment = Button(text=f'Coment. {self.coments}', font_size='11sp',
                                 background_normal='', background_color=(0, 0, 0, 0.5))
        self.btn_coment.bind(on_release=self.comentar)
        side.add_widget(self.btn_coment)

        self.btn_salvar = Button(text=f'Salvar {self.salvos}', font_size='11sp',
                                 background_normal='', background_color=(0, 0, 0, 0.5))
        self.btn_salvar.bind(on_release=self.salvar)
        side.add_widget(self.btn_salvar)

        self.btn_enviar = Button(text=f'Enviar {self.envios}', font_size='11sp',
                                 background_normal='', background_color=(0, 0, 0, 0.5))
        self.btn_enviar.bind(on_release=self.enviar)
        side.add_widget(self.btn_enviar)
        root.add_widget(side)

        info = Label(text='@usuario\nDescrição do vídeo... mais\n♫ som original - usuario',
                     halign='left', valign='bottom', font_size='13sp',
                     size_hint=(0.8, 0.16), pos_hint={'x': 0.03, 'y': 0.1})
        info.bind(size=info.setter('text_size'))
        info.disabled = True
        root.add_widget(info)

        root.add_widget(self.barra_inferior('Início'))
        self.add_widget(root)

    def curtir(self, i):
        self.likes += 1; i.text = f'♥ {self.likes}'
    def comentar(self, i):
        self.coments += 1; i.text = f'Coment. {self.coments}'
    def salvar(self, i):
        self.salvos += 1; i.text = f'Salvar {self.salvos}'
    def enviar(self, i):
        self.envios += 1; i.text = f'Enviar {self.envios}'

    def barra_inferior(self, ativo):
        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09),
                        pos_hint={'x': 0, 'y': 0}, spacing=2)
        for txt in ['Início', 'Busca', '+', 'Mensagens', 'Perfil']:
            if txt == '+':
                b = Button(text='+', font_size='26sp', background_normal='',
                           background_color=(0.1, 0.7, 0.8, 1))
            else:
                b = Button(text=txt, font_size='12sp', background_normal='',
                           background_color=(0.05, 0.05, 0.05, 1),
                           color=(1, 1, 1, 1) if txt == ativo else (0.6, 0.6, 0.6, 1))
            b.bind(on_release=lambda inst, t=txt: self.navegar(t))
            nav.add_widget(b)
        return nav

    def navegar(self, t):
        if t == 'Busca':
            self.manager.current = 'busca'
        elif t == 'Perfil':
            self.manager.current = 'perfil'
        elif t == 'Início':
            self.manager.current = 'feed'

class BuscaScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical', padding=8, spacing=8)
        with root.canvas:
            from kivy.graphics import Color, Rectangle
            Color(0.02, 0.02, 0.02, 1)
            Rectangle(pos=(0, 0), size=(2000, 2000))

        self.entry = TextInput(hint_text='Pesquisar...', multiline=False,
                               size_hint=(0.85, None), height=44)
        self.entry.bind(text=self.filtrar)
        busca_row = BoxLayout(size_hint=(1, None), height=44, spacing=6)
        busca_row.add_widget(self.entry)
        busca_row.add_widget(Button(text='⌕', size_hint=(0.15, 1),
                                    background_normal='', background_color=(0.8, 0.1, 0.3, 1)))
        root.add_widget(busca_row)

        abas = BoxLayout(size_hint=(1, None), height=40, spacing=4)
        for txt in ['Perguntar', 'Melhores', 'Vídeos', 'Usuários', 'Loja']:
            abas.add_widget(Button(text=txt, font_size='12sp', background_normal='',
                                   background_color=(0.1, 0.1, 0.1, 1)))
        root.add_widget(abas)

        self.lista = BoxLayout(orientation='vertical', spacing=8, size_hint_y=None)
        self.lista.bind(minimum_height=self.lista.setter('height'))
        scroll = ScrollView(size_hint=(1, 1))
        scroll.add_widget(self.lista)
        root.add_widget(scroll)

        self.render(USUARIOS)
        root.add_widget(self.barra_inferior('Busca'))
        self.add_widget(root)

    def render(self, usuarios):
        self.lista.clear_widgets()
        for nome, info in usuarios:
            row = BoxLayout(orientation='horizontal', size_hint_y=None,
                            height=64, spacing=8, padding=[4, 4])
            avatar = Label(text='●', font_size='28sp', color=(0.9, 0.2, 0.5, 1),
                           size_hint=(0.15, 1))
            row.add_widget(avatar)
            col = BoxLayout(orientation='vertical')
            col.add_widget(Label(text=nome, font_size='15sp', bold=True,
                                 halign='left', color=(1, 1, 1, 1)))
            col.add_widget(Label(text=info, font_size='11sp',
                                 halign='left', color=(0.6, 0.6, 0.6, 1)))
            for l in col.children:
                l.bind(size=l.setter('text_size'))
            row.add_widget(col)
            btn = Button(text='Seguir', font_size='12sp', size_hint=(0.25, 0.8),
                         background_normal='', background_color=(0.8, 0.1, 0.3, 1))
            btn.bind(on_release=self.seguir)
            row.add_widget(btn)
            self.lista.add_widget(row)

    def seguir(self, i):
        i.text = 'Seguindo' if i.text == 'Seguir' else 'Seguir'

    def filtrar(self, inst, txt):
        t = txt.lower().strip()
        filt = [u for u in USUARIOS if t in u[0].lower()] if t else USUARIOS
        self.render(filt)

    def barra_inferior(self, ativo):
        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09),
                        pos_hint={'x': 0, 'y': 0}, spacing=2)
        for txt in ['Início', 'Busca', '+', 'Mensagens', 'Perfil']:
            b = Button(text=txt, font_size='12sp', background_normal='',
                       background_color=(0.05, 0.05, 0.05, 1),
                       color=(1, 1, 1, 1) if txt == ativo else (0.6, 0.6, 0.6, 1))
            b.bind(on_release=lambda inst, t=txt: self.navegar(t))
            nav.add_widget(b)
        return nav

    def navegar(self, t):
        if t == 'Início':
            self.manager.current = 'feed'
        elif t == 'Perfil':
            self.manager.current = 'perfil'

class PerfilScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical', padding=12, spacing=8)
        with root.canvas:
            from kivy.graphics import Color, Rectangle
            Color(0.02, 0.02, 0.02, 1)
            Rectangle(pos=(0, 0), size=(2000, 2000))

        top = BoxLayout(size_hint_y=None, height=60, spacing=10)
        avatar = Label(text='VF', font_size='26sp', bold=True, color=(1, 1, 1, 1),
                       size_hint=(0.3, 1))
        col = BoxLayout(orientation='vertical')
        col.add_widget(Label(text='VibeFlow', font_size='18sp', bold=True,
                             halign='left', color=(1, 1, 1, 1)))
        col.add_widget(Label(text='@vibeflow', font_size='12sp',
                             halign='left', color=(0.6, 0.6, 0.6, 1)))
        for l in col.children:
            l.bind(size=l.setter('text_size'))
        top.add_widget(avatar)
        top.add_widget(col)
        root.add_widget(top)

        stats = BoxLayout(size_hint_y=None, height=60, spacing=6)
        for num, label in [('836', 'Seguindo'), ('137,4 mil', 'Seguidores'), ('8,6 mi', 'Curtidas')]:
            box = BoxLayout(orientation='vertical')
            box.add_widget(Label(text=num, font_size='16sp', bold=True, color=(1, 1, 1, 1)))
            box.add_widget(Label(text=label, font_size='11sp', color=(0.6, 0.6, 0.6, 1)))
            stats.add_widget(box)
        root.add_widget(stats)

        acoes = BoxLayout(size_hint_y=None, height=44, spacing=8)
        acoes.add_widget(Button(text='Mensagem', background_normal='',
                                background_color=(0.15, 0.15, 0.15, 1)))
        acoes.add_widget(Button(text='Seguindo ▾', background_normal='',
                                background_color=(0.15, 0.15, 0.15, 1)))
        root.add_widget(acoes)

        bio = Label(text='Brasil em pauta 🇧🇷\nPolítica, notícias e opinião',
                    halign='left', font_size='13sp', color=(1, 1, 1, 1),
                    size_hint_y=None, height=60)
        bio.bind(size=bio.setter('text_size'))
        root.add_widget(bio)

        grade = GridLayout(cols=3, spacing=4, size_hint_y=None)
        grade.bind(minimum_height=grade.setter('height'))
        for i in range(6):
            card = BoxLayout(orientation='vertical')
            card.add_widget(Label(text=f'Vídeo {i+1}', font_size='11sp', color=(0.7, 0.7, 0.7, 1)))
            card.add_widget(Label(text=f'♥ {100*(i+1)}', font_size='10sp', color=(0.9, 0.4, 0.4, 1)))
            grade.add_widget(card)
        scroll = ScrollView(size_hint=(1, 1))
        scroll.add_widget(grade)
        root.add_widget(scroll)

        root.add_widget(self.barra_inferior('Perfil'))
        self.add_widget(root)

    def barra_inferior(self, ativo):
        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09), spacing=2)
        for txt in ['Início', 'Busca', '+', 'Mensagens', 'Perfil']:
            b = Button(text=txt, font_size='12sp', background_normal='',
                       background_color=(0.05, 0.05, 0.05, 1),
                       color=(1, 1, 1, 1) if txt == ativo else (0.6, 0.6, 0.6, 1))
            b.bind(on_release=lambda inst, t=txt: self.navegar(t))
            nav.add_widget(b)
        return nav

    def navegar(self, t):
        if t == 'Início':
            self.manager.current = 'feed'
        elif t == 'Busca':
            self.manager.current = 'busca'

class VibeFlowApp(App):
    def build(self):
        Window.clearcolor = (0.02, 0.02, 0.02, 1)
        sm = ScreenManager()
        sm.add_widget(FeedScreen(name='feed'))
        sm.add_widget(BuscaScreen(name='busca'))
        sm.add_widget(PerfilScreen(name='perfil'))
        return sm

if __name__ == '__main__':
    VibeFlowApp().run()
