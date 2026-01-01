# GNOME Adhan App

A beautiful GNOME application for Islamic prayer times with desktop notifications.

## Features

- 📍 Location-based prayer time calculation
- 🔔 Desktop notifications for prayer times
- 🌙 Multiple calculation methods (MWL, ISNA, Egypt, Makkah, Karachi, Tehran, Jafari)
- 🎨 Native GNOME interface with libadwaita
- ⚙️ Customizable notification settings

## Requirements

- Python 3.10+
- GTK 4.10+
- libadwaita 1.4+
- Meson build system

## Installation

### Arch Linux

First, install the dependencies:

```bash
sudo pacman -S gtk4 libadwaita python python-gobject meson ninja
```

### Build and Install

```bash
meson setup builddir
meson compile -C builddir
sudo meson install -C builddir
```

### Development Build

For development with a local installation:

```bash
meson setup builddir --prefix=$HOME/.local
meson compile -C builddir
meson install -C builddir
```

## Usage

After installation, you can launch the app from your application menu or run:

```bash
gnome-adhan-app
```

### Configuration

1. Open Preferences (hamburger menu → Preferences)
2. Set your location (latitude and longitude)
3. Choose your preferred calculation method
4. Configure notification settings

## Getting Your Location

You can find your coordinates using:
- Online tools like latlong.net
- GNOME Maps (right-click on your location)
- GeoClue (automatic location detection)

## Prayer Time Calculation Methods

- **MWL**: Muslim World League
- **ISNA**: Islamic Society of North America
- **Egypt**: Egyptian General Authority of Survey
- **Makkah**: Umm al-Qura University, Makkah
- **Karachi**: University of Islamic Sciences, Karachi
- **Tehran**: Institute of Geophysics, University of Tehran
- **Jafari**: Shia Ithna Ashari (Jafari)

## License

GPL-3.0-or-later

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
