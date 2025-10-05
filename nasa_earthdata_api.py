"""
Script para conectarse a NASA Earthdata y obtener datos reales
Requiere autenticación con NASA Earthdata
"""

import requests
from requests.auth import HTTPBasicAuth
import netCDF4 as nc
import numpy as np
from datetime import datetime, timedelta
import os


class EarthdataAPI:
    """
    Cliente para NASA Earthdata
    Documentación: https://urs.earthdata.nasa.gov/
    """
    
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
        self.auth = HTTPBasicAuth(username, password)
        self.session = requests.Session()
        self.session.auth = self.auth
        
        # URLs base
        self.cmr_url = "https://cmr.earthdata.nasa.gov/search"
        self.opendap_url = "https://opendap.earthdata.nasa.gov"
    
    def search_granules(self, short_name: str, start_date: str, end_date: str,
                       bbox: tuple) -> list:
        """
        Busca granules (archivos de datos) en CMR
        
        Args:
            short_name: Nombre corto del dataset (ej: 'OMNO2')
            start_date: Fecha inicio (YYYY-MM-DD)
            end_date: Fecha fin (YYYY-MM-DD)
            bbox: Bounding box (west, south, east, north)
        """
        params = {
            'short_name': short_name,
            'temporal': f'{start_date}T00:00:00Z,{end_date}T23:59:59Z',
            'bounding_box': ','.join(map(str, bbox)),
            'page_size': 100,
            'sort_key': '-start_date'
        }
        
        response = self.session.get(
            f'{self.cmr_url}/granules.json',
            params=params
        )
        
        if response.status_code == 200:
            data = response.json()
            return data.get('feed', {}).get('entry', [])
        else:
            print(f"Error searching granules: {response.status_code}")
            return []
    
    def download_granule(self, granule_url: str, output_path: str):
        """
        Descarga un granule
        """
        response = self.session.get(granule_url, stream=True)
        
        if response.status_code == 200:
            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            return True
        else:
            print(f"Error downloading: {response.status_code}")
            return False
    
    def get_no2_data(self, lat: float, lon: float, date: str) -> dict:
        """
        Obtiene datos de NO2 para ubicación y fecha específica
        Dataset: OMI/Aura Nitrogen Dioxide (NO2) Total Column L2
        """
        # Crear bounding box alrededor del punto
        buffer = 0.5  # grados
        bbox = (lon - buffer, lat - buffer, lon + buffer, lat + buffer)
        
        # Buscar datos
        granules = self.search_granules(
            short_name='OMNO2',
            start_date=date,
            end_date=date,
            bbox=bbox
        )
        
        if not granules:
            print(f"No NO2 data found for {date}")
            return None
        
        # Procesar primer granule disponible
        print(f"Found {len(granules)} granules for NO2")
        
        return {
            'parameter': 'NO2',
            'date': date,
            'granules_found': len(granules),
            'latest_granule': granules[0].get('title', 'N/A') if granules else None
        }


def example_usage():
    """
    Ejemplo de uso con credenciales de NASA Earthdata
    """
    # Necesitas crear una cuenta en: https://urs.earthdata.nasa.gov/
    USERNAME = "your_earthdata_username"
    PASSWORD = "your_earthdata_password"
    
    # Coordenadas San Diego-Tijuana
    LAT = 32.5778
    LON = -117.0419
    
    # Fecha
    date = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
    
    # Inicializar API
    api = EarthdataAPI(USERNAME, PASSWORD)
    
    # Obtener datos de NO2
    no2_data = api.get_no2_data(LAT, LON, date)
    print(no2_data)


if __name__ == "__main__":
    print("NASA Earthdata API Client")
    print("=" * 60)
    print("Para usar este script necesitas:")
    print("1. Crear cuenta en: https://urs.earthdata.nasa.gov/")
    print("2. Instalar: pip install netCDF4 h5py")
    print("3. Configurar tus credenciales")
    print("=" * 60)