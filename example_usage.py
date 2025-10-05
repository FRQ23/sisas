"""
Ejemplo completo de uso del sistema
"""

from nasa_data_fetcher import NASAAirQualityFetcher
from datetime import datetime
import json


def main():
    print("🌍 NASA Air Quality Data Fetcher")
    print("📍 Location: San Diego - Tijuana Border")
    print("=" * 70)
    
    # Inicializar el fetcher
    fetcher = NASAAirQualityFetcher()
    
    # Obtener datos sincronizados
    print("\n🔄 Fetching synchronized air quality data...")
    df = fetcher.fetch_all_data_synchronized()
    
    # Mostrar resumen
    print("\n📊 DATA SUMMARY")
    print("=" * 70)
    print(f"Total parameters: {len(df)}")
    print(f"Measurement date: {df['date'].iloc[0]}")
    print(f"Location: {df['latitude'].iloc[0]}°N, {df['longitude'].iloc[0]}°W")
    
    # Mostrar cada parámetro
    print("\n📋 AIR QUALITY PARAMETERS")
    print("=" * 70)
    for idx, row in df.iterrows():
        print(f"\n{idx+1}. {row['parameter']} - {row['source']}")
        print(f"   Value: {row['value']}")
        print(f"   Unit: {row['unit']}")
        print(f"   Date: {row['date']}")
    
    # Guardar resultados
    print("\n💾 Saving results...")
    csv_file, json_file = fetcher.save_results(df)
    
    # Leer el JSON guardado
    with open(json_file, 'r') as f:
        data = json.load(f)
    
    print("\n✅ PROCESS COMPLETE!")
    print("=" * 70)
    print(f"📁 Files generated:")
    print(f"   - {csv_file}")
    print(f"   - {json_file}")
    print("\n🎯 Use this data for air quality index calculation")
    print("=" * 70)


if __name__ == "__main__":
    main()