import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw, Gio, GLib
from datetime import datetime
from .prayer_times import PrayerTimesCalculator


class AdhanWindow(Adw.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        self.settings = Gio.Settings.new('com.github.gnome_adhan_app')
        self.prayer_calculator = PrayerTimesCalculator(self.settings)
        
        # Set up window
        self.set_default_size(
            self.settings.get_int('window-width'),
            self.settings.get_int('window-height')
        )
        
        if self.settings.get_boolean('window-maximized'):
            self.maximize()
        
        self.connect('close-request', self.on_close_request)
        
        # Create UI
        self.setup_ui()
        
        # Update prayer times
        self.update_prayer_times()
        
        # Schedule periodic updates
        GLib.timeout_add_seconds(60, self.update_prayer_times)
        
        # Check for notifications
        if self.settings.get_boolean('notifications-enabled'):
            GLib.timeout_add_seconds(60, self.check_notifications)
    
    def setup_ui(self):
        # Header bar
        header = Adw.HeaderBar()
        
        # Menu button
        menu_button = Gtk.MenuButton()
        menu_button.set_icon_name('open-menu-symbolic')
        menu = Gio.Menu()
        menu.append('Preferences', 'app.preferences')
        menu.append('About', 'app.about')
        menu_button.set_menu_model(menu)
        header.pack_end(menu_button)
        
        # Main content
        self.main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
        # Toolbar view
        toolbar_view = Adw.ToolbarView()
        toolbar_view.add_top_bar(header)
        toolbar_view.set_content(self.main_box)
        
        self.set_content(toolbar_view)
        
        # Title
        title_label = Gtk.Label()
        title_label.set_markup('<span size="xx-large" weight="bold">Prayer Times</span>')
        title_label.set_margin_top(20)
        title_label.set_margin_bottom(20)
        self.main_box.append(title_label)
        
        # Current time
        self.time_label = Gtk.Label()
        self.time_label.set_margin_bottom(30)
        self.main_box.append(self.time_label)
        self.update_current_time()
        GLib.timeout_add_seconds(1, self.update_current_time)
        
        # Prayer times list
        self.prayer_list = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        self.prayer_list.set_margin_start(40)
        self.prayer_list.set_margin_end(40)
        self.prayer_list.set_margin_bottom(20)
        self.prayer_list.set_halign(Gtk.Align.CENTER)
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_child(self.prayer_list)
        scrolled.set_vexpand(True)
        self.main_box.append(scrolled)
    
    def update_current_time(self):
        now = datetime.now()
        time_str = now.strftime('%H:%M:%S')
        date_str = now.strftime('%A, %B %d, %Y')
        self.time_label.set_markup(f'<span size="large">{time_str}</span>\n{date_str}')
        return True
    
    def update_prayer_times(self):
        times = self.prayer_calculator.get_prayer_times()
        
        # Clear existing prayer items
        while child := self.prayer_list.get_first_child():
            self.prayer_list.remove(child)
        
        # Add prayer time rows
        prayers = [
            ('Fajr', times['fajr']),
            ('Sunrise', times['sunrise']),
            ('Dhuhr', times['dhuhr']),
            ('Asr', times['asr']),
            ('Maghrib', times['maghrib']),
            ('Isha', times['isha']),
        ]
        
        current_time = datetime.now().time()
        
        for name, time in prayers:
            row = self.create_prayer_row(name, time, current_time)
            self.prayer_list.append(row)
        
        return True
    
    def create_prayer_row(self, name, time, current_time):
        box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=20)
        box.set_size_request(400, -1)
        
        # Prayer name
        name_label = Gtk.Label(label=name)
        name_label.set_xalign(0)
        name_label.set_hexpand(True)
        name_label.add_css_class('title-3')
        
        # Prayer time
        time_str = time.strftime('%H:%M')
        time_label = Gtk.Label(label=time_str)
        time_label.add_css_class('title-3')
        
        # Highlight if this is the next prayer
        if time.hour > current_time.hour or (time.hour == current_time.hour and time.minute > current_time.minute):
            box.add_css_class('card')
            box.set_margin_start(0)
            box.set_margin_end(0)
            box.set_margin_top(5)
            box.set_margin_bottom(5)
            name_label.add_css_class('accent')
            time_label.add_css_class('accent')
        
        box.append(name_label)
        box.append(time_label)
        
        return box
    
    def check_notifications(self):
        if not self.settings.get_boolean('notifications-enabled'):
            return True
        
        times = self.prayer_calculator.get_prayer_times()
        now = datetime.now()
        current_time = now.time()
        minutes_before = self.settings.get_int('notification-minutes-before')
        
        prayers = [
            ('Fajr', times['fajr']),
            ('Dhuhr', times['dhuhr']),
            ('Asr', times['asr']),
            ('Maghrib', times['maghrib']),
            ('Isha', times['isha']),
        ]
        
        for name, time in prayers:
            # Calculate time difference in minutes
            time_diff = (time.hour * 60 + time.minute) - (current_time.hour * 60 + current_time.minute)
            
            if 0 <= time_diff <= minutes_before:
                self.send_notification(name, time)
        
        return True
    
    def send_notification(self, prayer_name, prayer_time):
        notification = Gio.Notification.new(f'Time for {prayer_name}')
        notification.set_body(f'{prayer_name} prayer time is at {prayer_time.strftime("%H:%M")}')
        notification.set_priority(Gio.NotificationPriority.HIGH)
        
        app = self.get_application()
        app.send_notification(None, notification)
    
    def on_close_request(self, window):
        # Save window state
        self.settings.set_int('window-width', self.get_width())
        self.settings.set_int('window-height', self.get_height())
        self.settings.set_boolean('window-maximized', self.is_maximized())
        return False
