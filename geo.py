import pandas as pd
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut
import time

# Función para obtener coordenadas con control de errores
def get_coordinates(address):
    geolocator = Nominatim(user_agent="geoapi", timeout=10)
    try:
        location = geolocator.geocode(address)
        if location:
            return location.latitude, location.longitude
        else:
            return None, None
    except GeocoderTimedOut:
        return None, None

# Cargar el CSV
file_path = "output_cleaned.csv"  # Cambia esta ruta al archivo original
data = pd.read_csv(file_path)

# Crear columna 'full_address'
data['full_address'] = data['address'] + ', ' + data['city'] + ', ' + data['state']

# Lista para almacenar resultados
coordinates = []

# Geocodificar cada dirección con retraso
for index, address in enumerate(data['full_address']):
    lat, lon = get_coordinates(address)
    coordinates.append((lat, lon))
    
    # Mostrar progreso
    print(f"Processed {index + 1}/{len(data)}: {address} -> {lat}, {lon}")
    
    # Añadir un retraso para respetar las restricciones de Nominatim
    time.sleep(1)

# Añadir las coordenadas al DataFrame
data[['latitude', 'longitude']] = pd.DataFrame(coordinates, columns=['latitude', 'longitude'])

# Guardar el resultado
output_path = 'ubicaciones_con_coordenadas.csv'
data.to_csv(output_path, index=False, encoding='utf-8')

print(f"Archivo guardado en: {output_path}")
