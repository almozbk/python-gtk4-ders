# Load Gtk
import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk

class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__ (application = app)


        self.setup_window()
    
        self.setup_ui()

    def setup_window(self):
        self.set_default_size(400, 300)
        self.set_title("Pardus GTK Uygulaması")

    def setup_headerbar(self):
        pass

    def setup_ui(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL,
        spacing=60,
        margin_top=7,
        margin_start = 7,
        margin_end=7,
        margin_bottom = 7,
        )

        label = Gtk.Label(label = "ilk uygulama",
        css_classes=["title-1"]) #<h1>

        btn = Gtk.Button(label = "tıkla bana",
        icon_name = "emblem-pardus-symbolic",
        css_classes=["suggested-action"])

        btn.connect ("clicked", self.on_btn_merhaba_clicked)

        box.append(label)
        box.append(btn)

        self.set_child(box)


    #CALLBACK FONKSİYONU
    def on_btn_merhaba_clicked(self, btn):
        print("butona basıldı")

        


      
