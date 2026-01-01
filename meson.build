project('gnome-adhan-app',
  version: '0.1.0',
  meson_version: '>= 0.59.0',
)

python = import('python')
i18n = import('i18n')
gnome = import('gnome')

py_installation = python.find_installation('python3')

# Project information
PROJECT_URL = 'https://github.com/yourusername/gnome-adhan-app'
BUGTRACKER_URL = 'https://github.com/yourusername/gnome-adhan-app/issues'

APPLICATION_ID = 'com.github.gnome_adhan_app'
PACKAGE_URL = PROJECT_URL
PREFIX = get_option('prefix')
PROFILE = get_option('profile')

PKGDATA_DIR = join_paths(PREFIX, get_option('datadir'), meson.project_name())
MODULE_DIR = join_paths(PKGDATA_DIR, 'gnome_adhan_app')

# Dependencies
dependency('gtk4', version: '>= 4.10.0')
dependency('libadwaita-1', version: '>= 1.4.0')

subdir('data')
subdir('src')
subdir('po')

gnome.post_install(
  gtk_update_icon_cache: true,
  update_desktop_database: true,
)
