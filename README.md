# Arduino RC Car

A keyboard-controlled Arduino RC car driven via Python serial communication. 

> **Note:** You may need to change line 5 of `python-code.py` (`SERIAL_PORT = 'COM5'`) to `'COM4'` or whichever COM port your Arduino is connected to.

## Controls
* **W:** Activate pins 9 and 10 (Drive forward)
* **A:** Activate pin 10 (Turn right / left motor)
* **D:** Activate pin 9 (Turn left / right motor)

## Setup & Wiring

1. **Wire the left motor** to digital **pin 10**.
2. **Wire the right motor** to digital **pin 9**.
3. **Upload the firmware:** Open `arduino-code.ino` in the Arduino IDE, upload it to your board, and close the editor (so the COM port isn't busy).
4. **Configure the port:** Open `python-code.py` and change `SERIAL_PORT = 'COM5'` on line 5 to match your Arduino's COM port.
5. **Run the controller:** Execute `python-code.py` and use W, A, and D to drive.
> **Note:** You may alternatively use https://ohio-pink-psi.vercel.app/. 

### Wiring Diagram
*If you aren't experienced with wiring, use the diagram below as a reference (Image by IMyourZestyAhhMomD00de):*

![Arduino car](screenshot.png)
