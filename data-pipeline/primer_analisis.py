import os
import fastf1

# 1. Caché: FastF1 guarda los datos descargados para no bajarlos cada vezz 
os.makedirs("cache", exist_ok=True)
fastf1.Cache.enable_cache("cache")

# 2. Elegir la sesión: año, Gran Premio, tipo ('R' = carrera, 'Q' = clasificación)
session = fastf1.get_session(2024, "Monaco", "R")
session.load()

# 3. Información básica
print(f"Evento: {session.event['EventName']} {session.event.year}")
print(f"Vueltas registradas: {len(session.laps)}")

# 4. La vuelta más ráída de toda la carrera 
fastest = session.laps.pick_fastest()
print(f"\nVuelta más rápida: {fastest['Driver']} ({fastest['Team']})")
print(f"Tiempo: {fastest['LapTime']} en la vuelta {int(fastest['LapNumber'])}")

# 5. Mejor vuelta de cada piloto, ordenaada
mejores = session.laps.groupby("Driver")["LapTime"].min().sort_values()
print("\n Top 5 mejores vueltas por piloto:")
print(mejores.head(5))
