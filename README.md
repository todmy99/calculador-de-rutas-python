# Calculadora de Rutas

Este proyecto es un programa en Python que permite crear un mapa con filas y columnas, agregar obstáculos y calcular la ruta más corta entre un punto de inicio y un destino utilizando **BFS (Breadth-First Search)**.

## Características
- Creación de un mapa en forma de matriz.
- Posibilidad de agregar obstáculos de distintos tipos:
  - 🏢 Edificio
  - 🌊 Agua
  - 🚧 Bloqueo
- Elección de un punto de inicio (**S**) y destino (**D**).
- Cálculo de la ruta más corta usando BFS.
- Visualización del mapa en consola con símbolos:
  - `.` = camino libre  
  - `S` = inicio  
  - `D` = destino  
  - `*` = camino encontrado  

## Requisitos
- Python 3.8 o superior  

No se requieren librerías externas, solo se usa la librería estándar de Python.

## Cómo ejecutarlo
1. Clona este repositorio o descarga el archivo `calculadorderutas.py`.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el programa con:
   ```bash
   python calculadorderutas.py
