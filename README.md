# Proyecto LCS - Comparación de Algoritmos

Este proyecto analiza y compara diferentes algoritmos para calcular la **Longest Common Subsequence (LCS)** entre pares de cadenas de texto.  

## Algoritmos implementados
- **Recursivo:** explora todas las combinaciones posibles. Solo viable para cadenas muy cortas.
- **Hirschberg:** algoritmo de divide y vencerás, optimizado en memoria.
- **Programación Dinámica (DP):** usa tabla completa, rápido pero con mayor consumo de memoria.

## Funcionalidades
- Ejecución de los algoritmos sobre varios conjuntos de cadenas de diferentes tamaños.
- Medición de:
  - Tiempo real (wall time)
  - Tiempo CPU
  - Memoria máxima usada
- Resultados guardados en CSV (`experiments_results.csv`).