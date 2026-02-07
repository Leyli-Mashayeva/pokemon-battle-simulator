# ⚔️ Pokémon Battle Simulator

An interactive turn-based Pokémon battle game with GUI, evolution mechanics, and real-time data visualization. Features two-player gameplay with elemental strengths/weaknesses and statistical analysis.

![Game Screenshot](screenshot1.png)
![Screenshot](screenshot2.png)
![Screenshot](screenshot3.png)

## 🎮 Features

- **Two-Player Battle System** – Turn-based combat between two Pokémon
- **Elemental Mechanics** – Fire/Water/Grass/Bug/Normal type advantages
- **Evolution System** – Pokémon evolve after winning battles
- **Real-time Statistics** – Health bars and damage tracking
- **Data Visualization** – Matplotlib graphs showing battle analytics
- **GUI Interface** – Tkinter-based graphical user interface
- **Battle Logging** – Excel export of all battle data

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher
- pip package manager

## How to Play
1. Player 1 selects a Pokémon from the list
2. Player 2 selects a Pokémon
3. Battle begins with Player 1's turn
4. Choose attack type: Physical or Elemental
5. Alternate turns until one Pokémon faints
6. Winner's Pokémon evolves to next level
7. First to 3 wins becomes champion

## Game Mechanics

### Elemental System
* 🔥 Fire > 🌿 Grass
* 🌿 Grass > 💧 Water
* 💧 Water > 🔥 Fire
* 🐛 Bug = ⚪ Normal (balanced)

### Evolution System
Each Pokémon has 3 evolution levels:
1. Level 1: Base form (e.g., Bulbasaur)
2. Level 2: First evolution (e.g., Ivysaur)
3. Level 3: Final form (e.g., Venusaur)

### Damage Calculation
* Physical Attack: 75-100% of base attack
* Elemental Attack: 50-100% of base attack with type advantages
* Critical Hits: Double damage on successful type match

## Key Algorithms
* Random damage calculation with modifiers
* Elemental advantage probability (80% success rate)
* Evolution progression system
* Real-time data tracking

# ⚠️ Important Notes
* Pokémon names and concepts are trademarks of Nintendo
* This is an educational project, not for commercial use
* Images are not included due to copyright restrictions
* Use free alternative images or create your own