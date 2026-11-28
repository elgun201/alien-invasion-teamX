# Alien Invasion (Pygame)

A 2D arcade space-shooter built with Python and Pygame. Players pilot a starship along the bottom of the screen to defend against descending rows of an alien fleet, with life tracking and a **Try Again** restart screen upon Game Over.

## Project Structure

```text
alien-invasion/
├── alien_invasion.py     # Main entry point and 60 FPS game loop
├── settings.py           # Screen dimensions, colors, speeds, lives, and fleet settings
├── ship.py               # Player Ship sprite class and movement
├── bullet.py             # Bullet sprite class and upward projectile logic
├── alien.py              # Alien sprite class, edge detection, and horizontal movement
├── game_stats.py         # Player lives and active/game-over state tracking
├── button.py             # Clickable "Try Again" button UI component
├── game_functions.py     # Event handling, fleet generation, collisions, and rendering
├── ship.png              # Player spaceship sprite asset
├── alien.png             # Alien sprite asset
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the game from the root directory:
   ```bash
   python alien_invasion.py
   ```

## Controls

| Key / Input | Action |
| :--- | :--- |
| **Left Arrow (`←`)** | Move ship left |
| **Right Arrow (`→`)** | Move ship right |
| **Spacebar** | Fire bullet |
| **Left Click (`Try Again`)** | Restart game after Game Over |
| **`Q`** or Window **`X`** | Quit game |
