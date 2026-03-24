import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Definimos las ecuaciones de Lotka-Volterra
def modelo_lotka_volterra(poblaciones, t, alfa, beta, delta, gamma):
    presas = poblaciones[0]  # Población de presas (ej. conejos)
    depredadores = poblaciones[1]  # Población de depredadores (ej. lobos)
    
    # Ecuación para presas: crecimiento - depredación
    dpresas_dt = alfa * presas - beta * presas * depredadores
    # Ecuación para depredadores: crecimiento por presas - muerte natural
    ddepredadores_dt = delta * presas * depredadores - gamma * depredadores
    
    return [dpresas_dt, ddepredadores_dt]

# Parámetros del modelo
alfa = 1.0    # Tasa de crecimiento de las presas
beta = 0.1    # Tasa de depredación (eficiencia del depredador)
delta = 0.075 # Tasa de crecimiento de depredadores por presa consumida
gamma = 1.5   # Tasa de muerte natural de depredadores

# Condiciones iniciales
presas_inicial = 40.0  # Población inicial de presas
depredadores_inicial = 9.0  # Población inicial de depredadores
poblaciones_iniciales = [presas_inicial, depredadores_inicial]

# Tiempo de simulación
t = np.linspace(0, 50, 1000)  # Simulamos 50 unidades de tiempo con 1000 puntos

# Resolvemos las ecuaciones diferenciales
solucion = odeint(modelo_lotka_volterra, poblaciones_iniciales, t, args=(alfa, beta, delta, gamma))

# Extraemos resultados
presas = solucion[:, 0]
depredadores = solucion[:, 1]

# Graficamos los resultados
plt.figure(figsize=(10, 6))
plt.plot(t, presas, label="Población de presas (Conejos)", color="blue")
plt.plot(t, depredadores, label="Población de depredadores (Lobos)", color="red")
plt.xlabel("Tiempo")
plt.ylabel("Población")
plt.title("Simulación Depredador-Presa (Lotka-Volterra)")
plt.legend()
plt.grid(True)
plt.show()

# Graficamos el espacio de fases (relación entre presas y depredadores)
plt.figure(figsize=(8, 6))
plt.plot(presas, depredadores, color="green")
plt.xlabel("Población de presas")
plt.ylabel("Población de depredadores")
plt.title("Espacio de Fases: Presas vs Depredadores")
plt.grid(True)
plt.show()