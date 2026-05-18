# GAME NAME: Arc Attack Chronicles: CSE1202 Edition

## Github Repository
https://github.com/TaricoHenry/CSE1202-project

## COURSE INFORMATION
- COURSE CODE: CSE1202
- COURSE TITLE: Mathematics and Statistics for Computer Science
- LECTURERS: Miss Alicia Grant and Sir Roland Daynauth

## GROUP MEMBERS

- Tarico Henry (1057554)
- Jaquiza Chase (1058084)
- Delon Porter (1059704)

## GAME IDEA

This is a game put together for the CSE1202 project, this game is a bullet focused game.

## GAMEPLAY LOOP

The player has control of a cannon and then control the angle and power of the the cannon and tries to hit a target.

Note: There are obstacles in between the cannon and the target

## CSE1202 TOPICS FEATURED IN THIS GAME

### Geometry and Trigonometry

## Measure of Angles – Radians and Degrees

Trigonomertry - this is used get the fire power divided into the horizontal and vertial components

vertical component:

```text
vx = power * cos(angle)
vy = -power * sin(angle)
```

## Conversion between radians and degrees

Note: The angle starts in degrees as that is easier to understand, however, due to the fact the the math library in python expects radians, the angles need to be converted to radians.

### Calculus

## Differentiability

We need to calculate the movement over time. This is the rate of change of one thing in respect to another which is the core conecpt of differentiation

The bullet from the cannon has three main component position, velocity and acceleration.

The accelearation due to gravity changes the bulllet's vertical component on every frame in this gameplay loop

```text
x += vx * DeltaTime
y += vy * DeltaTime
```

We had to use delta time as the movement of the bullet relies on the change of time rather than change in frames. Using the number of frames rather than time is far harder and less reliable.

## HOW TO RUN THIS GAME

1. Open your terminal can cd  to game directory
2. Install all requirements via `pip install requirements -r`
3. Run the game via `python main.py`
4. Have the best time ever
