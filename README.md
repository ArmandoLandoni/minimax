# 🐱🐭 Minimax: Gato vs Ratón

Simulación de un juego en tablero donde un **gato** intenta atrapar a un **ratón**, mientras el ratón intenta sobrevivir cierta cantidad de turnos.

El proyecto implementa el algoritmo **Minimax con poda Alpha-Beta**, permitiendo que ambos agentes tomen decisiones inteligentes.

---

## 📌 Descripción

* El juego se desarrolla en un tablero de **8x8**.
* El **ratón (R)** intenta escapar durante un número limitado de turnos.
* El **gato (G)** intenta alcanzarlo.
* Ambos pueden moverse en 4 direcciones:

  * Arriba
  * Abajo
  * Izquierda
  * Derecha

---

## 🧠 Inteligencia Artificial

Se utiliza:

* Algoritmo **Minimax**
* Optimización con **poda Alpha-Beta**
* Heurística basada en **distancia Manhattan**

Cuanto mayor es la distancia entre el gato y el ratón:

* ✅ Mejor para el ratón
* ❌ Peor para el gato

---

## ⚙️ Configuración

Puedes modificar fácilmente estos parámetros en el código:

```python
tamanho_tablero = 8          # Tamaño del tablero
turnos_para_escapar = 20     # Turnos que el ratón debe sobrevivir
turnos_random = 3            # Turnos iniciales aleatorios
profundidad_minimax = 3      # Profundidad del algoritmo
```

---

## ▶️ Ejecución

1. Clona el repositorio:

```bash
git clone https://github.com/tu-usuario/minimax.git
```

2. Ejecuta el programa:

```bash
python main.py
```

---

## 🕹️ Cómo funciona

1. Se generan posiciones aleatorias para el gato y el ratón.
2. Durante los primeros turnos, ambos se mueven de forma aleatoria.
3. Luego:

   * El ratón usa Minimax para **maximizar la distancia**
   * El gato usa Minimax para **minimizar la distancia**
4. El juego termina cuando:

   * 🐱 El gato atrapa al ratón
   * 🐭 El ratón sobrevive todos los turnos

---

## 📊 Heurística

Se usa la **distancia Manhattan**:

```python
abs(fila1 - fila2) + abs(col1 - col2)
```

---

## 🚀 Objetivo del proyecto

Este proyecto es ideal para:

* Aprender **Minimax y Alpha-Beta**
* Entender IA en juegos
* Practicar lógica y estructuras en Python

---

## 🧑‍💻 Autor

Armando Landoni
