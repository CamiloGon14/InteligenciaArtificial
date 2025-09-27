// Pines de los pulsadores
const int pulsador1 = 2;
const int pulsador2 = 3;
const int pulsador3 = 4;
const int pulsador4 = 5;

// Pines de los LEDs
const int led1 = 8;
const int led2 = 9;

// Pesos finales del entrenamiento
float w1 = 0.0;
float w2 = -1.0;
float w3 = 1.0;
float w4 = -1.0;

// Bias
float bias = -2.0;

void setup() {
  // Configurar pulsadores como entradas con pull-up interno
  pinMode(pulsador1, INPUT_PULLUP);
  pinMode(pulsador2, INPUT_PULLUP);
  pinMode(pulsador3, INPUT_PULLUP);
  pinMode(pulsador4, INPUT_PULLUP);

  // Configurar LEDs como salidas
  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);
}

void loop() {
  // Leer entradas (0 = no presionado, 1 = presionado)
  int x1 = digitalRead(pulsador1) == LOW ? 1 : 0;
  int x2 = digitalRead(pulsador2) == LOW ? 1 : 0;
  int x3 = digitalRead(pulsador3) == LOW ? 1 : 0;
  int x4 = digitalRead(pulsador4) == LOW ? 1 : 0;

  // Calcular salida del perceptrón
  float suma = w1 * x1 + w2 * x2 + w3 * x3 + w4 * x4 + bias;

  // Activar LEDs según el resultado
  if (suma > 0) {
    digitalWrite(led1, HIGH);
    digitalWrite(led2, LOW);
  } else {
    digitalWrite(led1, LOW);
    digitalWrite(led2, HIGH);
  }

}
