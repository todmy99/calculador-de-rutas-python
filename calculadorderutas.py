from collections import deque #utiliza FIFO

#crear el mapa y agregar obstáculos
filas = int(input('ingrese número de filas: '))
columnas = int(input('ingrese número de columnas: '))

mapa = [[0 for _ in range(columnas)] for _ in range(filas)]

obstaculos = int(input('cuantos obstaculos quieres agregar?'))

for i in range(obstaculos):
    print(f'obstaculo {i+1}:')
    x = int(input('fila: '))
    y = int(input('columna: '))
    tipo = int(input('tipo (1=Edificio, 2=Agua, 3=Bloqueo): '))
    
    if 0 <= x < filas and 0 <= y < columnas:
        mapa[x][y] = tipo #reemplaza por el obstaculo elegido
    else:
        print('coordenadas fuera del mapa')

def es_posicion_valida(x, y, mapa):
    filas = len(mapa)
    columnas = len(mapa[0])
    return 0 <= x < filas and 0 <= y < columnas and mapa[x][y] == 0

#agregamos inicio y destino validando limites
while True:
    inicio_x = int(input('fila de inicio: '))
    inicio_y = int(input('columna de inicio: '))
    if es_posicion_valida(inicio_x, inicio_y, mapa):
        break
    else:
        print("esa posición no es valida, proba otra.")

while True:
    fin_x = int(input('fila de destino: '))
    fin_y = int(input('columna de destino: '))
    if es_posicion_valida(fin_x, fin_y, mapa):
        break
    else:
        print("esa posición no es valida, proba otra")

def mostrar_mapa(mapa, inicio=None, fin=None, camino=None):
    simbolos = {0: '.', 1: '🏢', 2: '🌊', 3: '🚧'}
    if camino is None:
        camino = []
    camino_set = set(camino)
    
    for i, fila in enumerate(mapa):
        fila_convertida = []
        for j, valor in enumerate(fila):
            if inicio == (i, j):
                fila_convertida.append('S')
            elif fin == (i, j):
                fila_convertida.append('D')
            elif (i, j) in camino_set:
                fila_convertida.append('*')
            else:
                fila_convertida.append(simbolos.get(valor, '?'))
        print(' '.join(fila_convertida))
    print()  #linea en blanco para separar mapas

#BFS
def bfs(mapa, inicio, fin):
    filas = len(mapa)
    columnas = len(mapa[0])
    visitados = [[False]*columnas for _ in range(filas)]
    cola = deque([inicio])
    visitados[inicio[0]][inicio[1]] = True
    padres = {inicio: None}

    movimientos = [(-1,0), (1,0), (0,-1), (0,1)]

    while cola:
        x, y = cola.popleft() #explicar
        if (x, y) == fin:
            break
        for dx, dy in movimientos:
            nx, ny = x+dx, y+dy
            if 0 <= nx < filas and 0 <= ny < columnas and mapa[nx][ny] == 0 and not visitados[nx][ny]:
                cola.append((nx, ny)) #si cumple agregamos a la cola
                visitados[nx][ny] = True #marcamos
                padres[(nx, ny)] = (x, y) #posicion inicial queda como padre

    #reconstruir camino
    camino = []
    if fin in padres:
        actual = fin
        while actual != inicio: #hasta llegar al inicio
            camino.append(actual)
            actual = padres[actual]
        camino.reverse()
    return camino

#calcular la ruta inicial
camino = bfs(mapa, (inicio_x, inicio_y), (fin_x, fin_y)) #devuelve lista de casillas que conforman el camino
if not camino:
    print('no se encontro camino al destino')

#mi bucle principal
while True:
    mostrar_mapa(mapa, (inicio_x, inicio_y), (fin_x, fin_y), camino)
    
    opcion = input('Agregar (A), quitar (Q) obstaculos, salir (S):').lower()
    if opcion == 's':
        break

    fila = int(input('fila del obstáculo: '))
    columna = int(input('columna del obstaculo: '))

    if not (0 <= fila < filas and 0 <= columna < columnas):
        print('posicion fuera del mapa')
        continue

    if (fila, columna) == (inicio_x, inicio_y) or (fila, columna) == (fin_x, fin_y):
        print('no puedes poner un obstaculo en inicio o destino')
        continue

    if opcion == 'a':
        tipo = int(input('tipo (1=Edificio, 2=Agua, 3=Bloqueo): '))
        mapa[fila][columna] = tipo
    elif opcion == 'q':
        mapa[fila][columna] = 0

    #volver a calcular cuantas veces se pida
    camino = bfs(mapa, (inicio_x, inicio_y), (fin_x, fin_y))
    if not camino:
        print('no se encontro camino al destino')