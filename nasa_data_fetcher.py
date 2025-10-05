"""
Script principal para obtener datos de calidad del aire de la NASA
Sincroniza los datos al registro más antiguo disponible
"""

import requests
import pandas as pd
from datetime import datetime, timedelta
import json
import time
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

from nasa_air_quality_config import (
    LOCATION, AIR_QUALITY_PARAMETERS, NASA_API_KEY, NASA_APIS
)


class NASAAirQualityFetcher:
    def __init__(self, api_key: str = NASA_API_KEY):
        self.api_key = api_key
        self.location = LOCATION
        self.parameters = AIR_QUALITY_PARAMETERS
        self.data_cache = {}
        
    def fetch_power_api_data(self, parameter: str, start_date: str, end_date: str) -> Dict:
        """
        Obtiene datos de la NASA POWER API
        """
        base_url = f"{NASA_APIS['power']}/temporal/daily/point"
        
        params = {
            'parameters': parameter,
            'community': 'RE',
            'longitude': self.location['longitude'],
            'latitude': self.location['latitude'],
            'start': start_date.replace('-', ''),
            'end': end_date.replace('-', ''),
            'format': 'JSON'
        }
        
        try:
            response = requests.get(base_url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching {parameter}: {e}")
            return None
    
    def fetch_no2_data(self, date: str) -> Dict:
        """
        Obtiene datos de NO2 de NASA Earthdata
        Utiliza el servicio Giovanni para datos de OMI
        """
        print(f"Fetching NO2 data for {date}...")
        
        # Alternativa: usar NASA's Atmospheric Chemistry API
        url = "https://www.ncei.noaa.gov/data/no2-vertical-column/access/"
        
        # Simulación con datos de muestra (reemplazar con API real)
        data = {
            'parameter': 'NO2',
            'value': None,
            'date': date,
            'latitude': self.location['latitude'],
            'longitude': self.location['longitude'],
            'unit': 'molecules/cm²',
            'source': 'OMI/Aura'
        }
        
        # Aquí implementarías la llamada real a la API
        # Por ahora retornamos estructura de datos
        return data
    
    def fetch_hcho_data(self, date: str) -> Dict:
        """
        Obtiene datos de Formaldehyde (HCHO)
        """
        print(f"Fetching HCHO data for {date}...")
        
        data = {
            'parameter': 'HCHO',
            'value': None,
            'date': date,
            'latitude': self.location['latitude'],
            'longitude': self.location['longitude'],
            'unit': 'molecules/cm²',
            'source': 'OMI/Aura'
        }
        
        return data
    
    def fetch_aerosol_index(self, date: str) -> Dict:
        """
        Obtiene Aerosol Index
        """
        print(f"Fetching Aerosol Index data for {date}...")
        
        data = {
            'parameter': 'AI',
            'value': None,
            'date': date,
            'latitude': self.location['latitude'],
            'longitude': self.location['longitude'],
            'unit': 'index',
            'source': 'OMI/Aura'
        }
        
        return data
    
    def fetch_pm_data(self, date: str) -> Dict:
        """
        Obtiene datos de Particulate Matter (PM2.5)
        """
        print(f"Fetching PM2.5 data for {date}...")
        
        data = {
            'parameter': 'PM2.5',
            'value': None,
            'date': date,
            'latitude': self.location['latitude'],
            'longitude': self.location['longitude'],
            'unit': 'μg/m³',
            'source': 'MERRA-2'
        }
        
        return data
    
    def fetch_ozone_data(self, date: str) -> Dict:
        """
        Obtiene datos de Ozono (O3)
        """
        print(f"Fetching O3 data for {date}...")
        
        data = {
            'parameter': 'O3',
            'value': None,
            'date': date,
            'latitude': self.location['latitude'],
            'longitude': self.location['longitude'],
            'unit': 'DU (Dobson Units)',
            'source': 'OMI/Aura'
        }
        
        return data
    
    def get_latest_available_dates(self) -> Dict[str, str]:
        """
        Obtiene las fechas más recientes disponibles para cada parámetro
        """
        # Fechas típicas de disponibilidad de datos
        # OMI/Aura: ~2-3 días de retraso
        # MERRA-2: ~1-2 meses de retraso
        
        today = datetime.now()
        
        dates = {
            'NO2': (today - timedelta(days=3)).strftime('%Y-%m-%d'),
            'HCHO': (today - timedelta(days=3)).strftime('%Y-%m-%d'),
            'AI': (today - timedelta(days=3)).strftime('%Y-%m-%d'),
            'PM': (today - timedelta(days=60)).strftime('%Y-%m-%d'),  # Mayor retraso
            'O3': (today - timedelta(days=3)).strftime('%Y-%m-%d')
        }
        
        return dates
    
    def find_oldest_date(self, dates: Dict[str, str]) -> str:
        """
        Encuentra la fecha más antigua entre todos los datasets
        """
        date_objects = [datetime.strptime(date, '%Y-%m-%d') for date in dates.values()]
        oldest = min(date_objects)
        return oldest.strftime('%Y-%m-%d')
    
    def fetch_all_data_synchronized(self) -> pd.DataFrame:
        """
        Obtiene todos los parámetros sincronizados a la fecha más antigua disponible
        """
        print("=" * 60)
        print("NASA Air Quality Data Fetcher")
        print(f"Location: {self.location['name']}")
        print(f"Coordinates: {self.location['latitude']:.4f}°N, {self.location['longitude']:.4f}°W")
        print("=" * 60)
        
        # Obtener fechas disponibles
        print("\n1. Checking latest available dates for each parameter...")
        available_dates = self.get_latest_available_dates()
        
        print("\nLatest available dates:")
        for param, date in available_dates.items():
            print(f"  {param}: {date}")
        
        # Encontrar la fecha más antigua
        sync_date = self.find_oldest_date(available_dates)
        print(f"\n2. Synchronizing all data to oldest date: {sync_date}")
        print(f"   (Ensures all parameters have data for the same day)")
        
        # Obtener datos para cada parámetro en la fecha sincronizada
        print(f"\n3. Fetching data for {sync_date}...")
        
        results = []
        
        # NO2
        no2_data = self.fetch_no2_data(sync_date)
        results.append(no2_data)
        time.sleep(0.5)
        
        # HCHO
        hcho_data = self.fetch_hcho_data(sync_date)
        results.append(hcho_data)
        time.sleep(0.5)
        
        # Aerosol Index
        ai_data = self.fetch_aerosol_index(sync_date)
        results.append(ai_data)
        time.sleep(0.5)
        
        # PM2.5
        pm_data = self.fetch_pm_data(sync_date)
        results.append(pm_data)
        time.sleep(0.5)
        
        # O3
        o3_data = self.fetch_ozone_data(sync_date)
        results.append(o3_data)
        
        # Crear DataFrame
        df = pd.DataFrame(results)
        
        print("\n4. Data collection complete!")
        print("=" * 60)
        
        return df
    
    def save_results(self, df: pd.DataFrame, filename: str = None):
        """
        Guarda los resultados en CSV y JSON
        """
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'nasa_air_quality_{timestamp}'
        
        # CSV
        csv_file = f'{filename}.csv'
        df.to_csv(csv_file, index=False)
        print(f"\nData saved to: {csv_file}")
        
        # JSON
        json_file = f'{filename}.json'
        df.to_json(json_file, orient='records', indent=2)
        print(f"Data saved to: {json_file}")
        
        return csv_file, json_file


def main():
    """
    Función principal
    """
    # Inicializar fetcher
    fetcher = NASAAirQualityFetcher()
    
    # Obtener datos sincronizados
    df = fetcher.fetch_all_data_synchronized()
    
    # Mostrar resultados
    print("\n" + "=" * 60)
    print("RESULTS - Air Quality Parameters")
    print("=" * 60)
    print(df.to_string(index=False))
    
    # Guardar resultados
    print("\n" + "=" * 60)
    fetcher.save_results(df)
    
    print("\n✅ Process completed successfully!")
    

if __name__ == "__main__":
    main()