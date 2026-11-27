<h1 align="center">Ball Animation Game</h1>

<p align="center">
  An interactive bouncing-ball playground built with Python and Pygame.
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#controls">Controls</a> ·
  <a href="#project-structure">Structure</a> ·
  <a href="#development">Development</a>
</p>

## Overview

Choose a size and a color to create a ball, then start or pause the animation. Each ball moves independently and bounces off the edges of the drawing area. The project demonstrates event handling, reusable UI components, and basic motion in a desktop application.

- Three ball sizes and three colors.
- Start, stop, reset, and speed controls.
- A 1200 × 800 window with a separate control panel.
- A frame-limited animation loop.

## Quick start

Use Python 3.11 or later and a desktop environment.

```bash
git clone https://github.com/zeynepzehrakocaturk/BallAnimationGame.git
cd BallAnimationGame
python -m venv .venv
```

Activate the virtual environment:

| Platform | Command |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| macOS / Linux | `source .venv/bin/activate` |

```bash
python -m pip install -r requirements.txt
python -m ball_animation
```

## Controls

| Control | Action |
| --- | --- |
| Size circle | Select a ball radius |
| Color square | Select a ball color; completing both selections creates a ball |
| **START** | Start or resume all balls |
| **STOP** | Pause the animation |
| **RESET** | Clear all balls and pending selections |
| **SPEED UP** | Increase the speed of existing balls |
| Window close button | Exit |

The application starts with an empty drawing area. A ball is created as soon as both a size and a color have been selected. Balls bounce against the window boundaries; ball-to-ball collisions are not implemented.

## Project structure

| Path | Responsibility |
| --- | --- |
| `ball_animation/__main__.py` | Package entry point |
| `ball_animation/main.py` | Window, event loop, selection state, and rendering |
| `ball_animation/ball.py` | Ball movement and boundary collisions |
| `ball_animation/button.py` | Text, size, and color buttons |
| `ball_animation/config.py` | Colors, dimensions, and speed settings |
| `tests/` | Motion and reset regression tests |
| `requirements.txt` | Pygame dependency |

## Development

```bash
python -m unittest discover -s tests -v
python -m compileall -q ball_animation
```

Tests use a dummy SDL video driver and do not require a visible window. To check the interface manually, create several balls, pause and resume them, increase their speed, reset the scene, and close the window.
