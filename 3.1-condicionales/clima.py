# ¿Cómo me visto hoy?
temperatura = float(input("¿Qué temperatura hace? "))

if temperatura >= 30:
    print("Hace calor: ponte ropa ligera.")
elif temperatura >= 18:
    print("Está agradable.")
else:
    print("Hace frío: llévate un suéter.")

respuesta = input("¿Está lloviendo? (si/no) ")
llueve = respuesta.strip().lower() == "si"

if llueve:
    print("No olvides el paraguas.")
