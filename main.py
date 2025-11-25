from lcs_recursive import lcs_recursive
from lcs_hirschberg import hirschberg
from lcs_dp import lcs_dp

A = "ABCBDAB"
B = "BDCAB"

# La recursiva devuelve longitud, no la subsecuencia
print("Recursiva:", lcs_recursive(A, B))

# Estas sí devuelven la LCS real
print("Hirschberg:", hirschberg(A, B))
print("DP:", lcs_dp(A, B))
