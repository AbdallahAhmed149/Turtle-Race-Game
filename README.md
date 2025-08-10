# Turtle Race Game 🐢🏁

Welcome to **Turtle Race**, a fun and interactive Python game built using the `turtle` module! 🐢 Bet on one of three colorful turtles (Red, Blue, or Green) and watch them race across the screen to see if you can predict the winner! 🎉 This game combines simple graphics, randomization, and user interaction for an exciting experience.

## Features ✨
- **Colorful Turtles**: Three turtles, each with a unique color (Red, Blue, Green), race to the finish line. 🟥🟦🟩
- **User Betting**: Place your bet by choosing a turtle color before the race starts. 🤔
- **Randomized Movement**: Turtles move forward by random distances, making every race unpredictable! 🎲
- **Interactive UI**: User-friendly input prompts and clear result displays with vibrant backgrounds. 🖥️
- **Error Handling**: Invalid bet inputs are caught with a friendly error message. 🚫
- **Executable File**: Packaged as a standalone `Turtle_Race.exe` for easy play without Python installation. 💾

## How to Play 🎮
1. Run the `Turtle_Race.exe` file (or `Turtle_Race.py` if using Python).
2. A prompt will ask you to bet on a turtle by entering its color: `Red`, `Blue`, or `Green`.
3. Watch the turtles race across the screen! 🐢💨
4. When a turtle crosses the finish line:
   - **Win**: If your chosen turtle wins, the background turns green with a "You Win!" message. 🏆
   - **Lose**: If your turtle loses, the background turns red with a "You Lose!" message. 😔
5. Click anywhere on the screen to close the game.

## Installation and Setup 🛠️
### Option 1: Run the Executable
- Download the `Turtle_Race.exe` file from the [Releases](https://github.com/your-username/turtle-race/releases) section.
- Double-click to launch the game. No Python installation required! 🚀

### Option 2: Run the Python Script
- Ensure you have Python 3.x installed with the `turtle` module (included in standard Python).
- Clone or download this repository:
  ```bash
  git clone https://github.com/your-username/turtle-race.git
  ```

## Building the Executable
The `Turtle_Race.exe` was created using PyInstaller. To build it yourself:
1. Install PyInstaller: `pip install pyinstaller`
2. Run the command: pyinstaller `Turtle_Race.spec`
3. Find the executable in the `dist` folder.

## Files 📂
- `Turtle_Race.py`: The main Python script for the game.
- `Turtle_Race.spec`: PyInstaller specification file to generate the executable.

## Requirements 🖥️
- For the `.py` file: Python 3.x with the `turtle` and `random` modules (included in standard Python).
- For the `.exe` file: No additional requirements; works on Windows.

## Contributing 🤝
Feel free to fork this repository, make improvements, and submit pull requests! Ideas for enhancements include:
- Adding more turtles or colors.
- Implementing a scoring system.
- Adding sound effects or animations.

## License 📜
This project is licensed under the MIT `LICENSE`. See the LICENSE file for details.
Enjoy the race, and may your turtle be the fastest! 🐢⚡
