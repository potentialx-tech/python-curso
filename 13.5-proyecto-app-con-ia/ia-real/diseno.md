# Divide la cuenta · diseño

Lo escribo yo, antes de pedirle nada a la IA.

## Qué hace
Después de una salida con amigos, digo quién pagó qué y entre quiénes se reparte.
El programa dice quién le paga a quién, con los menos pagos posibles.

## Decisiones
- El dinero se guarda en centavos, como entero. Nada de float: 0.1 + 0.2 no da 0.3.
- Un gasto: descripción, quién pagó, centavos y la lista de personas entre las que se reparte.
- Si un gasto no se divide exacto, los centavos que sobran se reparten de uno en uno,
  empezando por la primera persona de la lista.
- Un gasto sin personas o con monto cero o negativo es un error (ValueError).
- Saldo de una persona: lo que pagó menos lo que le toca. Positivo, le deben. Negativo, debe.
- La suma de todos los saldos siempre es cero.
- Un gasto puede llegar como Gasto o como diccionario con las mismas claves.
- liquidar lanza ValueError si los saldos no suman cero.

## Funciones
- repartir(centavos, personas) -> list[int]
- calcular_saldos(gastos) -> dict[str, int]
- liquidar(saldos) -> list[tuple[str, str, int]]   # (quién paga, a quién, centavos)
- formato(centavos) -> str                          # 1234 -> "$12.34", -5334 -> "-$53.34"

## Fuera de alcance (por ahora)
Guardar en archivo, monedas distintas, interfaz gráfica.
