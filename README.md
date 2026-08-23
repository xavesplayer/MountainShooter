# 2D Space Shooter

A 2D space shooter game inspired by classic arcade-style games, where the player controls a spaceship moving through space while enemy ships approach from the right side of the screen.

The player must survive, destroy incoming enemies, and achieve the highest possible score.

> **Status:** 🚧 In Development

## About the Game

The project is a 2D arcade-style space shooter focused on simple and responsive gameplay.

The player controls a spaceship positioned on the left side of the screen and moves forward while enemy spaceships continuously appear from the right side.

Players can:

* Move the spaceship around the screen
* Shoot enemy spaceships
* Destroy incoming enemies
* Earn points through gameplay
* Save scores using a local database
* Play with background music

The project is still under active development, and new mechanics, improvements, and content are planned.

## Features

* 2D space shooter gameplay
* Player-controlled spaceship
* Enemy ships moving from right to left
* Shooting mechanics
* Collision detection
* Score system
* Local score persistence
* Background music
* Organized game code structure
* Modular project architecture

## Project Structure

```text
.
├── .vscode/
├── asset/
├── game_code/
├── raiz/
├── .gitignore
├── Untitled.mdj
├── main.py
└── requirements.txt
```

### Main Directories

**`asset/`**
Contains game assets such as images, sounds, music, and other resources.

**`game_code/`**
Contains the main game logic and gameplay-related classes.

**`raiz/`**
Contains supporting project components and resources.

**`main.py`**
Main entry point used to start the game.

**`requirements.txt`**
Contains the Python dependencies required to run the project.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/xavesplayer/<repository-name>.git
cd <repository-name>
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

On Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the game

```bash
python main.py
```

## Gameplay

The basic gameplay loop is centered around survival and scoring.

The player controls the spaceship and must destroy enemy ships before they reach the player.

Enemy ships continuously enter the screen from the right side, creating an increasingly challenging environment.

The score is stored locally, allowing the project to keep track of player performance between sessions.

## Score System

The game includes a local score persistence system.

Scores are stored in a local database rather than existing only during the current game session.

This allows the project to evolve toward features such as:

* High-score tables
* Persistent player records
* Score history
* Multiple game sessions
* Player statistics

## Audio

The game includes background music to improve the arcade-style experience.

Additional sound effects and audio improvements may be added as development continues.

## Development

This project is being developed as a personal software/game development project.

The main goals include practicing:

* Python development
* Object-oriented programming
* Game architecture
* State and event management
* Collision detection
* Database persistence
* File and asset management
* Software organization and refactoring

The codebase is being continuously refactored to improve readability, maintainability, and project structure.

## Roadmap

Planned improvements include:

* [ ] Improve enemy behavior
* [ ] Add different enemy types
* [ ] Improve player movement
* [ ] Add more weapons
* [ ] Add health/lives system
* [ ] Add explosions and visual effects
* [ ] Add more sound effects
* [ ] Improve the scoring system
* [ ] Create a high-score screen
* [ ] Improve menus and UI
* [ ] Add difficulty progression
* [ ] Improve animations
* [ ] Add additional levels
* [ ] Improve overall performance and code architecture

## Project Status

This game is **not finished yet**.

The current version represents an ongoing development process, with the core gameplay and project structure being progressively implemented and improved.

More features, balancing, visual improvements, and gameplay mechanics will be added over time.

## License

This project is currently intended for educational and personal development purposes.
