import numpy as np
import random

class DNA():
    def __init__(self, n_traits=5, mutation_rate=0.15, n_individuals=50, n_selection=10, n_generations=200, verbose=True):
        self.n_traits = n_traits  # 5 rasgos: fotopigmentos, metabolismo, tamaño, resistencia, reproducción
        self.mutation_rate = mutation_rate
        self.n_individuals = n_individuals
        self.n_selection = n_selection
        self.n_generations = n_generations
        self.verbose = verbose
        # Datos de Trappist-1
        self.star_luminosity = 0.000522  # Baja luminosidad
        self.star_temp = 2550  # Kelvin
        self.environment = "sunset_zone"  # Zona crepuscular con luz tenue y viento

    def create_individual(self):
        # Individuo con valores iniciales entre 0 y 1
        individual = [random.uniform(0, 1) for _ in range(self.n_traits)]
        return individual

    def create_population(self):
        # Población inicial
        population = [self.create_individual() for _ in range(self.n_individuals)]
        return population
    
    def fitness(self, individual):
        # Evalúa adaptación a la zona crepuscular de Trappist-1 para murciélagos termofílicos
        foto, metab, tam, res, rep = individual
        
        # Fotopigmentos: óptimo en infrarrojo alto (0.9) para alas fractales
        foto_score = 0.8 + 0.2 * (1 - abs(foto - 0.9))  
        # Metabolismo: termo-quimiosíntesis (~0.4) con bono térmico
        metab_score = 0.7 + 0.3 * (1 - abs(metab - 0.4)) + (res * self.star_temp / 2550) * 0.1
        # Tamaño: óptimo en mediano-grande (0.6) para cuerpo inflado
        tam_score = 0.7 + 0.3 * (1 - abs(tam - 0.6))  
        # Resistencia térmica: muy alta (~0.9) por gradientes térmicos
        res_score = 0.7 + 0.3 * (1 - abs(res - 0.9))  
        # Reproducción: moderada (~0.6) con crías flotantes
        rep_score = 0.7 + 0.3 * (1 - abs(rep - 0.6)) 
        
        # Suma para más diversidad, normalizada
        return (foto_score + metab_score + tam_score + res_score + rep_score) / 5
    
    def selection(self, population):
        # Selecciona los mejores individuos
        scores = [(self.fitness(ind), ind) for ind in population]
        scores = [ind for _, ind in sorted(scores, key=lambda x: x[0], reverse=True)]
        return scores[:self.n_selection]
    
    def reproduction(self, population, selected):
        # Cruce entre padres seleccionados
        for i in range(len(population)):
            point = random.randint(1, self.n_traits - 1)
            father = random.sample(selected, 2)
            population[i][:point] = father[0][:point]
            population[i][point:] = father[1][point:]
        return population
    
    def mutation(self, population):
        # Mutación suave
        for i in range(len(population)):
            if random.random() <= self.mutation_rate:
                point = random.randint(0, self.n_traits - 1)
                new_value = population[i][point] + random.uniform(-0.1, 0.1)
                population[i][point] = max(0, min(1, new_value))
        return population
    
    def run_geneticalgo(self):
        population = self.create_population()
        best_fitness_history = []

        for i in range(self.n_generations):
            selected = self.selection(population)
            population = self.reproduction(population, selected)
            population = self.mutation(population)
            
            best_fitness = max(self.fitness(ind) for ind in population)
            best_fitness_history.append(best_fitness)
            best_individual = max(population, key=self.fitness)
            
            if self.verbose and i % 10 == 0:  # Mostrar cada 10 generaciones
                print(f'___________')
                print(f'Generación: {i}')
                print(f'Mejor fitness: {best_fitness:.4f}')
                print(f'Mejor individuo: {best_individual}')
                print()

        final_best = max(population, key=self.fitness)
        print('Resultado final - Chiroptera trappistii:')
        print(f'Mejor fitness: {self.fitness(final_best):.4f}')
        print(f'Mejor organismo: {final_best}')
        return final_best, best_fitness_history

def main():
    # Configuración para Chiroptera trappistii
    model = DNA(
        n_traits=5, 
        mutation_rate=0.15,  # Aumentado para más diversidad
        n_individuals=50, 
        n_selection=10, 
        n_generations=200,  # Más generaciones para convergencia
        verbose=True
    )
    best_organism, fitness_history = model.run_geneticalgo()
    
    # Interpretación biológica
    print("\nInterpretación biológica de Chiroptera trappistii:")
    print(f"Fotopigmentos: {best_organism[0]:.2f} (0 = visible, 1 = infrarrojo puro)")
    print(f"Metabolismo: {best_organism[1]:.2f} (0 = quimiosíntesis, 1 = fotosíntesis IR)")
    print(f"Tamaño: {best_organism[2]:.2f} (0 = pequeño, 1 = grande)")
    print(f"Resistencia térmica: {best_organism[3]:.2f} (0 = baja, 1 = alta)")
    print(f"Reproducción: {best_organism[4]:.2f} (0 = lenta, 1 = rápida)")

if __name__ == '__main__':
    main()     