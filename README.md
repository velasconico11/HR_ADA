# Segundo parcial de ADA I · Ejercicios prácticos

Dos soluciones en Python para el examen práctico de Fundamentos de Análisis y Diseño de Algoritmos.

| Reto de HackerRank | Categoría | Archivo |
| --- | --- | --- |
| [Tree: Height of a Binary Tree](https://www.hackerrank.com/challenges/tree-height-of-a-binary-tree/problem) | Trees | `altura_arbol.py` |
| [Jesse and Cookies](https://www.hackerrank.com/challenges/jesse-and-cookies/problem) | Heap | `jesse_galletas.py` |

## Cómo ejecutar

Se necesita Python 3.10 o posterior. Los programas solo usan la biblioteca estándar.

```sh
git clone https://github.com/velasconico11/HR_ADA.git
cd HR_ADA
```

También puedes usar **Code → Download ZIP**, descomprimirlo y abrir una terminal en la carpeta. En Windows, puedes usar `py -3` en lugar de `python3`.

### Altura del árbol

Ejecuta `python3 altura_arbol.py`. Escribe en la primera línea el número de claves y, en la segunda, las claves en orden de inserción. Termina la entrada con Ctrl+D en Linux/macOS o Ctrl+Z seguido de Enter en Windows. También puedes probarlo directamente en una terminal Linux/macOS.

```sh
printf '7\n4 2 6 1 3 5 7\n' | python3 altura_arbol.py
```

Resultado esperado `2`. Un árbol con una sola raíz tiene altura `0`.

En HackerRank, incorpora solo la función `height(root)` al código inicial. Si el editor trae el nombre `getHeight`, conserva el nombre indicado allí. La plataforma ya construye la raíz.

### Jesse and Cookies

Ejecuta `python3 jesse_galletas.py`. La primera línea contiene el número de galletas y el umbral. En la segunda van los niveles de dulzura. Finaliza la entrada con el mismo atajo de tu sistema o prueba en Linux/macOS con este comando.

```sh
printf '6 7\n1 2 3 9 10 12\n' | python3 jesse_galletas.py
```

Resultado esperado `2`. Si queda una galleta por debajo del umbral, la respuesta es `-1`.

En HackerRank, incorpora `import heapq` y la función `cookies(k, A)` al código inicial de Python 3.

## Complejidad

| Función | Tiempo | Memoria auxiliar |
| --- | --- | --- |
| `height(root)` | Θ(n) | O(h + 1), con altura h en aristas |
| `cookies(k, A)` | O(n + m log n), con m mezclas y n ≥ 2. Peor caso O(n log n) | Θ(n) por la copia del arreglo |

La ejecución local de altura también construye el árbol de búsqueda. La construcción puede tardar Θ(n²) con una entrada ordenada. El [informe de complejidad (PDF)](informe-complejidad.pdf) desarrolla ambos análisis.
