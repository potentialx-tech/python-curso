from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

# Una fecha fija, para que el ejemplo siempre dé lo mismo
entrega = datetime(2026, 3, 6, 18, 30)
print(entrega)
print(entrega + timedelta(days=10))
print(entrega.strftime("%d/%m/%Y a las %H:%M"))

# De texto a fecha
llegada = datetime.strptime("15/03/2026", "%d/%m/%Y")
print(llegada - entrega)

# Zonas horarias: la misma junta en dos ciudades
cdmx = ZoneInfo("America/Mexico_City")
madrid = ZoneInfo("Europe/Madrid")
junta = datetime(2026, 3, 6, 10, 0, tzinfo=cdmx)
print(junta.astimezone(madrid))

# La trampa del horario de verano
nueva_york = ZoneInfo("America/New_York")
sabado = datetime(2026, 3, 7, 12, 0, tzinfo=nueva_york)
domingo = datetime(2026, 3, 8, 12, 0, tzinfo=nueva_york)
print(domingo - sabado)
utc = ZoneInfo("UTC")
print(domingo.astimezone(utc) - sabado.astimezone(utc))
