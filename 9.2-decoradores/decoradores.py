from functools import wraps


# Una función es un objeto: se puede guardar en otra variable
def saluda(nombre):
    return f"Hola, {nombre}"


decir = saluda
print(decir("Ana"))


# Un decorador recibe una función y regresa otra que la envuelve
def registra(funcion):
    @wraps(funcion)
    def envoltura(*args, **kwargs):
        print(f"Llamando a {funcion.__name__} con {args}")
        resultado = funcion(*args, **kwargs)
        print(f"{funcion.__name__} regresó {resultado}")
        return resultado
    return envoltura


@registra
def suma(a, b):
    return a + b


print(suma(2, 3))
print(suma.__name__)
