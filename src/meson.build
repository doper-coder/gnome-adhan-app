pkgdatadir = join_paths(get_option('prefix'), get_option('datadir'), meson.project_name())
moduledir = join_paths(pkgdatadir, 'gnome_adhan_app')

python = import('python')

conf = configuration_data()
conf.set('PYTHON', py_installation.full_path())
conf.set('VERSION', meson.project_version())
conf.set('localedir', join_paths(get_option('prefix'), get_option('localedir')))
conf.set('pkgdatadir', pkgdatadir)
conf.set('APPLICATION_ID', APPLICATION_ID)
conf.set('PROFILE', PROFILE)

configure_file(
  input: 'gnome-adhan-app.in',
  output: 'gnome-adhan-app',
  configuration: conf,
  install: true,
  install_dir: get_option('bindir'),
  install_mode: 'r-xr-xr-x'
)

gnome_adhan_app_sources = [
  '__init__.py',
  'main.py',
  'window.py',
  'prayer_times.py',
  'preferences.py',
]

install_data(gnome_adhan_app_sources, install_dir: moduledir)
