import random
import math
import pygame
from ui import Button, choose_from_list
from structures.stack import Stack
from structures.queue import Queue
from structures.linked_list import LinkedList
from structures.double_linked_list import DoubleLinkedList
from structures.heap import Heap
from structures.binary_tree import BinaryTree
from structures.hash_table import HashTable
from structures.fenwick import Fenwick
from structures.segment_tree import SegmentTree
from structures.avl_tree import AVLTree
from structures.disjoint_set import DisjointSet
from structures.matrix import Matrix
from structures.btree import BTree
from structures.trie import Trie

STRUCTURES = {'Pila (LIFO)': Stack, 'Cola (FIFO)': Queue, 'Lista enlazada': LinkedList,
              'Lista doble': DoubleLinkedList, 'Monticulo minimo': Heap, 'Arbol binario': BinaryTree,
              'Tabla hash': HashTable, 'Arbol Fenwick': Fenwick, 'Arbol de segmentos': SegmentTree,
              'Arbol AVL': AVLTree, 'Conjuntos disjuntos': DisjointSet, 'Matriz': Matrix, 'Arbol B': BTree, 'Trie': Trie}


def run_structure_mode(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('consolas', 19)
    small = pygame.font.SysFont('consolas', 15)
    names = list(STRUCTURES)
    index = 0
    structure = STRUCTURES[names[index]]()
    message = 'Inserta o extrae valores'
    buttons = {'back': Button((20, 20, 120, 40), 'Volver'),
               'kind': Button((180, 90, 250, 40), names[index]),
               'push': Button((105, 480, 160, 40), 'Insertar'),
               'pop': Button((320, 480, 160, 40), 'Extraer'),
               'clear': Button((535, 480, 160, 40), 'Reiniciar')}
    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_PAGEUP, pygame.K_PAGEDOWN):
                index = (index + (-1 if event.key == pygame.K_PAGEUP else 1)) % len(names)
                structure = STRUCTURES[names[index]]()
                buttons['kind'].text = names[index]
                buttons['pop'].text = 'Unir conjuntos' if isinstance(structure, DisjointSet) else 'Extraer'
                message = 'Estructura reiniciada'
                continue
            if event.type != pygame.MOUSEBUTTONDOWN:
                continue
            if buttons['back'].clicked(event.pos):
                return
            if buttons['kind'].clicked(event.pos):
                index = choose_from_list(screen, names, index)
                structure = STRUCTURES[names[index]]()
                buttons['kind'].text = names[index]
                buttons['pop'].text = 'Unir conjuntos' if isinstance(structure, DisjointSet) else 'Extraer'
                message = 'Estructura reiniciada'
            if buttons['push'].clicked(event.pos):
                if len(structure.snapshot()) >= 12:
                    message = 'Limite visual: 12 elementos'
                else:
                    value = random.randint(1, 99)
                    structure.push(value)
                    message = f'Insertado: {value}'
            if buttons['pop'].clicked(event.pos):
                try:
                    result = structure.pop()
                    message = f'Unidos: {result}' if isinstance(structure, DisjointSet) else f'Extraido: {result}'
                except IndexError:
                    message = 'Se necesitan dos conjuntos' if isinstance(structure, DisjointSet) else 'La estructura esta vacia'
            if buttons['clear'].clicked(event.pos):
                structure = STRUCTURES[names[index]]()
                message = 'Estructura reiniciada'
        screen.fill((20, 20, 20))
        screen.blit(font.render('Estructuras de datos', True, (255, 255, 255)), (260, 25))
        screen.blit(small.render('Re Pag / Av Pag: cambiar estructura', True, (180, 180, 180)), (450, 140))
        screen.blit(small.render(message, True, (220, 220, 220)), (120, 430))
        values = structure.snapshot()
        if isinstance(structure, HashTable):
            for bucket, items in enumerate(structure.buckets):
                y = 165 + bucket * 31
                pygame.draw.rect(screen, (65, 110, 150), (100, y, 80, 27), border_radius=4)
                screen.blit(small.render(str(bucket), True, (255, 255, 255)), (135, y + 5))
                screen.blit(small.render(' -> '.join(map(str, items)) or '(vacio)', True, (220, 220, 220)), (200, y + 5))
        if isinstance(structure, Fenwick):
            screen.blit(small.render('Valores: ' + str(structure.values), True, (220, 220, 220)), (80, 190))
            screen.blit(small.render('Indice Fenwick: ' + str(structure.tree[1:]), True, (100, 220, 170)), (80, 240))
            screen.blit(small.render('Suma de todos los elementos: ' + str(structure.prefix_sum(len(structure.values))), True, (220, 220, 220)), (80, 290))
        if isinstance(structure, Matrix):
            for i, value in enumerate(values):
                row, column = divmod(i, structure.columns)
                x, y = 280 + column * 85, 160 + row * 50
                pygame.draw.rect(screen, (65, 110, 150), (x, y, 75, 42), border_radius=4)
                text = small.render(str(value), True, (255, 255, 255))
                screen.blit(text, text.get_rect(center=(x + 37, y + 21)))
        if isinstance(structure, BTree):
            for depth, nodes in enumerate(structure.levels()):
                for i, keys in enumerate(nodes):
                    x = int((i + 1) * 800 / (len(nodes) + 1))
                    y = 170 + depth * 65
                    pygame.draw.rect(screen, (65, 110, 150), (x - 45, y - 16, 90, 32), border_radius=4)
                    text = small.render('|'.join(map(str, keys)) or '-', True, (255, 255, 255))
                    screen.blit(text, text.get_rect(center=(x, y)))
        if isinstance(structure, Trie):
            for depth, prefixes in enumerate(structure.levels()):
                screen.blit(small.render(f'Nivel {depth}: ' + ' | '.join(prefixes), True, (220, 220, 220)), (80, 175 + depth * 45))
        if isinstance(structure, SegmentTree):
            screen.blit(small.render('Valores: ' + str(structure.values), True, (220, 220, 220)), (80, 190))
            screen.blit(small.render('Nodos internos: ' + str(structure.tree[1:structure.size]), True, (100, 220, 170)), (80, 240))
            screen.blit(small.render('Suma total: ' + str(structure.query(0, len(structure.values))), True, (220, 220, 220)), (80, 290))
        if isinstance(structure, BinaryTree):
            nodes = structure.nodes()
            max_depth = max((len(path) for path, _ in nodes), default=0)
            coordinates = {}
            for path, value in nodes:
                lo, hi = 20, 780
                for direction in path:
                    middle = (lo + hi) / 2
                    if direction == 'L':
                        hi = middle
                    else:
                        lo = middle
                coordinates[path] = (int((lo + hi) / 2), int(155 + len(path) * 195 / max(1, max_depth)))
            for path, _ in nodes:
                if path:
                    pygame.draw.line(screen, (140, 140, 140), coordinates[path[:-1]], coordinates[path], 2)
            for path, value in nodes:
                pygame.draw.circle(screen, (65, 110, 150), coordinates[path], 17)
                label = small.render(str(value), True, (255, 255, 255))
                screen.blit(label, label.get_rect(center=coordinates[path]))
        if isinstance(structure, Heap):
            def tree_position(i):
                level = int(math.log2(i + 1))
                place = i - (2 ** level - 1)
                return (int((place + 1) * 800 / (2 ** level + 1)), 160 + level * 65)
            for i in range(1, len(values)):
                pygame.draw.line(screen, (140, 140, 140), tree_position((i - 1) // 2), tree_position(i), 2)
        for i, value in enumerate(values):
            if isinstance(structure, (BinaryTree, HashTable, Fenwick, SegmentTree, Matrix, BTree, Trie)):
                continue
            if isinstance(structure, Heap):
                x, y = tree_position(i)
                pygame.draw.circle(screen, (65, 110, 150), (x, y), 22)
                label = font.render(str(value), True, (255, 255, 255))
                screen.blit(label, label.get_rect(center=(x, y)))
                continue
            x, y = 55 + (i % 6) * 115, 180 + (i // 6) * 95
            pygame.draw.rect(screen, (65, 110, 150), (x, y, 85, 55), border_radius=6)
            label = font.render(str(value), True, (255, 255, 255))
            screen.blit(label, label.get_rect(center=(x + 42, y + 27)))
            screen.blit(small.render(str(i), True, (190, 190, 190)), (x + 35, y + 60))
            if isinstance(structure, DisjointSet):
                screen.blit(small.render('raiz ' + str(structure.find(value)), True, (200, 220, 160)), (x + 5, y + 75))
            if isinstance(structure, (LinkedList, DoubleLinkedList)) and i + 1 < len(values) and i % 6 != 5:
                screen.blit(small.render('<->' if isinstance(structure, DoubleLinkedList) else '->', True, (220, 220, 220)), (x + 85, y + 17))
        description = ('Pila: se extrae el ultimo elemento' if isinstance(structure, Stack) else
                       'Cola: se extrae el primer elemento' if isinstance(structure, Queue) else
                       'Monticulo: cada padre es menor o igual que sus hijos' if isinstance(structure, Heap) else
                       'AVL: equilibrado tras cada insercion o extraccion' if isinstance(structure, AVLTree) else
                       'Arbol: menores a la izquierda; se extrae el minimo' if isinstance(structure, BinaryTree) else
                       'Tabla hash: cubeta = clave mod 7; colisiones encadenadas' if isinstance(structure, HashTable) else
                       'Fenwick: cada celda almacena una suma parcial' if isinstance(structure, Fenwick) else
                       'Segmentos: cada nodo suma un intervalo' if isinstance(structure, SegmentTree) else
                       'Union-find: une dos raices y comprime caminos' if isinstance(structure, DisjointSet) else
                       'Matriz: elementos organizados en filas y columnas' if isinstance(structure, Matrix) else
                       'Arbol B: nodos con varias claves; extrae el minimo' if isinstance(structure, BTree) else
                       'Trie: comparte prefijos; claves de ejemplo numericas' if isinstance(structure, Trie) else
                       'Lista doble: enlaces en ambos sentidos' if isinstance(structure, DoubleLinkedList) else
                       'Lista: cada nodo apunta al siguiente')
        screen.blit(small.render(description, True, (190, 190, 190)), (100, 400))
        for button in buttons.values():
            button.draw(screen, small, pygame.mouse.get_pos())
        pygame.display.flip()
