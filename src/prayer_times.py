import math
from datetime import datetime, timedelta


class PrayerTimesCalculator:
    """Calculate Islamic prayer times using astronomical calculations."""
    
    CALCULATION_METHODS = {
        'MWL': {'fajr': 18, 'isha': 17},  # Muslim World League
        'ISNA': {'fajr': 15, 'isha': 15},  # Islamic Society of North America
        'Egypt': {'fajr': 19.5, 'isha': 17.5},  # Egyptian General Authority
        'Makkah': {'fajr': 18.5, 'isha': 90},  # Umm al-Qura, Makkah
        'Karachi': {'fajr': 18, 'isha': 18},  # University of Islamic Sciences, Karachi
        'Tehran': {'fajr': 17.7, 'isha': 14},  # Institute of Geophysics, Tehran
        'Jafari': {'fajr': 16, 'isha': 14},  # Shia Ithna Ashari, Jafari
    }
    
    def __init__(self, settings):
        self.settings = settings
    
    def get_prayer_times(self):
        """Get prayer times for today."""
        lat = self.settings.get_double('latitude')
        lon = self.settings.get_double('longitude')
        method = self.settings.get_string('calculation-method')
        
        return self.calculate_prayer_times(lat, lon, method)
    
    def calculate_prayer_times(self, latitude, longitude, method='MWL'):
        """Calculate prayer times for a given location and date."""
        date = datetime.now()
        
        # Get calculation parameters
        params = self.CALCULATION_METHODS.get(method, self.CALCULATION_METHODS['MWL'])
        
        # Calculate times
        times = {}
        
        # Dhuhr (solar noon)
        times['dhuhr'] = self.calculate_solar_noon(date, longitude)
        
        # Fajr (dawn)
        times['fajr'] = self.calculate_time_for_angle(
            date, latitude, longitude, params['fajr'], 'dawn'
        )
        
        # Sunrise
        times['sunrise'] = self.calculate_time_for_angle(
            date, latitude, longitude, 0.833, 'dawn'
        )
        
        # Asr (afternoon)
        times['asr'] = self.calculate_asr(date, latitude, longitude)
        
        # Maghrib (sunset)
        times['maghrib'] = self.calculate_time_for_angle(
            date, latitude, longitude, 0.833, 'dusk'
        )
        
        # Isha (night)
        if params['isha'] > 18:  # Fixed time after Maghrib (Makkah method)
            maghrib_dt = datetime.combine(date.date(), times['maghrib'])
            isha_dt = maghrib_dt + timedelta(minutes=params['isha'])
            times['isha'] = isha_dt.time()
        else:
            times['isha'] = self.calculate_time_for_angle(
                date, latitude, longitude, params['isha'], 'dusk'
            )
        
        return times
    
    def calculate_solar_noon(self, date, longitude):
        """Calculate solar noon time."""
        julian_day = self.get_julian_day(date)
        transit = julian_day + (12 - longitude / 15) / 24
        
        hours = (transit % 1) * 24
        minutes = (hours % 1) * 60
        
        return datetime(date.year, date.month, date.day, int(hours), int(minutes)).time()
    
    def calculate_time_for_angle(self, date, latitude, longitude, angle, direction):
        """Calculate prayer time for a given sun angle."""
        julian_day = self.get_julian_day(date)
        
        # Solar declination
        n = julian_day - 2451545.0
        L = (280.460 + 0.9856474 * n) % 360
        g = (357.528 + 0.9856003 * n) % 360
        lambda_sun = L + 1.915 * math.sin(math.radians(g)) + 0.020 * math.sin(math.radians(2 * g))
        epsilon = 23.439 - 0.0000004 * n
        declination = math.degrees(math.asin(math.sin(math.radians(epsilon)) * math.sin(math.radians(lambda_sun))))
        
        # Hour angle
        lat_rad = math.radians(latitude)
        dec_rad = math.radians(declination)
        
        cos_h = (math.sin(math.radians(-angle)) - math.sin(lat_rad) * math.sin(dec_rad)) / (math.cos(lat_rad) * math.cos(dec_rad))
        
        if cos_h > 1 or cos_h < -1:
            # Prayer time doesn't exist (polar regions)
            return datetime(date.year, date.month, date.day, 0, 0).time()
        
        hour_angle = math.degrees(math.acos(cos_h))
        
        # Calculate time
        solar_noon = self.calculate_solar_noon(date, longitude)
        noon_dt = datetime.combine(date.date(), solar_noon)
        
        if direction == 'dawn':
            time_diff = hour_angle / 15  # Convert to hours
            result_dt = noon_dt - timedelta(hours=time_diff)
        else:  # dusk
            time_diff = hour_angle / 15
            result_dt = noon_dt + timedelta(hours=time_diff)
        
        return result_dt.time()
    
    def calculate_asr(self, date, latitude, longitude):
        """Calculate Asr prayer time (Shafi method: shadow = object length + noon shadow)."""
        julian_day = self.get_julian_day(date)
        
        # Solar declination
        n = julian_day - 2451545.0
        L = (280.460 + 0.9856474 * n) % 360
        g = (357.528 + 0.9856003 * n) % 360
        lambda_sun = L + 1.915 * math.sin(math.radians(g)) + 0.020 * math.sin(math.radians(2 * g))
        epsilon = 23.439 - 0.0000004 * n
        declination = math.degrees(math.asin(math.sin(math.radians(epsilon)) * math.sin(math.radians(lambda_sun))))
        
        # Calculate Asr angle (shadow factor = 1)
        lat_rad = math.radians(latitude)
        dec_rad = math.radians(declination)
        
        # Asr angle
        shadow_factor = 1
        cot_alpha = shadow_factor + math.tan(abs(lat_rad - dec_rad))
        alpha = math.degrees(math.atan(1 / cot_alpha))
        
        cos_h = (math.sin(math.radians(90 - alpha)) - math.sin(lat_rad) * math.sin(dec_rad)) / (math.cos(lat_rad) * math.cos(dec_rad))
        
        if cos_h > 1 or cos_h < -1:
            return datetime(date.year, date.month, date.day, 15, 0).time()
        
        hour_angle = math.degrees(math.acos(cos_h))
        
        solar_noon = self.calculate_solar_noon(date, longitude)
        noon_dt = datetime.combine(date.date(), solar_noon)
        
        time_diff = hour_angle / 15
        result_dt = noon_dt + timedelta(hours=time_diff)
        
        return result_dt.time()
    
    def get_julian_day(self, date):
        """Convert date to Julian day."""
        a = (14 - date.month) // 12
        y = date.year + 4800 - a
        m = date.month + 12 * a - 3
        
        jdn = date.day + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045
        
        # Add time component
        hour = date.hour + date.minute / 60 + date.second / 3600
        julian_day = jdn + (hour - 12) / 24
        
        return julian_day
