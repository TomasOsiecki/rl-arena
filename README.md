# TurnFight-RL

Un juego de combate por turnos minimalista implementado en Python.  
El objetivo es proveer un entorno simple y extensible que pueda usarse tanto para jugar de forma interactiva como para entrenar agentes de **Reinforcement Learning (RL)**.

---

## 🎮 Descripción del juego
- Dos entidades (Jugador y Enemigo) se enfrentan en un combate por turnos.  
- Acciones disponibles:
  - **Atacar**: inflige daño al oponente.
  - **Defender**: reduce el daño recibido en el próximo turno.
  - **Curar**: recupera puntos de vida.  
- El juego termina cuando la vida de una de las entidades llega a 0.

---

## 📂 Estructura del proyecto

turnfight-rl/
│
├── entities.py # Clase base Entity para jugadores y enemigos
├── player.py # Clase Player que hereda de Entity
├── enemy.py # Clase Enemy que hereda de Entity
├── game.py # Clase Game que orquesta los turnos
│
├── main.py # Punto de entrada para jugar una partida simple
│
├── tests/ # Pruebas unitarias del juego
│
├── README.md # Este archivo
└── requirements.txt # Dependencias del proyecto


---


### 🔹 Responsabilidad de los módulos

- **entities.py**
  - Define la clase base `Entity` con puntos de vida, defensa y acciones básicas (`take_damage`, `heal`, `activate_defense`).
  - Define `Player`, que maneja la elección de acciones del usuario.
  - Define `Enemy`, que delega la elección de acciones a una estrategia pluggable (`EnemyStrategy`).

- **enemy_strategy.py**
  - Define la clase abstracta `EnemyStrategy`.
  - Contiene estrategias concretas como `RandomStrategy` y `SimpleHeuristicStrategy`.

- **turn.py**
  - La clase `Turn` maneja toda la lógica de un solo turno.
  - Resuelve las acciones del jugador y del enemigo y aplica los efectos correspondientes.

- **game.py**
  - La clase `Game` gestiona el loop principal del juego.
  - Utiliza `Turn` para jugar cada turno y verifica las condiciones de victoria.

- **main.py**
  - Punto de entrada para jugar el juego.
  - Instancia `Player` y `Enemy` con su estrategia y ejecuta el loop principal del juego.
