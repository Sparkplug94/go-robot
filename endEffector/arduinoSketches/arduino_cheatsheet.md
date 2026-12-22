# Arduino cheatsheet (Nano Every)

```cpp
void setup() { /* runs once */ }
void loop()  { /* runs forever */ }
```

| Do                                | Code                                                                    | Src |
| --------------------------------- | ----------------------------------------------------------------------- | --- |
| Pin as output / input             | `pinMode(3, OUTPUT);` · `pinMode(2, INPUT_PULLUP);`                     | [4] |
| On / off                          | `digitalWrite(3, HIGH);` · `digitalWrite(3, LOW);`                      | [4] |
| Read a pin                        | `digitalRead(2)` → `HIGH`/`LOW` (pull-up: pressed = `LOW`)              | [4] |
| PWM (pins 3, 5, 6, 9, 10; 976 Hz) | `analogWrite(3, 128);` (0 = off … 255 = on)                             | [6] |
| Analog in (A0–A7)                 | `analogRead(A0)` → 0–1023 (10 bit, 0–5 V)                               | [5] |
| Wait                              | `delay(500);` (ms)                                                      | [4] |
| Talk to laptop (USB)              | `Serial.begin(9600);` · `Serial.println("hi");` · `Serial.read()`       | [3] |
| Serial on RX/TX pins              | `Serial1.begin(9600);`                                                  | [3] |
| I²C / SPI                         | `#include <Wire.h>` `Wire.begin();` · `#include <SPI.h>` `SPI.begin();` | [4] |
| Upload                            | Tools → Board → Arduino Nano Every · Tools → Port → `usbmodem…` · →     | [1] |

*In code a pin is its number: board label `D3` → `3`. `D3` isn't defined for this board [3]; `A0`–`A7`, `SDA`, `SCL`, `LED_BUILTIN` are.*

| #   | Label  | In code                    | Chip pin          | Can do                        | This project        |
| --- | ------ | -------------------------- | ----------------- | ----------------------------- | ------------------- |
| 1   | D13    | `13`, `LED_BUILTIN`        | PE2               | digital · SPI SCK · board LED |                     |
| 2   | +3V3   | —                          | —                 | 3.3 V out                     |                     |
| 3   | AREF   | —                          | PD7               | analog reference              |                     |
| 4   | A0     | `A0` (= 14)                | PD3 · AIN3        | analog in · digital           |                     |
| 5   | A1     | `A1` (= 15)                | PD2 · AIN2        | analog in · digital           |                     |
| 6   | A2     | `A2` (= 16)                | PD1 · AIN1        | analog in · digital           |                     |
| 7   | A3     | `A3` (= 17)                | PD0 · AIN0        | analog in · digital           |                     |
| 8   | A4/SDA | `A4` (= 18) · `SDA` (= 22) | PF2 · AIN12 + PA2 | analog in · digital · I²C SDA | sensor SDA          |
| 9   | A5/SCL | `A5` (= 19) · `SCL` (= 23) | PF3 · AIN13 + PA3 | analog in · digital · I²C SCL | sensor SCL          |
| 10  | A6     | `A6` (= 20)                | PD4 · AIN4        | analog in · digital           |                     |
| 11  | A7     | `A7` (= 21)                | PD5 · AIN5        | analog in · digital           |                     |
| 12  | +5V    | —                          | —                 | 5 V out                       | → rail 2 (logic)    |
| 13  | RST    | —                          | —                 | reset (active low)            |                     |
| 14  | GND    | —                          | —                 | ground                        | → GND strip         |
| 15  | VIN    | —                          | —                 | power in, ≤ 21 V              | **never connect**   |
| 16  | TX     | `1`, `Serial1`             | PC4               | serial TX · digital           |                     |
| 17  | RX     | `0`, `Serial1`             | PC5               | serial RX · digital           |                     |
| 18  | RST    | —                          | —                 | reset (active low)            |                     |
| 19  | GND    | —                          | —                 | ground                        |                     |
| 20  | D2     | `2`                        | PA0               | digital                       | free (button)       |
| 21  | D3     | `3`                        | PF5               | digital · PWM                 | **pump** driver IN  |
| 22  | D4     | `4`                        | PC6               | digital                       | **valve** driver IN |
| 23  | D5     | `5`                        | PB2               | digital · PWM                 |                     |
| 24  | D6     | `6`                        | PF4               | digital · PWM                 |                     |
| 25  | D7     | `7`                        | PA1               | digital                       |                     |
| 26  | D8     | `8`                        | PE3               | digital                       |                     |
| 27  | D9     | `9`                        | PB0               | digital · PWM                 |                     |
| 28  | D10    | `10`                       | PB1               | digital · PWM                 |                     |
| 29  | D11    | `11`                       | PE0               | digital · SPI COPI (MOSI)     |                     |
| 30  | D12    | `12`                       | PE1               | digital · SPI CIPO (MISO)     |                     |

*Header pin # and function [1 §6.2], chip pin and code number [3], labels [2], project wiring [8]. Pins 1–15 run down the left side from the USB end; 16–30 run up the right side toward USB. A4/A5 each join two chip pins: analog reads use PF2/PF3, I²C uses PA2/PA3 [3].*

| Limit | Value | Src |
| --- | --- | --- |
| Current per I/O pin | 40 mA absolute max: drive motors only through a driver | [7] p. 460 |
| 3.3 V out | 550 mA max, 200 mA recommended | [1] p. 2 |

**Sources**
1. Arduino Nano Every user manual (ABX00028), rev. 4: [datasheets/nano_every_ABX00028_datasheet.pdf](datasheets/nano_every_ABX00028_datasheet.pdf)
2. Arduino Nano Every full pinout: [datasheets/nano_every_ABX00028_full_pinout.pdf](datasheets/nano_every_ABX00028_full_pinout.pdf)
3. Arduino megaAVR core, Nano Every pin map: https://github.com/arduino/ArduinoCore-megaavr/blob/master/variants/nona4809/pins_arduino.h
4. Arduino language reference: https://docs.arduino.cc/language-reference/
5. `analogRead()` reference: https://docs.arduino.cc/language-reference/en/functions/analog-io/analogRead/
6. `analogWrite()` reference: https://docs.arduino.cc/language-reference/en/functions/analog-io/analogWrite/
7. ATmega4808/4809 datasheet, absolute maximum ratings: [datasheets/ATmega4808-4809_datasheet.pdf](datasheets/ATmega4808-4809_datasheet.pdf)
8. This project's wiring: [diagrams/schematic_electrical.svg](diagrams/schematic_electrical.svg)
