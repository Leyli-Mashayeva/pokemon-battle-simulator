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

## 🔧 Game Mechanics

### Type Advantages
* Water > Fire (80% chance for 2x damage)
* Fire > Grass (80% chance for 2x damage)
* Grass > Water (80% chance for 2x damage)
* Bug > Normal (80% chance for 2x damage)
* Normal > Bug (80% chance for 2x damage)

### Evolution Path
* Bulbasaur → Ivysaur → Venusaur
* Charmander → Charmeleon → Charizard
* Squirtle → Wartortle → Blastoise
* Caterpie → Metapod → Butterfree
* Weedle → Kakuna → Beedrill
* Pidgey → Pidgeotto → Pidgeot

### Damage Calculation
* Physical Attack: 75-100% of base attack
* Elemental Attack: 50-100% of base attack with type advantages
* Critical Hits: Double damage on successful type match

## Key Algorithms
* Random damage calculation with modifiers
* Elemental advantage probability (80% success rate)
* Evolution progression system
* Real-time data tracking

## 🛠️ Technologies Used
* Python 3.x – Core programming
* Tkinter – GUI development
* Matplotlib – Data visualization
* Pandas – Data handling and Excel export
* PIL (Pillow) – Image processing
* CSV Module – Pokémon data management

## ⚠️ Important Notes
* Pokémon names and concepts are trademarks of Nintendo
* This project is for educational purposes only
* Images are not included due to copyright restrictions
* Use free alternative images or create your own

## 👨‍🎓 About
Developed as a university project to demonstrate OOP principles, GUI development, and data visualization in Python.