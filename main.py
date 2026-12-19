from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.core.window import Window

USUARIOS = [
    ("gossip.slz13", "35 seguidores · 46 curtidas"),
    ("filmescortess", "120 seguidores · 36 curtidas"),
    ("gossip.lg", "28 mil seguidores · 942,6 mil curtidas"),
]

CARDS = [
    ("FIXADO", "215,4 mil", (0.8, 0.1, 0.1, 1)),
    ("FIXADO", "298,8 mil", (0.1, 0.5, 0.2, 1)),
    ("FIXADO", "132,9 mil", (0.1, 0.2, 0.6, 1)),
    ("ÚLTIMAS", "545", (0.6, 0.4, 0.1, 1)),
    ("URGENTE", "158", (0.4, 0.1, 0.5, 1)),
    ("CHOQUEI", "537", (0.1, 0.4, 0.5, 1)),
]

def card(titulo, views, cor):
    box = BoxLayout(orientation='vertical')
    with box.canvas.before:
        Color(*cor)
        Rectangle(pos=box.pos, size=box.size)
    box.bind(pos=lambda b, v: setattr(b.canvas.before.children[1], 'pos', b.pos),
             size=lambda b, v: setattr(b.canvas.before.children[1], 'size', b.size))
    box.add_widget(Label(text=titulo, font_size='13sp', bold=True, color=(1, 1, 1, 1)))
    box.add_widget(Label(text=f'▷ {views}', font_size='12sp', color=(1, 1, 1, 1)))
    return box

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
            top.add_widget(Button(text=txt, font_size='14sp',
                                  background_normal='',
                                  background_color=(0.08, 0.08, 0.08, 1),
                                  color=(1, 1, 1, 1) if txt == 'Para você' else (0.6, 0.6, 0.6, 1)))
        root.add_widget(top)

        side = BoxLayout(orientation='vertical', size_hint=(0.18, 0.45),
                         pos_hint={'right': 0.99, 'y': 0.17}, spacing=6)
        self.btn_like = Button(text=f'♥ {self.likes}', font_size='13sp',
                               background_normal='', background_color=(0.9, 0.2, 0.2, 0.9))
        self.btn_like.bind(on_release=self.curtir)
        side.add_widget(self.btn_like)

        self.btn_coment = Button(text=f'Coment. {self.coments}', font_size='11sp',
                                 background_normal='', background_color=(0.2, 0.2, 0.2, 0.9))
        self.btn_coment.bind(on_release=self.comentar)
        side.add_widget(self.btn_coment)

        self.btn_salvar = Button(text=f'Salvar {self.salvos}', font_size='11sp',
                                 background_normal='', background_color=(0.2, 0.2, 0.2, 0.9))
        self.btn_salvar.bind(on_release=self.salvar)
        side.add_widget(self.btn_salvar)

        self.btn_enviar = Button(text=f'Enviar {self.envios}', font_size='11sp',
                                 background_normal='', background_color=(0.2, 0.2, 0.2, 0.9))
        self.btn_enviar.bind(on_release=self.enviar)
        side.add_widget(self.btn_enviar)
        root.add_widget(side)

        info = Label(text='@lucaspixalerta\nBem vindos ao Jornal N Notícias\n♫ som original', halign='left',
                     font_size='13sp', size_hint=(0.8, 0.16), pos_hint={'x': 0.03, 'y': 0.1})
        info.bind(size=info.setter('text_size')); info.disabled = True
        root.add_widget(info)

        root.add_widget(self.barra('Início'))
        self.add_widget(root)

    def curtir(self, i): self.likes += 1; i.text = f'♥ {self.likes}'
    def comentar(self, i): self.coments += 1; i.text = f'Coment. {self.coments}'
    def salvar(self, i): self.salvos += 1; i.text = f'Salvar {self.salvos}'
    def enviar(self, i): self.envios += 1; i.text = f'Enviar {self.envios}'

    def barra(self, ativo):
        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09), spacing=2)
        for t in ['Início', 'Busca', '+', 'Mensagens', 'Perfil']:
            b = Button(text=t, font_size='12sp', background_normal='',
                       background_color=(0.1, 0.7, 0.8, 1) if t == '+' else (0.05, 0.05, 0.05, 1),
                       color=(1, 1, 1, 1) if t == ativo else (0.6, 0.6, 0.6, 1))
            b.bind(on_release=lambda i, x=t: self.navegar(x))
            nav.add_widget(b)
        return nav

    def navegar(self, t):
        if t == 'Busca': self.manager.current = 'busca'
        elif t == 'Perfil': self.manager.current = 'perfil'
        elif t == 'Início': self.manager.current = 'feed'

class BuscaScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical', padding=8, spacing=8)
        self.entry = TextInput(hint_text='Pesquisar...', multiline=False, size_hint=(0.85, None), height=44)
        self.entry.bind(text=self.filtrar)
        row = BoxLayout(size_hint=(1, None), height=44, spacing=6)
        row.add_widget(self.entry)
        row.add_widget(Button(text='⌕', size_hint=(0.15, 1), background_normal='',
                              background_color=(0.8, 0.1, 0.3, 1)))
        root.add_widget(row)

        abas = BoxLayout(size_hint=(1, None), height=40, spacing=4)
        for t in ['Perguntar', 'Melhores', 'Vídeos', 'Usuários', 'Loja']:
            abas.add_widget(Button(text=t, font_size='12sp', background_normal='',
                                   background_color=(0.1, 0.1, 0.1, 1), color=(1, 1, 1, 1)))
        root.add_widget(abas)

        self.lista = BoxLayout(orientation='vertical', spacing=8, size_hint_y=None)
        self.lista.bind(minimum_height=self.lista.setter('height'))
        sc = ScrollView(size_hint=(1, 1)); sc.add_widget(self.lista)
        root.add_widget(sc)
        self.render(USUARIOS)
        root.add_widget(self.barra('Busca'))
        self.add_widget(root)

    def render(self, us):
        self.lista.clear_widgets()
        for nome, info in us:
            row = BoxLayout(orientation='horizontal', size_hint_y=None, height=64, spacing=8)
            row.add_widget(Label(text='●', font_size='28sp', color=(0.9, 0.2, 0.5, 1), size_hint=(0.15, 1)))
            col = BoxLayout(orientation='vertical')
            col.add_widget(Label(text=nome, font_size='15sp', bold=True, halign='left', color=(1, 1, 1, 1)))
            col.add_widget(Label(text=info, font_size='11sp', halign='left', color=(0.6, 0.6, 0.6, 1)))
            for l in col.children: l.bind(size=l.setter('text_size'))
            row.add_widget(col)
            b = Button(text='Seguir', font_size='12sp', size_hint=(0.25, 0.8),
                       background_normal='', background_color=(0.8, 0.1, 0.3, 1), color=(1, 1, 1, 1))
            b.bind(on_release=lambda i: setattr(i, 'text', 'Seguindo' if i.text == 'Seguir' else 'Seguir'))
            row.add_widget(b)
            self.lista.add_widget(row)

    def filtrar(self, i, t):
        t = t.lower().strip()
        self.render([u for u in USUARIOS if t in u[0].lower()] if t else USUARIOS)

    def barra(self, ativo):
        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09), spacing=2)
        for t in ['Início', 'Busca', '+', 'Mensagens', 'Perfil']:
            b = Button(text=t, font_size='12sp', background_normal='',
                       background_color=(0.05, 0.05, 0.05, 1),
                       color=(1, 1, 1, 1) if t == ativo else (0.6, 0.6, 0.6, 1))
            b.bind(on_release=lambda i, x=t: self.navegar(x))
            nav.add_widget(b)
        return nav

    def navegar(self, t):
        if t == 'Início': self.manager.current = 'feed'
        elif t == 'Perfil': self.manager.current = 'perfil'

class PerfilScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical', padding=10, spacing=8)

        top = BoxLayout(size_hint_y=None, height=70, spacing=10)
        avatar = Button(text='LG', font_size='24sp', bold=True, background_normal='',
                        background_color=(0.1, 0.8, 0.2, 1), color=(1, 1, 1, 1),
                        size_hint=(0.28, 1))
        col = BoxLayout(orientation='vertical')
        col.add_widget(Label(text='Lucas Gabriel TV', font_size='18sp', bold=True, halign='left', color=(1, 1, 1, 1)))
        col.add_widget(Label(text='@lucaspixalerta', font_size='12sp', halign='left', color=(0.6, 0.6, 0.6, 1)))
        for l in col.children: l.bind(size=l.setter('text_size'))
        top.add_widget(avatar); top.add_widget(col)
        root.add_widget(top)

        stats = BoxLayout(size_hint_y=None, height=60, spacing=6)
        for num, lab in [('1.110', 'Seguindo'), ('4.119', 'Seguidores'), ('43,9 mil', 'Curtidas')]:
            box = BoxLayout(orientation='vertical')
            box.add_widget(Label(text=num, font_size='16sp', bold=True, color=(1, 1, 1, 1)))
            box.add_widget(Label(text=lab, font_size='11sp', color=(0.6, 0.6, 0.6, 1)))
            stats.add_widget(box)
        root.add_widget(stats)

        bio = Label(text='bem vindos ao Jornal N Notícias', halign='left', font_size='13sp',
                    color=(1, 1, 1, 1), size_hint_y=None, height=30)
        bio.bind(size=bio.setter('text_size'))
        root.add_widget(bio)

        btns = BoxLayout(size_hint_y=None, height=40, spacing=6)
        for t in ['Seus pedidos', 'Carteira', 'Vitrine', 'Apoia']:
            btns.add_widget(Button(text=t, font_size='11sp', background_normal='',
                                   background_color=(0.15, 0.15, 0.15, 1), color=(1, 1, 1, 1)))
        root.add_widget(btns)

        grade = GridLayout(cols=3, spacing=4, size_hint_y=None)
        grade.bind(minimum_height=grade.setter('height'))
        for titulo, views, cor in CARDS:
            grade.add_widget(card(titulo, views, cor))
        sc = ScrollView(size_hint=(1, 1)); sc.add_widget(grade)
        root.add_widget(sc)

        root.add_widget(self.barra('Perfil'))
        self.add_widget(root)

    def barra(self, ativo):
        nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09), spacing=2)
        for t in ['Início', 'Busca', '+', 'Mensagens', 'Perfil']:
            b = Button(text=t, font_size='12sp', background_normal='',
                       background_color=(0.05, 0.05, 0.05, 1),
                       color=(1, 1, 1, 1) if t == ativo else (0.6, 0.6, 0.6, 1))
            b.bind(on_release=lambda i, x=t: self.navegar(x))
            nav.add_widget(b)
        return nav

    def navegar(self, t):
        if t == 'Início': self.manager.current = 'feed'
        elif t == 'Busca': self.manager.current = 'busca'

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
