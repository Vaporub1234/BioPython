import scipy.stats as stats
import matplotlib.pyplot as plt
import numpy as np

def distribucion_binomial(n, p):
    """
    Calcula y grafica la distribución binomial.

    Args:
        n: Número de ensayos.
        p: Probabilidad de éxito en cada ensayo.
    """

    # 1. Calcular las probabilidades
    k_values = np.arange(0, n + 1)  # Valores de k (número de éxitos)
    probabilities = stats.binom.pmf(k_values, n, p)  # Probabilidades de cada k

    # 2. Visualizar los resultados
    plt.bar(k_values, probabilities)
    plt.xlabel('Número de éxitos (k)')
    plt.ylabel('Probabilidad')
    plt.title(f'Distribución Binomial (n={n}, p={p})')
    plt.xticks(k_values)  # Asegura que se muestren todos los valores de k en el eje x
    plt.show()

# Ejemplo de uso
n = 10  # Número de ensayos
p = 0.3  # Probabilidad de éxito
distribucion_binomial(n, p)

#Ejemplo de como obtener la probabilidad de un valor especifico de k.
k = 5 #valor de k deseado.
probabilidad_k = stats.binom.pmf(k,n,p)
print(f"la probabilidad de {k} éxitos en {n} ensayos es: {probabilidad_k}")