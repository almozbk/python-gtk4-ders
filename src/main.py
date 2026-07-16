
#!/usr/bin/env python3

# Load Gtk

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk
from MainWindow import MainWindow
# When the application is launched…
def on_activate(app):
    # …yeni pencere
    win = MainWindow(app)
    #ekranda göster
    win.present()
# Create a new application
app = Gtk.Application(application_id='com.example.GtkApplication')
app.connect('activate', on_activate)

# Run the application
app.run(None)