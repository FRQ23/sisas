"""
Configuración para la extracción de datos de calidad del aire de la NASA
Región: San Diego - Tijuana (posición intermedia)
"""

# Coordenadas de la posición intermedia entre San Diego y Tijuana
LOCATION = {
    'name': 'San Diego - Tijuana Border Region',
    'latitude': 32.5778,  # Latitud intermedia
    'longitude': -117.0419,  # Longitud intermedia
    'san_diego': {'lat': 32.7157, 'lon': -117.1611},
    'tijuana': {'lat': 32.5149, 'lon': -117.0382}
}

# Parámetros de calidad del aire a obtener
AIR_QUALITY_PARAMETERS = {
    'NO2': {
        'name': 'Nitrogen Dioxide',
        'source': 'OMI/Aura',  # Ozone Monitoring Instrument
        'api_endpoint': 'OMNO2d',
        'variable': 'ColumnAmountNO2TropCloudScreened'
    },
    'HCHO': {
        'name': 'Formaldehyde',
        'source': 'OMI/Aura',
        'api_endpoint': 'OMHCHO',
        'variable': 'ColumnAmountHCHO'
    },
    'AI': {
        'name': 'Aerosol Index',
        'source': 'OMI/Aura',
        'api_endpoint': 'OMAERUVd',
        'variable': 'AerosolIndexUV'
    },
    'PM': {
        'name': 'Particulate Matter',
        'source': 'MERRA-2',  # Modern-Era Retrospective analysis
        'api_endpoint': 'M2T1NXAER',
        'variables': ['PM25_RH35_GCC', 'PM25_RH35_GOCART']
    },
    'O3': {
        'name': 'Ozone',
        'source': 'OMI/Aura',
        'api_endpoint': 'OMO3e',
        'variable': 'ColumnAmountO3'
    }
}

# APIs disponibles de la NASA
NASA_APIS = {
    'earthdata': 'https://earthdata.nasa.gov',
    'giovanni': 'https://giovanni.gsfc.nasa.gov/giovanni',
    'power': 'https://power.larc.nasa.gov/api',
    'cmr': 'https://cmr.earthdata.nasa.gov/search'
}

# Tu token de API de la NASA (necesitas registrarte en https://api.nasa.gov)
NASA_API_KEY = 'YOUR_NASA_API_KEY_HERE'  # Reemplaza con tu API key