import sys
import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Gio, Adw, GLib
from .window import AdhanWindow


class AdhanApplication(Adw.Application):
    def __init__(self, version, application_id, profile):
        super().__init__(
            application_id=application_id,
            flags=Gio.ApplicationFlags.DEFAULT_FLAGS
        )
        self.version = version
        self.profile = profile
        
        self.create_action('quit', lambda *_: self.quit(), ['<primary>q'])
        self.create_action('about', self.on_about_action)
        self.create_action('preferences', self.on_preferences_action)

    def do_activate(self):
        win = self.props.active_window
        if not win:
            win = AdhanWindow(application=self)
        win.present()

    def on_about_action(self, action, param):
        about = Adw.AboutWindow(
            transient_for=self.props.active_window,
            application_name='Adhan',
            application_icon='com.github.gnome_adhan_app',
            developer_name='Your Name',
            version=self.version,
            developers=['Your Name'],
            copyright='© 2025 Your Name',
            license_type=Gtk.License.GPL_3_0,
        )
        about.present()

    def on_preferences_action(self, action, param):
        from .preferences import PreferencesWindow
        prefs = PreferencesWindow(transient_for=self.props.active_window)
        prefs.present()

    def create_action(self, name, callback, shortcuts=None):
        action = Gio.SimpleAction.new(name, None)
        action.connect('activate', callback)
        self.add_action(action)
        if shortcuts:
            self.set_accels_for_action(f'app.{name}', shortcuts)


def main(version, application_id, profile):
    app = AdhanApplication(version, application_id, profile)
    return app.run(sys.argv)
