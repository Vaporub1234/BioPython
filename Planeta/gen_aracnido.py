import numpy as np
import random

class DNA():
    def __init__(self, n_traits=5, mutation_rate=0.1, n_individuals=50, n_selection=10, n_generations=100, verbose=True):
        self.n_traits = n_traits  # 5 rasgos: fotopigmentos, metabolismo, tamaño, resistencia, reproducción
        self.mutation_rate = mutation_rate
        self.n_individuals = n_individuals
        self.n_selection = n_selection
        self.n_generations = n_generations
        self.verbose = verbose
        # Datos de Trappist-1
        self.star_luminosity = 0.000522  # Baja luminosidad
        self.star_temp = 2550  # Kelvin
        self.environment = "dark_side"  # Lado oscuro y frío 

    def create_individual(self):
        # Individuo con valores iniciales entre 0 y 1
        individual = [random.uniform(0, 1) for _ in range(self.n_traits)]
        return individual

    def create_population(self):
        # Población inicial
        population = [self.create_individual() for _ in range(self.n_individuals)]
        return population
    
    def fitness(self, individual):
        # Evalúa adaptación al lado oscuro
        foto, metab, tam, res, rep = individual
        
        # Fotopigmentos: óptimo en infrarrojo puro (1.0)
        foto_score = 1 - abs(foto - 1.0)  
        # Metabolismo: favorece quimiosíntesis (bajo), pequeño bono por fotosíntesis IR
        metab_score = (1 - metab) * 0.8 + (foto * metab * self.star_luminosity * 100) * 0.2
        # Tamaño: óptimo en 0.5 (mediano)
        tam_score = 1 - abs(tam - 0.5)  
        # Resistencia térmica: esencial, óptimo en 1.0
        res_score = res  
        # Reproducción: óptimo moderado (0.4) por recursos escasos
        rep_score =1 - abs(rep - 0.4)
        
        # Puntuación total
        return foto_score * metab_score * tam_score * res_score * rep_score
    
    def selection(self, population):

        scores = [(self.fitness(ind), ind) for ind in population]
        scores = [ind for _, ind in sorted(scores, key=lambda x: x[0], reverse=True)]
        return scores[:self.n_selection]
    
    def reproduction(self, population, selected):
        
        for i in range(len(population)):
            point = random.randint(1, self.n_traits - 1)
            father = random.sample(selected, 2)
            population[i][:point] = father[0][:point]
            population[i][point:] = father[1][point:]
        return population
    
    def mutation(self, population):
        # Mutación 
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
        print('Resultado final - Umbracrystallus trappistii:')
        print(f'Mejor fitness: {self.fitness(final_best):.4f}')
        print(f'Mejor organismo: {final_best}')
        return final_best, best_fitness_history

def main():
    # Configuración para los Arácnidos Cristalinos
    model = DNA(
        n_traits=5, 
        mutation_rate=0.05, 
        n_individuals=50, 
        n_selection=10, 
        n_generations=200,  # Más generaciones para convergencia
        verbose=True
    )
    best_organism, fitness_history = model.run_geneticalgo()
    
    # Interpretación biológica
    print("\nInterpretación biológica de Umbracrystallus trappistii:")
    print(f"Fotopigmentos: {best_organism[0]:.2f} (0 = visible, 1 = infrarrojo puro)")
    print(f"Metabolismo: {best_organism[1]:.2f} (0 = quimiosíntesis, 1 = fotosíntesis IR)")
    print(f"Tamaño: {best_organism[2]:.2f} (0 = pequeño, 1 = grande)")
    print(f"Resistencia térmica: {best_organism[3]:.2f} (0 = baja, 1 = alta)")
    print(f"Reproducción: {best_organism[4]:.2f} (0 = lenta, 1 = rápida)")

if __name__ == '__main__':
    main()