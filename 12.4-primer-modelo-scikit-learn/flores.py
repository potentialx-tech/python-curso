from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

datos = load_iris()
X = datos.data
y = datos.target
print(X.shape)
print(X[0], datos.target_names[y[0]])

X_entrena, X_prueba, y_entrena, y_prueba = train_test_split(
    X, y, test_size=0.25, random_state=2
)
print(len(X_entrena), "para entrenar y", len(X_prueba), "para probar")

modelo = DecisionTreeClassifier(random_state=0)
modelo.fit(X_entrena, y_entrena)

en_entrena = accuracy_score(y_entrena, modelo.predict(X_entrena))
print(f"Exactitud con lo que ya vio: {en_entrena:.1%}")
en_prueba = accuracy_score(y_prueba, modelo.predict(X_prueba))
print(f"Exactitud con flores nuevas: {en_prueba:.1%}")

# Una flor que el modelo nunca vio
nueva = [[6.0, 2.9, 4.5, 1.5]]
prediccion = modelo.predict(nueva)
print("La flor nueva es:", datos.target_names[prediccion[0]])
