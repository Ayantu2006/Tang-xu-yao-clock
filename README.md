# Real-Time Analog Clock Using Python

## Project Overview

The Real-Time Analog Clock is a graphical application developed using Python's built-in `turtle` and `datetime` modules.

The project displays a realistic analog clock that automatically updates according to the computer's current time. It includes hour, minute, and second hands, along with the current date and weekday.

The clock uses Python Turtle Graphics to draw the clock face, numbers, clock hands, and other visual elements.

## Project Objectives

- Develop a real-time analog clock using Python.
- Display the current system time accurately.
- Create animated hour, minute, and second hands.
- Display the current date and weekday.
- Practice Python functions and modular programming.
- Understand graphical programming using the Turtle module.

## Features

### 1. Analog Clock Face

- Displays a circular clock face.
- Includes 60 tick marks around the clock.
- Highlights major hour markers.
- Displays the numbers 12, 3, 6, and 9.

### 2. Real-Time Clock Hands

- Displays three clock hands: hour, minute, and second.
- Each hand moves according to the current system time.
- Updates automatically every 50 milliseconds.

### 3. Current Time

- Retrieves the current time using Python's `datetime` module.
- Calculates the correct position of each clock hand.
- Includes microsecond precision for smooth second-hand movement.

### 4. Weekday Display

- Displays the current weekday in Chinese.
- Automatically changes according to the current date.

### 5. Date Display

Displays the current date in the following format:

```text
2026年12月30日
```

- Automatically updates according to the system date.

### 6. Graphical Interface

- Uses Python Turtle Graphics.
- Displays a white background.
- Provides a simple and clean clock interface.
- Updates the clock without repeatedly redrawing the entire clock face.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| Turtle | Drawing and graphical interface |
| Datetime | Retrieving current date
Developed using Python 3, Turtle Graphics, and Datetime.
## Debugging

During the development of the Real-Time Analog Clock, several issues were checked and corrected to ensure the clock worked properly.

- **Clock Hand Movement:** Checked the angle calculations to make sure the hour, minute, and second hands pointed to the correct positions.
- **Time Updating:** Verified that `startTick()` and `turtle.ontimer()` updated the clock automatically.
- **Date and Weekday:** Checked the date format and Chinese weekday display.
- **Clock Display:** Checked the Turtle graphics window and corrected drawing and positioning issues.
- **Program Execution:** Checked Python syntax, function names, and indentation to prevent runtime errors.

After debugging, the clock was tested to ensure that the hands moved correctly and the current date and weekday were displayed properly.


