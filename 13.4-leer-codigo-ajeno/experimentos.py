# Comprobar lo que dijo la IA, en lugar de creerle
from collections import Counter, defaultdict

# 1. Un diccionario normal truena si la clave no existe
normal = {}
try:
    normal["café"] += 1
except KeyError as error:
    print("dict normal:", repr(error))

# 2. defaultdict(int) arranca la clave en 0
contador = defaultdict(int)
contador["café"] += 1
print("defaultdict:", dict(contador))

# 3. most_common ordena de mayor a menor
print("most_common:", Counter({"té": 1, "café": 11, "pan": 9}).most_common(2))


# 4. El valor por defecto [] se crea UNA vez, cuando se define la función
def agregar(cosa, lista=[]):
    lista.append(cosa)
    return lista


print(agregar("a"))
print(agregar("b"))
