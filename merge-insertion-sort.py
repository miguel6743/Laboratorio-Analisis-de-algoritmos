import time
import random
import matplotlib.pyplot as plt

# MERGE SORT
def merge(izquierda, derecha):
    resultado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] < derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])

    return resultado


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    medio = len(arr) // 2
    izquierda = merge_sort(arr[:medio])
    derecha = merge_sort(arr[medio:])

    return merge(izquierda, derecha)


# INSERTION SORT
def insertion_sort(arr):
    for j in range(1, len(arr)):
        key = arr[j]
        i = j - 1

        while i >= 0 and arr[i] > key:
            arr[i + 1] = arr[i]
            i -= 1

        arr[i + 1] = key

    return arr


# GENERAR DATOS
def generar_arreglo(n):
    return [random.randint(0, 1000) for _ in range(n)]


def medir_tiempos(sizes):
    tiempos_merge = []
    tiempos_insertion = []

    print("\n--- MEDICIÓN DE TIEMPOS ---\n")

    for n in sizes:
        arr = generar_arreglo(n)

        arr1 = arr.copy()
        arr2 = arr.copy()

        inicio = time.time()
        merge_sort(arr1)
        fin = time.time()
        t_merge = fin - inicio
        tiempos_merge.append(t_merge)

        inicio = time.time()
        insertion_sort(arr2)
        fin = time.time()
        t_insertion = fin - inicio
        tiempos_insertion.append(t_insertion)
        
        print(f"n = {n}")
        print(f"  Merge Sort:     {t_merge:.6f} segundos")
        print(f"  Insertion Sort: {t_insertion:.6f} segundos\n")

    return tiempos_merge, tiempos_insertion


# GRAFICAR
def graficar(sizes, tiempos_merge, tiempos_insertion):
    plt.figure()
    plt.plot(sizes, tiempos_merge, marker='o', label='Merge Sort O(n log n)')
    plt.plot(sizes, tiempos_insertion, marker='o', label='Insertion Sort O(n^2)')

    plt.xlabel("Tamaño de entrada (n)")
    plt.ylabel("Tiempo de ejecución (segundos)")
    plt.title("Comparación: Merge Sort vs Insertion Sort")
    plt.legend()
    plt.grid()

    plt.show()


def ejecutar_experimento():
    sizes = [10, 50, 100, 200, 500, 1000]
    tiempos_merge, tiempos_insertion = medir_tiempos(sizes)
    graficar(sizes, tiempos_merge, tiempos_insertion)


if __name__ == "__main__":
    ejecutar_experimento()