# Python ya trae la regla: calendar.isleap
import calendar

for anio in [2023, 2024, 1900, 2000]:
    print(anio, calendar.isleap(anio))
