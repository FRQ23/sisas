"""
Script para obtener datos usando NASA Giovanni
Giovanni es una interfaz web para datos atmosféricos
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime, timedelta
import json


class GiovanniAPI:
    """
    Cliente para NASA Giovanni
    https://giovanni.gsfc.nasa.gov/giovanni/
    """
    
    def __init__(self):
        self.base_url = "https://giovanni.gsfc.nasa.gov/giovanni"
        self.session = requests.Session()
    
    def get_omi_no2(self, lat: float, lon: float, start_date: str, end_date: str):
        """
        Obtiene datos de NO2 de OMI
        """
        # Parámetros para Giovanni
        params = {
            'service': 'TmAvMp',  # Time Averaged Map
            'starttime': start_date,
            'endtime': end_date,
            'bbox': f'{lon-1},{lat-1},{lon+1},{lat+1}',
            'data': 'OMNO2d_003_ColumnAmountNO2TropCloudScreened',
            'portal': 'GIOVANNI',
            'format': 'json'
        }
        
        # Nota: Giovanni requiere interacción más compleja
        # Este es un ejemplo simplificado
        print(f"Requesting NO2 data from Giovanni...")
        print(f"Params: {json.dumps(params, indent=2)}")
        
        return {
            'parameter': 'NO2',
            'source': 'Giovanni/OMI',
            'date_range': f'{start_date} to {end_date}',
            'location': f'{lat}, {lon}'
        }
    
    def get_omi_hcho(self, lat: float, lon: float, start_date: str, end_date: str):
        """
        Obtiene datos de HCHO de OMI
        """
        params = {
            'service': 'TmAvMp',
            'starttime': start_date,
            'endtime': end_date,
            'bbox': f'{lon-1},{lat-1},{lon+1},{lat+1}',
            'data': 'OMHCHOD_003_ColumnAmountHCHO',
            'portal': 'GIOVANNI',
            'format': 'json'
        }
        
        print(f"Requesting HCHO data from Giovanni...")
        
        return {
            'parameter': 'HCHO',
            'source': 'Giovanni/OMI',
            'date_range': f'{start_date} to {end_date}',
            'location': f'{lat}, {lon}'
        }


def main():
    giovanni = GiovanniAPI()
    
    # Coordenadas
    lat = 32.5778
    lon = -117.0419
    
    # Fechas
    end_date = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
    start_date = end_date  # Mismo día
    
    # Obtener datos
    no2 = giovanni.get_omi_no2(lat, lon, start_date, end_date)
    hcho = giovanni.get_omi_hcho(lat, lon, start_date, end_date)
    
    print(json.dumps([no2, hcho], indent=2))


if __name__ == "__main__":
    main()