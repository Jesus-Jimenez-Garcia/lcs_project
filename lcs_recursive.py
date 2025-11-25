def lcs_recursive(a, b, i=0, j=0):
    """
    Versión recursiva pura del LCS.
    Es elegante, pero explota en combinatoria para cadenas largas.
    Devuelve solo la longitud, no la subsecuencia.
    """

    # Si llegamos al final de alguna cadena → no queda nada que comparar
    if i == len(a) or j == len(b):
        return 0

    # Si coinciden las letras → contamos 1 y avanzamos en ambas
    if a[i] == b[j]:
        return 1 + lcs_recursive(a, b, i+1, j+1)

    # Si no coinciden → probamos saltar una letra en cada cadena
    return max(
        lcs_recursive(a, b, i+1, j),
        lcs_recursive(a, b, i, j+1)
    )
