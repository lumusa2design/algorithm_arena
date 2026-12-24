# Algorithm Arena

Aplicacion educativa en Python y Pygame para explorar algoritmos y estructuras de datos paso a paso. Las demostraciones adaptan implementaciones del repositorio [algorithms](https://github.com/lumusa2design/algorithms).

## Instalacion y ejecucion

Se recomienda Python 3.13 con Pygame 2.6.1 o posterior. En Windows, desde la carpeta del proyecto:

```powershell
python -m pip install -r requirements.txt
python main.py
```

Para ejecutar las pruebas automatizadas:

```powershell
python -m unittest discover -s tests -v
```

Las pruebas comprueban resultados y estados de los algoritmos; la interfaz grafica necesita una pantalla y Pygame instalados.

## Modos

- **Ordenacion:** barras paso a paso o comparacion de dos metodos sobre los mismos datos. Dispone de reproduccion, pausa y retroceso. Rojo indica comparacion; verde, intercambio; azul, escritura.
- **Grafos y laberintos:** editor de nodos y aristas; BFS, DFS, Dijkstra, Bellman-Ford, A*, busqueda bidireccional, haz, Floyd-Warshall y Johnson. El laberinto ofrece recorridos BFS y DFS.
- **Busqueda de raices:** biseccion, regla falsa, Newton-Raphson, secante, Brent y Muller para una funcion de ejemplo. Espacio avanza, R reinicia y Escape vuelve.
- **Busqueda en listas:** busca un numero mediante metodos lineales, binarios, por saltos, exponenciales, interpolados, ternarios, Fibonacci y centinela.
- **Texto:** KMP, Rabin-Karp, Boyer-Moore, Huffman, ROT13, Cesar, Vigenere, distancia de Levenshtein y anagramas. Pulsa en un campo para editarlo.
- **Estructuras:** pila, cola, listas enlazadas, monticulo, arbol binario, AVL, B, Fenwick y de segmentos, tabla hash, union-find, matriz y trie. Inserta y extrae valores para ver los cambios.
- **Numericos:** sucesiones, teoria de numeros, algoritmos de matrices, optimizacion, aprendizaje, filtros y otros ejemplos. Las notas del modo indican el significado de n, m y p.
- **Geneticos:** mutacion, seleccion, cruces, representaciones de genomas, arboles de expresiones y una demostracion de Sudoku 4x4.
- **N reinas:** backtracking sobre tableros de 4 a 8 casillas por lado.

Pulsa el boton del algoritmo para abrir el selector por paginas. En el selector puedes cambiar de pagina con las flechas, Re Pag / Av Pag o los botones; Escape cancela. Los botones de paso permiten recorrer los estados calculados; cuando esta disponible, la reproduccion automatica los avanza por ti.

## Detalles de las demostraciones

- Bogo Sort y BogoBogo Sort usan cuatro elementos y un limite de intentos. Stalin Sort descarta valores fuera de orden; no es una ordenacion que conserve todos los elementos. Bitonic Sort usa una cantidad de elementos potencia de dos.
- La busqueda por haz puede no encontrar un camino existente. Dijkstra y A* necesitan pesos no negativos; Bellman-Ford, Floyd-Warshall y Johnson detectan ciclos negativos. El editor permite crear aristas dirigidas y pesos negativos.
- Los algoritmos numericos de matrices usan ejemplos fijos. NSGA-II incluye una demostracion de seleccion y otra evolutiva; el Sudoku genetico usa un tablero reducido y puede no llegar a una solucion antes de su limite.
- Algunas implementaciones tienen entradas adaptadas para facilitar la animacion. Las estructuras se muestran con ejemplos pequenos; el arbol B se reconstruye al extraer su minimo.
- En el repositorio de origen, `smart_sort.py` es actualmente un marcador que devuelve la entrada sin ordenarla; no se presenta aqui como algoritmo de ordenacion funcional.
