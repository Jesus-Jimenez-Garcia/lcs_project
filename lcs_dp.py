def lcs_dp(a, b):
    """
    Implementación clásica de LCS con programación dinámica (DP).
    Construye una matriz (dp) donde dp[i][j] representa la longitud
    de la LCS entre a[:i] y b[:j].

    Luego reconstruye la subsecuencia real recorriendo la matriz
    desde el final hacia atrás.
    """

    n, m = len(a), len(b)

    # Matriz DP de (n+1) x (m+1), inicializada a 0.
    dp = [[0]*(m+1) for _ in range(n+1)]

    # Rellenar la tabla de DP.
    for i in range(1, n+1):
        for j in range(1, m+1):
            if a[i-1] == b[j-1]:                # si hay match
                dp[i][j] = dp[i-1][j-1] + 1      # heredamos diagonal +1
            else:                                # si no coinciden
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])  # max entre arriba e izquierda

    # --- Reconstrucción del LCS ---
    i, j = n, m
    res = []

    while i > 0 and j > 0:
        if a[i-1] == b[j-1]:
            # Coinciden → este carácter forma parte de la LCS
            res.append(a[i-1])
            i -= 1
            j -= 1
        else:
            # Elegimos el camino que tenía la LCS más larga
            if dp[i-1][j] > dp[i][j-1]:
                i -= 1
            else:
                j -= 1

    res.reverse()  # reconstrucción quedó al revés
    return "".join(res)
