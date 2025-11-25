# Implementación del Algoritmo A* (A-Star)

Este trabajo implementa el algoritmo de búsqueda A* en Python para encontrar el camino más corto en un laberinto representado por una matriz binaria.

## ¿Cómo funciona?

El algoritmo A* es una técnica de búsqueda informada que utiliza una función heurística para estimar el costo desde el nodo actual hasta el destino. Combina dos valores:
1.  **g(n):** El costo real desde el inicio hasta el nodo actual.
2.  **h(n):** Una estimación (heurística) del costo desde el nodo actual hasta el destino. En este caso, usamos la **Distancia Manhattan** porque solo nos podemos mover en 4 direcciones (arriba, abajo, izquierda, derecha).

La función total es `f(n) = g(n) + h(n)`. El algoritmo siempre explora el nodo con el valor `f` más bajo, lo que garantiza encontrar el camino más óptimo si existe.

## Estructura del Código

-   **Clase `Node`:** Representa cada celda del laberinto, guardando su posición, costos (g, h, f) y el padre para reconstruir el camino.
-   **`heuristic`:** Calcula la distancia Manhattan.
-   **`a_star_search`:** La función principal que ejecuta el algoritmo usando una cola de prioridad.
-   **`main`:** Contiene 4 casos de prueba para verificar que todo funcione correctamente.

## Ejecución

Para correr el programa, simplemente ejecuta el archivo `a_star.py`:

```bash
python3 a_star.py
```

---
**Autor:** José Pablo López Rodríguez A01638911
