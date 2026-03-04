def bosque_generador_dfs(matriz_adyacencia):
    """
    Encuentra un bosque generador mediante DFS.
    matriz_adyacencia: lista de listas (matriz de adyacencia)
    Retorna: lista de aristas del bosque generador
    """
    n = len(matriz_adyacencia)
    visitado = [False] * n
    aristas_bosque = []
    
    def dfs(u, padre):
        visitado[u] = True
        for v in range(n):
            if matriz_adyacencia[u][v] == 1 and not visitado[v]:
                aristas_bosque.append((u, v))
                dfs(v, u)
    
    for vertice in range(n):
        if not visitado[vertice]:
            dfs(vertice, -1)
    
    return aristas_bosque


# Cargar matriz desde archivo (código actividad)
ruta_archivo = 'MatrizAdyacencia1.txt'  # Cambiar a 'MatrizAdyacencia2.txt' si se desea
try:
    with open(ruta_archivo, 'r') as archivo:
        lineas = archivo.readlines()
except FileNotFoundError:
    print(f"Error: El archivo '{ruta_archivo}' no fue encontrado.")
    print("Asegúrate de que el archivo esté en la misma carpeta que este script.")
    exit()

matriz_adyacencia = []

for linea in lineas:
    # Eliminar espacios en blanco y dividir por coma
    valores = linea.strip().split(',')
    # Convertir a enteros
    matriz_adyacencia.append([int(x) for x in valores])

# Ejecutar DFS y mostrar el bosque generador
aristas = bosque_generador_dfs(matriz_adyacencia)

print("\n" + "="*50)
print("RESULTADO DEL BOSQUE GENERADOR MEDIANTE DFS")
print("="*50)
print("\nAristas del bosque generador (formato: (origen, destino)):")
print(aristas)

print("\n" + "-"*40)
print("Árbol/Bosque generador:")
print("-"*40)
for i, (u, v) in enumerate(aristas):
    print(f"Arista {i+1}: {u} -- {v}")

print(f"\nTotal de aristas en el bosque: {len(aristas)}")