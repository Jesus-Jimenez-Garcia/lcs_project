def lcs_length_row(a, b):
    """
    Calcula solo la última fila de la tabla DP para las cadenas (a, b).
    Esto permite reducir el espacio de O(n*m) → O(m).

    Este truco es la base de Hirschberg.
    """
    prev = [0] * (len(b) + 1)

    for x in a:
        curr = [0]  # nueva fila
        for j, y in enumerate(b):
            if x == y:
                curr.append(prev[j] + 1)
            else:
                curr.append(max(prev[j+1], curr[-1]))

        prev = curr

    return prev


def hirschberg(a, b):
    """
    Hirschberg divide y vencerás:
    - Usa DP lineal para obtener dónde dividir b.
    - Llama a sí mismo recursivamente en dos mitades.
    - Reconstruye la LCS concatenando resultados.

    Ventaja: apenas usa memoria.
    """

    # Casos base muy pequeños
    if len(a) == 0:
        return ""
    if len(b) == 0:
        return ""
    if len(a) == 1:
        return a[0] if a[0] in b else ""

    # Partida de a por la mitad
    mid = len(a) // 2

    # DP hacia adelante sobre la primera mitad
    L1 = lcs_length_row(a[:mid], b)

    # DP hacia atrás sobre la segunda mitad
    L2 = lcs_length_row(a[mid:][::-1], b[::-1])

    # Elegimos el mejor punto donde dividir b
    split = max(
        range(len(b)+1),
        key=lambda j: L1[j] + L2[len(b)-j]
    )

    # Recursión: resolvemos las dos mitades
    left = hirschberg(a[:mid], b[:split])
    right = hirschberg(a[mid:], b[split:])

    return left + right
