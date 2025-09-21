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

## 🧩 Modelo de clases inicial
- **Entity (abstracta)**  
  Clase base con atributos y métodos comunes:
  - `vida`, `vida_max`, `defendiendo`
  - `recibir_daño()`, `curar()`, `activar_defensa()`

- **Player (hereda de Entity)**  
  Controlado por el usuario (o por un agente RL).

- **Enemy (hereda de Entity)**  
  Controlado automáticamente con reglas simples o al azar.

- **Game**  
  Maneja el loop de turnos, chequea el estado del juego y define el ganador.

---
