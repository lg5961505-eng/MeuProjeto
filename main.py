from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, Rectangle
from kivy.core.window import Window

USUARIOS = [
    ("gossip.slz13", "35 seguidores · 46 curtidas"),
    ("filmescortess", "120 seguidores · 36 curtidas"),
    ("gossip.lg", "28 mil seguidores · 942,6 mil curtidas"),
]

VIDEOS = [
    ("FIXADO · 215,4 mil", "@jornaln", (0.55, 0.1, 0.1, 1)),
    ("FIXADO · 298,8 mil", "@lucaspixalerta", (0.1, 0.4, 0.2, 1)),
    ("ÚLTIMAS · 545", "@lucaspixalerta", (0.55, 0.35, 0.1, 1)),
]

CONVERSAS = [
    ("gossip.slz13", "te mandei o vídeo 👀"),
    ("filmescortess", "segue de volta?"),
    ("gossip.lg", "novidade urgente!"),
]

def abrir_camera():
    try:
        from jnius import autoclass
        PythonActivity = autoclass('org.kivy.android.PythonActivity')
        Intent = autoclass('android.content.Intent')
        MediaStore = autoclass('android.provider.MediaStore')
        activity = PythonActivity.mActivity
        intent = Intent(MediaStore.ACTION_VIDEO_CAPTURE)
        activity.startActivity(intent)
    except Exception as e:
        print("Erro ao abrir camera:", e)

def barra_nav(screen, ativo):
    nav = BoxLayout(orientation='horizontal', size_hint=(1, 0.09), spacing=2)
    for t in ['Início', 'Busca', '+', 'Mensagens', 'Perfil']:
        b = Button(text=t, font_size='12sp' if t != '+' else '24sp',
                   background_normal='',
                   background_color=(0.1, 0.7, 0.8, 1) if t == '+' else (0.05, 0.05, 0.05, 1),
                   color=(1, 1, 1, 1) if t == ativo else (0.6, 0.6, 0.6, 1))
        b.bind(on_release=lambda i, x=t: screen.navegar(x))
        nav.add_widget(b)
    return nav

class FeedScreen(Screen):
    likes = 7117
    coments = 1180
    salvos = 1272
    envios = 543
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical')
        top = BoxLayout(orientation='horizontal', size_hint=(1, 0.07), spacing=2)
        for txt in ['Seguindo', 'Para você', 'Loja']:
            top.add_widget(Button(text=txt, font_size='14sp', background_normal='',
                                  background_color=(0.08, 0.08, 0.08, 1),
                                  color=(1, 1, 1, 1) if txt == 'Para você' else (0.6, 0.6, 0.6, 1)))
        root.add_widget(top)

        scroll = ScrollView(size_hint=(1, 0.84))
        self.lista = BoxLayout(orientation='vertical', size_hint_y=None, spacing=10)
        self.lista.bind(minimum_height=self.lista.setter('height'))
        for titulo, autor, cor in VIDEOS:
            card = BoxLayout(orientation='vertical', size_hint_y=None, height=420)
            with card.canvas.before:
                Color(*cor)
                Rectangle(pos=card.pos, size=card.size)
            card.bind(pos=lambda b, v: setattr(b.canvas.before.children[1], 'pos', b.pos),
                      size=lambda b, v: setattr(b.canvas.before.children[1], 'size', b.size))
            card.add_widget(Label(text=titulo, font_size='16sp', bold=True, color=(1, 1, 1, 1)))
            card.add_widget(Label(text=f'♪ {autor}  ·  Descrição do vídeo...', font_size='12sp',
                                  color=(1, 1, 1, 1)))
            side = BoxLayout(orientation='horizontal', size_hint_y=None, height=50, spacing=6)
            self.btn_like = Button(text=f'♥ {self.likes}', font_size='13sp', background_normal='',
                                   background_color=(0.9, 0.2, 0.2, 0.9))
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
            card.add_widget(side)
            self.lista.add_widget(card)
        scroll.add_widget(self.lista)
        root.add_widget(scroll)
        root.add_widget(barra_nav(self, 'Início'))
        self.add_widget(root)

    def curtir(self, i): self.likes += 1; i.text = f'♥ {self.likes}'
    def comentar(self, i): self.coments += 1; i.text = f'Coment. {self.coments}'
    def salvar(self, i): self.salvos += 1; i.text = f'Salvar {self.salvos}'
    def enviar(self, i): self.envios += 1; i.text = f'Enviar {self.envios}'
    def navegar(self, t):
        if t == 'Busca': self.manager.current = 'busca'
        elif t == 'Perfil': self.manager.current = 'perfil'
        elif t == 'Mensagens': self.manager.current = 'mensagens'
        elif t == '+': self.manager.current = 'criar'
        elif t == 'Início': self.manager.current = 'feed'

class BuscaScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical', padding=8, spacing=8)
        self.entry = TextInput(hint_text='Pesquisar...', multiline=False,
                               size_hint=(0.85, None), height=44)
        self.entry.bind(text=self.filtrar)
        row = BoxLayout(size_hint=(1, None), height=44, spacing=6)
        row.add_widget(self.entry)
        row.add_widget(Button(text='⌕', size_hint=(0.15, 1), background_normal='',
                              background_color=(0.8, 0.1, 0.3, 1)))
        root.add_widget(row)
        self.lista = BoxLayout(orientation='vertical', spacing=8, size_hint_y=None)
        self.lista.bind(minimum_height=self.lista.setter('height'))
        sc = ScrollView(size_hint=(1, 1)); sc.add_widget(self.lista)
        root.add_widget(sc)
        self.render(USUARIOS)
        root.add_widget(barra_nav(self, 'Busca'))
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

    def navegar(self, t):
        if t == 'Início': self.manager.current = 'feed'
        elif t == 'Perfil': self.manager.current = 'perfil'
        elif t == 'Mensagens': self.manager.current = 'mensagens'
        elif t == '+': self.manager.current = 'criar'

class MensagensScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical', padding=10, spacing=8)
        root.add_widget(Label(text='Mensagens', font_size='20sp', bold=True,
                              color=(1, 1, 1, 1), size_hint_y=None, height=40))
        sc = ScrollView(size_hint=(1, 1))
        lst = BoxLayout(orientation='vertical', spacing=8, size_hint_y=None)
        lst.bind(minimum_height=lst.setter('height'))
        for nome, msg in CONVERSAS:
            row = BoxLayout(orientation='horizontal', size_hint_y=None, height=64, spacing=8)
            row.add_widget(Label(text='●', font_size='28sp', color=(0.9, 0.2, 0.5, 1), size_hint=(0.15, 1)))
            col = BoxLayout(orientation='vertical')
            col.add_widget(Label(text=nome, font_size='15sp', bold=True, halign='left', color=(1, 1, 1, 1)))
            col.add_widget(Label(text=msg, font_size='11sp', halign='left', color=(0.6, 0.6, 0.6, 1)))
            for l in col.children: l.bind(size=l.setter('text_size'))
            row.add_widget(col)
            lst.add_widget(row)
        sc.add_widget(lst)
        root.add_widget(sc)
        root.add_widget(barra_nav(self, 'Mensagens'))
        self.add_widget(root)

    def navegar(self, t):
        if t == 'Início': self.manager.current = 'feed'
        elif t == 'Busca': self.manager.current = 'busca'
        elif t == 'Perfil': self.manager.current = 'perfil'
        elif t == '+': self.manager.current = 'criar'

class PerfilScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical', padding=10, spacing=8)
        top = BoxLayout(size_hint_y=None, height=70, spacing=10)
        top.add_widget(Button(text='LG', font_size='24sp', bold=True, background_normal='',
                              background_color=(0.1, 0.8, 0.2, 1), color=(1, 1, 1, 1),
                              size_hint=(0.28, 1)))
        col = BoxLayout(orientation='vertical')
        col.add_widget(Label(text='Lucas Gabriel TV', font_size='18sp', bold=True, halign='left', color=(1, 1, 1, 1)))
        col.add_widget(Label(text='@lucaspixalerta', font_size='12sp', halign='left', color=(0.6, 0.6, 0.6, 1)))
        for l in col.children: l.bind(size=l.setter('text_size'))
        top.add_widget(col)
        root.add_widget(top)
        stats = BoxLayout(size_hint_y=None, height=60, spacing=6)
        for num, lab in [('1.110', 'Seguindo'), ('4.119', 'Seguidores'), ('43,9 mil', 'Curtidas')]:
            box = BoxLayout(orientation='vertical')
            box.add_widget(Label(text=num, font_size='16sp', bold=True, color=(1, 1, 1, 1)))
            box.add_widget(Label(text=lab, font_size='11sp', color=(0.6, 0.6, 0.6, 1)))
            stats.add_widget(box)
        root.add_widget(stats)
        root.add_widget(Label(text='bem vindos ao Jornal N Notícias', halign='left', font_size='13sp',
                              color=(1, 1, 1, 1), size_hint_y=None, height=30))
        grade = GridLayout(cols=3, spacing=4, size_hint_y=None)
        grade.bind(minimum_height=grade.setter('height'))
        for i in range(6):
            b = BoxLayout(orientation='vertical')
            with b.canvas.before:
                Color(0.2 + 0.1*i, 0.1, 0.3, 1)
                Rectangle(pos=b.pos, size=b.size)
            b.bind(pos=lambda bb, v: setattr(bb.canvas.before.children[1], 'pos', bb.pos),
                   size=lambda bb, v: setattr(bb.canvas.before.children[1], 'size', bb.size))
            b.add_widget(Label(text=f'Vídeo {i+1}', font_size='12sp', color=(1, 1, 1, 1)))
            b.add_widget(Label(text=f'▷ {100*(i+1)}', font_size='11sp', color=(1, 1, 1, 1)))
            grade.add_widget(b)
        sc = ScrollView(size_hint=(1, 1)); sc.add_widget(grade)
        root.add_widget(sc)
        root.add_widget(barra_nav(self, 'Perfil'))
        self.add_widget(root)

    def navegar(self, t):
        if t == 'Início': self.manager.current = 'feed'
        elif t == 'Busca': self.manager.current = 'busca'
        elif t == 'Mensagens': self.manager.current = 'mensagens'
        elif t == '+': self.manager.current = 'criar'

class CriarScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation='vertical', padding=10, spacing=10)
        root.add_widget(Label(text='[prévia da câmera]', font_size='18sp',
                              color=(0.3, 0.3, 0.3, 1)))
        self.btn_rec = Button(text='● GRAVAR VÍDEO', font_size='20sp',
                              background_normal='', background_color=(0.85, 0.1, 0.25, 1),
                              color=(1, 1, 1, 1), size_hint_y=None, height=80)
        self.btn_rec.bind(on_release=self.gravar)
        root.add_widget(self.btn_rec)
        root.add_widget(Label(text='Modos: 15s · 60s · FOTO · TEXTO', font_size='12sp',
                              color=(0.7, 0.7, 0.7, 1)))
        root.add_widget(barra_nav(self, 'Criar'))
        self.add_widget(root)

    def gravar(self, i):
        i.text = '■ GRAVANDO...'
        i.background_color = (0.2, 0.2, 0.2, 1)
        abrir_camera()
        i.text = '● GRAVAR VÍDEO'
        i.background_color = (0.85, 0.1, 0.25, 1)

    def navegar(self, t):
        if t == 'Início': self.manager.current = 'feed'
        elif t == 'Busca': self.manager.current = 'busca'
        elif t == 'Perfil': self.manager.current = 'perfil'
        elif t == 'Mensagens': self.manager.current = 'mensagens'

class VibeFlowApp(App):
    def build(self):
        Window.clearcolor = (0.02, 0.02, 0.02, 1)
        sm = ScreenManager()
        sm.add_widget(FeedScreen(name='feed'))
        sm.add_widget(BuscaScreen(name='busca'))
        sm.add_widget(MensagensScreen(name='mensagens'))
        sm.add_widget(PerfilScreen(name='perfil'))
        sm.add_widget(CriarScreen(name='criar'))
        return sm

if __name__ == '__main__':
    VibeFlowApp().run()
