import numpy as np

# --- 1. Generación del Dataset ---
# Creamos todas las combinaciones posibles de 0s y 1s para 4 entradas
# (0=pulsador no presionado, 1=pulsador presionado)
entradas = np.array(np.meshgrid(*[[0,1]]*4)).T.reshape(-1,4)

# Definimos las salidas esperadas según nuestra lógica:
# el LED se enciende (1) si la suma de pulsadores activos es 2 o más,
# de lo contrario, se apaga (0).
salidas_esperadas = np.where(np.sum(entradas, axis=1) >= 2, 1, 0)

# --- 2. Inicialización del Perceptrón ---
np.random.seed(42) # Fija la semilla para resultados reproducibles
pesos = np.random.uniform(-0.5, 0.5, 4) # Pesos iniciales aleatorios para cada pulsador
sesgo = 0.0 # Sesgo inicial
tasa_aprendizaje = 0.1 # Factor que controla qué tan rápido aprende el perceptrón
max_epocas = 100 # Número máximo de rondas de entrenamiento
aprendido_correctamente = False

# --- 3. Entrenamiento del Perceptrón ---
print("Iniciando entrenamiento del perceptrón...")
for epoca in range(max_epocas):
    errores_en_esta_epoca = 0
    for i in range(len(entradas)):
        # Calculamos la "activación" del perceptrón
        # Es la suma de (entrada * peso) para cada pulsador, más el sesgo
        suma_ponderada = np.dot(entradas[i], pesos) + sesgo
        
        # Función de activación (escalón): si la suma es >= 0, la salida es 1 (LED ON),
        # de lo contrario, la salida es 0 (LED OFF).
        salida_predicha = 1 if suma_ponderada >= 0 else 0
        
        # Si la predicción no coincide con lo esperado, ajustamos los pesos y el sesgo
        if salida_predicha != salidas_esperadas[i]:
            errores_en_esta_epoca += 1
            # Calculamos el "error" y lo usamos para ajustar
            error = salidas_esperadas[i] - salida_predicha
            pesos += tasa_aprendizaje * error * entradas[i]
            sesgo += tasa_aprendizaje * error
    
    # Si no hubo errores en esta época, el perceptrón ha aprendido la función
    if errores_en_esta_epoca == 0:
        aprendido_correctamente = True
        print(f"¡Perceptrón aprendido en la época {epoca + 1}!")
        break
    
    print(f"Época {epoca + 1}: Errores = {errores_en_esta_epoca}")

# --- 4. Exportar Parámetros Obtenidos ---
print("\n--- Resultados del Entrenamiento ---")
print(f"Pesos finales aprendidos: {pesos}")
print(f"Sesgo final aprendido: {sesgo}")
print(f"¿El perceptrón aprendió la función?: {aprendido_correctamente}")

# --- 5. Validación Final (Opcional) ---
print("\n--- Validación de Predicciones ---")
for i in range(len(entradas)):
    suma_ponderada_final = np.dot(entradas[i], pesos) + sesgo
    prediccion_final = 1 if suma_ponderada_final >= 0 else 0
    print(f"Entrada: {entradas[i]}, Esperado: {salidas_esperadas[i]}, Predicho: {prediccion_final}")
    assert prediccion_final == salidas_esperadas[i], "¡Error en la validación final!"
print("Todas las predicciones son correctas.")
