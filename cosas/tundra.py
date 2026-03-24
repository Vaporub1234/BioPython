import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Definimos las especies y sus interacciones
def ecosistema_tundra(estado, t, params):
    # Estado: [liebre, zorro, lobo, reno, leming, liquen, musgo, pasto, arbusto, hierba, flor, saxifraga]
    liebre, zorro, lobo, reno, leming, liquen, musgo, pasto, arbusto, hierba, flor, saxifraga = estado
    
    # Parámetros (tasas de crecimiento, depredación, muerte, etc.)
    alfa_liebre, alfa_zorro, alfa_lobo, alfa_reno, alfa_leming = params['crecimiento_fauna']
    beta_liebre_zorro, beta_liebre_lobo, beta_zorro_lobo, beta_leming_zorro = params['depredacion']
    gamma_liebre, gamma_zorro, gamma_lobo, gamma_reno, gamma_leming = params['muerte_fauna']
    crecimiento_flora = params['crecimiento_flora']  # Afectado por sol de medianoche
    consumo_flora = params['consumo_flora']
    calentamiento = params['calentamiento']  # Factor de calentamiento global
    
    # Efecto del sol de medianoche (aumenta fotosíntesis)
    if 0 <= t <= 24:  # Día con sol de medianoche
        crecimiento_flora = [x * 1.5 for x in crecimiento_flora]  # +50% de crecimiento
    
    # Efecto del calentamiento global
    crecimiento_flora[0] *= (1 - calentamiento)  # Líquenes disminuyen
    crecimiento_flora[1] *= (1 - calentamiento)  # Musgos disminuyen
    crecimiento_flora[3] *= (1 + calentamiento)  # Arbustos crecen más
    
    # Ecuaciones fauna
    dliebre_dt = alfa_liebre * liebre - beta_liebre_zorro * liebre * zorro - beta_liebre_lobo * liebre * lobo - gamma_liebre * liebre + consumo_flora[0] * liquen + consumo_flora[2] * pasto
    dzorro_dt = alfa_zorro * zorro + beta_liebre_zorro * liebre * zorro + beta_leming_zorro * leming * zorro - beta_zorro_lobo * zorro * lobo - gamma_zorro * zorro
    dlobo_dt = alfa_lobo * lobo + beta_liebre_lobo * liebre * lobo + beta_zorro_lobo * zorro * lobo - gamma_lobo * lobo
    dreno_dt = alfa_reno * reno - gamma_reno * reno + consumo_flora[2] * pasto + consumo_flora[3] * arbusto
    dleming_dt = alfa_leming * leming - beta_leming_zorro * leming * zorro - gamma_leming * leming + consumo_flora[1] * musgo + consumo_flora[2] * pasto
    
    # Ecuaciones flora
    dliquen_dt = crecimiento_flora[0] * liquen - consumo_flora[0] * liebre * liquen
    dmusgo_dt = crecimiento_flora[1] * musgo - consumo_flora[1] * leming * musgo
    dpasto_dt = crecimiento_flora[2] * pasto - consumo_flora[2] * (liebre + reno + leming) * pasto
    darbusto_dt = crecimiento_flora[3] * arbusto - consumo_flora[3] * reno * arbusto
    dhierba_dt = crecimiento_flora[4] * hierba - consumo_flora[4] * hierba
    dflor_dt = crecimiento_flora[5] * flor - consumo_flora[5] * flor
    dsaxifraga_dt = crecimiento_flora[6] * saxifraga - consumo_flora[6] * saxifraga
    
    return [dliebre_dt, dzorro_dt, dlobo_dt, dreno_dt, dleming_dt, dliquen_dt, dmusgo_dt, dpasto_dt, darbusto_dt, dhierba_dt, dflor_dt, dsaxifraga_dt]

# Parámetros iniciales
params = {
    'crecimiento_fauna': [0.5, 0.1, 0.05, 0.4, 0.6],  # Liebre, zorro, lobo, reno, leming
    'depredacion': [0.02, 0.015, 0.01, 0.025],  # Liebre-zorro, liebre-lobo, zorro-lobo, leming-zorro
    'muerte_fauna': [0.1, 0.3, 0.2, 0.05, 0.15],  # Liebre, zorro, lobo, reno, leming
    'crecimiento_flora': [0.1, 0.15, 0.2, 0.25, 0.1, 0.05, 0.08],  # Líquen, musgo, pasto, arbusto, hierba, flor, saxífraga
    'consumo_flora': [0.01, 0.015, 0.02, 0.025, 0.01, 0.005, 0.008],  # Consumo por fauna
    'calentamiento': 0.3  # 30% de impacto del calentamiento
}

# Condiciones iniciales
estado_inicial = [20, 5, 2, 15, 30, 100, 80, 60, 40, 50, 20, 30]  # Poblaciones iniciales

# Tiempo (un día + algo más para ver efectos)
t = np.linspace(0, 48, 1000)  # 48 horas, 24 con sol de medianoche

# Resolvemos
solucion = odeint(ecosistema_tundra, estado_inicial, t, args=(params,))

# Extraemos resultados
fauna = solucion[:, :5]
flora = solucion[:, 5:]

# Graficamos fauna
plt.figure(figsize=(12, 6))
for i, nombre in enumerate(["Liebre", "Zorro", "Lobo", "Reno", "Leming"]):
    plt.plot(t, fauna[:, i], label=nombre)
plt.axvline(x=24, color='orange', linestyle='--', label="Fin del sol de medianoche")
plt.xlabel("Tiempo (horas)")
plt.ylabel("Población")
plt.title("Dinámica de Fauna en la Tundra")
plt.legend()
plt.grid(True)
plt.show()

# Graficamos flora
plt.figure(figsize=(12, 6))
for i, nombre in enumerate(["Líquenes", "Musgo", "Pasto", "Arbusto", "Hierba", "Flor", "Saxífraga"]):
    plt.plot(t, flora[:, i], label=nombre)
plt.axvline(x=24, color='orange', linestyle='--', label="Fin del sol de medianoche")
plt.xlabel("Tiempo (horas)")
plt.ylabel("Biomasa")
plt.title("Dinámica de Flora en la Tundra")
plt.legend()
plt.grid(True)
plt.show()