import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw, Gio


class PreferencesWindow(Adw.PreferencesWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        self.settings = Gio.Settings.new('com.github.gnome_adhan_app')
        
        self.set_default_size(600, 500)
        
        # Location page
        location_page = Adw.PreferencesPage()
        location_page.set_title('Location')
        location_page.set_icon_name('mark-location-symbolic')
        
        location_group = Adw.PreferencesGroup()
        location_group.set_title('Location Settings')
        location_group.set_description('Set your location for accurate prayer times')
        
        # Latitude
        latitude_row = Adw.SpinRow()
        latitude_row.set_title('Latitude')
        latitude_row.set_subtitle('Your location latitude (-90 to 90)')
        adjustment = Gtk.Adjustment(
            value=self.settings.get_double('latitude'),
            lower=-90,
            upper=90,
            step_increment=0.1,
            page_increment=1
        )
        latitude_row.set_adjustment(adjustment)
        latitude_row.set_digits(4)
        latitude_row.connect('changed', self.on_latitude_changed)
        
        # Longitude
        longitude_row = Adw.SpinRow()
        longitude_row.set_title('Longitude')
        longitude_row.set_subtitle('Your location longitude (-180 to 180)')
        adjustment = Gtk.Adjustment(
            value=self.settings.get_double('longitude'),
            lower=-180,
            upper=180,
            step_increment=0.1,
            page_increment=1
        )
        longitude_row.set_adjustment(adjustment)
        longitude_row.set_digits(4)
        longitude_row.connect('changed', self.on_longitude_changed)
        
        location_group.add(latitude_row)
        location_group.add(longitude_row)
        location_page.add(location_group)
        
        # Calculation method page
        calc_page = Adw.PreferencesPage()
        calc_page.set_title('Calculation')
        calc_page.set_icon_name('preferences-system-symbolic')
        
        calc_group = Adw.PreferencesGroup()
        calc_group.set_title('Calculation Method')
        calc_group.set_description('Choose the method for calculating prayer times')
        
        # Method selection
        method_row = Adw.ComboRow()
        method_row.set_title('Calculation Method')
        
        methods = Gtk.StringList()
        method_names = ['MWL', 'ISNA', 'Egypt', 'Makkah', 'Karachi', 'Tehran', 'Jafari']
        for method in method_names:
            methods.append(method)
        
        method_row.set_model(methods)
        
        current_method = self.settings.get_string('calculation-method')
        try:
            method_row.set_selected(method_names.index(current_method))
        except ValueError:
            method_row.set_selected(0)
        
        method_row.connect('notify::selected', self.on_method_changed)
        
        calc_group.add(method_row)
        calc_page.add(calc_group)
        
        # Notifications page
        notif_page = Adw.PreferencesPage()
        notif_page.set_title('Notifications')
        notif_page.set_icon_name('preferences-system-notifications-symbolic')
        
        notif_group = Adw.PreferencesGroup()
        notif_group.set_title('Notification Settings')
        
        # Enable notifications
        notif_switch = Adw.SwitchRow()
        notif_switch.set_title('Enable Notifications')
        notif_switch.set_subtitle('Show notifications for prayer times')
        notif_switch.set_active(self.settings.get_boolean('notifications-enabled'))
        notif_switch.connect('notify::active', self.on_notifications_toggled)
        
        # Minutes before
        minutes_row = Adw.SpinRow()
        minutes_row.set_title('Notification Time')
        minutes_row.set_subtitle('Minutes before prayer time')
        adjustment = Gtk.Adjustment(
            value=self.settings.get_int('notification-minutes-before'),
            lower=0,
            upper=30,
            step_increment=1,
            page_increment=5
        )
        minutes_row.set_adjustment(adjustment)
        minutes_row.connect('changed', self.on_minutes_changed)
        
        notif_group.add(notif_switch)
        notif_group.add(minutes_row)
        notif_page.add(notif_group)
        
        # Add pages
        self.add(location_page)
        self.add(calc_page)
        self.add(notif_page)
    
    def on_latitude_changed(self, spin_row):
        self.settings.set_double('latitude', spin_row.get_value())
    
    def on_longitude_changed(self, spin_row):
        self.settings.set_double('longitude', spin_row.get_value())
    
    def on_method_changed(self, combo_row, param):
        method_names = ['MWL', 'ISNA', 'Egypt', 'Makkah', 'Karachi', 'Tehran', 'Jafari']
        selected = combo_row.get_selected()
        self.settings.set_string('calculation-method', method_names[selected])
    
    def on_notifications_toggled(self, switch, param):
        self.settings.set_boolean('notifications-enabled', switch.get_active())
    
    def on_minutes_changed(self, spin_row):
        self.settings.set_int('notification-minutes-before', int(spin_row.get_value()))
