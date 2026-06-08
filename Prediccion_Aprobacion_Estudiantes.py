import numpy as np  

def sigmoid(x):
    return 1/(1 + np.exp(-x))

horas = 5
asistencia = 80
tareas = 70

pesos = np.array([0.5, 0.2, 0.3])

entrada = np.array([horas, asistencia, tareas])

#calcula el producto de "entrada" y "pesos": (5 x 0.5) + (80 x 0.2) + (70 x 0.3) = 39.5 (%=BRUTO)
suma = np.dot(entrada, pesos) 

#pasa el resultado por la funcion sigmoid = suma es la variable x
salida = sigmoid(suma)

print(salida)