import time
import random
import matplotlib.pyplot as plt

# FUERZA BRUTA O(n^2)
def maxSubArrayBruteForce(arr):
    max_sum = float("-inf")
    inicio = 0
    fin = 0
    
    for i in range(len(arr)):
        suma_actual = 0
        for j in range(i, len(arr)):
            suma_actual += arr[j]
            
            if suma_actual > max_sum:
                max_sum = suma_actual
                inicio = i
                fin = j
                
    return inicio, fin, max_sum


# DIVIDE Y VENCERÁS O(n log n)
def max_crossing_subarray(arr, low, mid, high):
    left_sum = float("-inf")
    suma = 0
    max_left = mid

    for i in range(mid, low - 1, -1):
        suma += arr[i]
        if suma > left_sum:
            left_sum = suma
            max_left = i

    right_sum = float("-inf")
    suma = 0
    max_right = mid + 1

    for j in range(mid + 1, high + 1):
        suma += arr[j]
        if suma > right_sum:
            right_sum = suma
            max_right = j

    return max_left, max_right, left_sum + right_sum


def max_subarray(arr, low, high):
    if low == high:
        return low, high, arr[low]

    mid = (low + high) // 2

    left_low, left_high, left_sum = max_subarray(arr, low, mid)
    right_low, right_high, right_sum = max_subarray(arr, mid + 1, high)
    cross_low, cross_high, cross_sum = max_crossing_subarray(arr, low, mid, high)

    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_low, left_high, left_sum
    elif right_sum >= left_sum and right_sum >= cross_sum:
        return right_low, right_high, right_sum
    else:
        return cross_low, cross_high, cross_sum


def maxSubArrayDivide(arr):
    return max_subarray(arr, 0, len(arr) - 1)


def generar_arreglo(n, rango=(-10, 10)):
    return [random.randint(rango[0], rango[1]) for _ in range(n)]


def medir_tiempos(sizes):
    tiempos_bruta = []
    tiempos_divide = []

    print("\n--- MEDICIÓN DE TIEMPOS ---\n")

    for n in sizes:
        arr = generar_arreglo(n)

        inicio = time.time()
        maxSubArrayBruteForce(arr)
        fin = time.time()
        tiempo_bruta = fin - inicio
        tiempos_bruta.append(tiempo_bruta)

        inicio = time.time()
        maxSubArrayDivide(arr)
        fin = time.time()
        tiempo_divide = fin - inicio
        tiempos_divide.append(tiempo_divide)


        print(f"n = {n}")
        print(f"  Fuerza Bruta:       {tiempo_bruta:.6f} segundos")
        print(f"  Divide y Vencerás:  {tiempo_divide:.6f} segundos\n")

    return tiempos_bruta, tiempos_divide


# GRAFICAR
def graficar_resultados(sizes, tiempos_bruta, tiempos_divide):
    plt.figure()
    plt.plot(sizes, tiempos_bruta, marker='o', label='Fuerza Bruta O(n^2)')
    plt.plot(sizes, tiempos_divide, marker='o', label='Divide y Vencerás O(n log n)')
    
    plt.xlabel("Tamaño de entrada (n)")
    plt.ylabel("Tiempo de ejecución (segundos)")
    plt.title("Comparación de algoritmos")
    plt.legend()
    plt.grid()

    plt.show()


# FUNCIÓN PRINCIPAL
def ejecutar_experimento():
    sizes = [10, 50, 100, 200, 500, 1000]
    tiempos_bruta, tiempos_divide = medir_tiempos(sizes)
    graficar_resultados(sizes, tiempos_bruta, tiempos_divide)


# EJECUCIÓN
if __name__ == "__main__":
    ejecutar_experimento()