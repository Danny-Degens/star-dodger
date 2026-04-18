# Gravity Jump! - A physics-based jumping platformer.

This game, "Gravity Jump!", is a reaction-based puzzle that requires timing and physics intuition. The player controls a character that must jump across a sequence of floating platforms, avoiding gaps and falling into the abyss.

## Features
- **Canvas-Based Gameplay:** Utilizes HTML Canvas for smooth, performance-heavy drawing.
- **Basic Physics Simulation:** Includes gravity and jump velocity modeling.
- **Procedural Level Generation:** Platforms are spawned randomly, creating varying challenges.
- **Interactive Controls:** Supports both button click and keyboard spacebar input.

## How to Play
1. Click "Jump" or press the SPACEBAR.
2. The goal is to jump from one platform to the next, maximizing your survival distance.
3. The game ends when you fall too far below the main ground level.
4. Score increases for successful jumps/landings on platforms.

## Technical Notes
This project uses vanilla JavaScript and the Canvas API for its core game loop (`setInterval` function). This architecture provides excellent performance for real-time simulations and is highly contained within a single `index.html` file for maximum simplicity in deployment. The platform generation logic ensures an escalating difficulty curve.