# My custom 75% mechanical keyboard!

This project is a mechanical keyboard that I want to be able to use daily! It can be used as a standard keyboard with a knob. It can also do anything you can dream of, as long as the firmware exists!

Fully created and designed by Lucas Escobar

## Showcase!

<img src=Images/angle1.png>
<img src=Images/angle2.png>
<img src=Images/angle3.png>
<img src=Images/angle4.png>

## Why this project?

I decided to create a mechanical keyboard because it seems like a somewhat beginner friendly project that still will challenge you. It also happens that I currently don't own any mechanical keyboards, so I wanted to make one! Electrical circuits and programming has always facinated me, but I never really knew how, or had the means to do it. After I saw the blueprint hackpad, I really wanted to be able to do something like that. I created the hackpad with blueprint recently and I had a lot of fun making it so I wanted to expand on it. That was the main reason I decided to make a full size keyboard! My inspiration for this project was the Wooting 80HE. It had a nice layout and and I liked the RGB bar on the right. I also have liked the idea of being able to have a knob on my keyboard, so instead of just one, I added two!! 

## How to use this repository

All files used to recreate this project are provided!
The cad is provided in `.STEP` format, or if you use Fusion 360, there is an included `.f3z` file to recreate the CAD.
The PCB and schematic are under the PCB folder and are can be edited with KiCad version 9.0 or higher. All external footprints I used are also in the PCB folder.
The firmware used in this keyboard is KMK, which I included the verison of circuitpython I used and the KMK base. Make sure you flash the Raspberry Pi Pico with it!

## CAD Model

The CAD case is made up of 3 major parts, the top plate, bottom plate, and bottom case. The top and bottom plate are together to from a larger top plate. This was done to give the switches a easy way to click into and out of the top of the case. The case includes stands for the PCB and cutouts for the encoders, LEDs, and Raspberry Pi Pico! The case is held together by 4 M3x8mm screws that screw into the 4 corners on the bottom of the case.

| Bottom | Top view of the plate | Bottom view of the plate |
| --------------|-------------|------------|
| <img src=Images/image6.webp> | <img src=Images/image7.webp> | <img src=Images/image8.webp> |

This is the full CAD with the mechanical parts added in: 
<img src=Images/image9.png>

## PCB

I made the PCB and schematic fully in KiCad! I had no real problems, the only issue I came across was during the LEDs, as I wasn't quite sure how to add them in

| Schematic | PCB |
| ---------------|-----------|
| <img src=Images/Schematic.png> | <img src=Images/PCB.png> |

DRC also shows no wiring issues!

## Firmware

I wrote the firmware for the keyboard completely in KMK. I choose KMK over QMK because it was python based and simpler! I ran into a slight problem of how to code the keymap since my columns are wired weird, but overall I was able to get it done! KMK was nice and simple for me!

## Challenges I faced

I faced a couple of challenges as I was creating my 75% mechanical keyboard. The main issue I was facing was with the LEDs since I found lots of conflicting information online about them. I didn't quite understand how to mount them at first, but that was an easy fix. The second problem with them was how to wire the power properly. I found many sources about putting 0.1uF capacitors on each LED so I decided to implement those. The other thing with capacitors though, was many sources said to have a bulk capacitor at the front of the power line, but many sources also said it was not needed! In the end I ended up not putting the bulk capacitor because I only have 8 LEDs, where it seemed that most people who put a bulk capacitor have way more LEDs. The other challenge I faced was related to CAD. I was having trouble making the case in Fusion 360 I couldn't firgure out how to make a large plate that stabalizers and switches could mount to. I ended up finding a useful YouTube video that covered how to make a plate. Other issues I had were finding footprints for KiCad or existing key models for my CAD, but those were resolved with a couple more deep searches.

## Closing Notes

I had a lot of fun creating this mechanical keyboard project! I would definitely continue my journey with PCBs and engineering projects. 

PS. I lost track of time when working on this project, so make sure you take breaks!

## BOM

| Item                     | Description                                   | Quantity               | Unit Price ($) | Total Price ($) | URL                                                                                          | Running Total ($ with Tax) |
|--------------------------|-----------------------------------------------|------------------------|----------------|------------------|-----------------------------------------------------------------------------------------------|------------------------------|
| Raspberry Pi Pico        | The main MCU on the keyboard                  | 1                      | $5.00          | $5.00            | https://www.adafruit.com/product/5525?src=raspberrypi                                        | $5.47                       |
| SK6812MINI-E             | LEDs on the board                              | 8                      | $0.08          | $0.66            | https://jlcpcb.com/partdetail/OPSCOOptoelectronics-SK6812MINIE/C5149201                      | $6.19                       |
| Durock hotswap switches  | Sockets for the key switches                   | 75 (min pack of 110)   | $12.99         | $12.99           | https://a.co/d/9lyxe6m                                                                        | $20.38                      |
| Resistor                 | The resistor on the LED pins                   | 1                      | $0.01          | $0.01            | https://jlcpcb.com/partdetail/22829-RS03K331JT/C22104                                        | $20.39                      |
| Capacitor (0.1uF)        | The capacitors on the LEDs power               | 7                      | $0.003         | $0.02            | https://jlcpcb.com/partdetail/1942-CL10B104KA8NNNC/C1590                                     | $20.41                      |
| Rotary Encoder           | The knob on my board                           | 2                      | $1.99          | $3.98            | https://keeb.io/products/rotary-encoder-ec11                                                 | $24.76                      |
| 1N4148 Diodes            | The per-key diodes for the keyboard matrix     | 75                     | $0.039         | $2.93            | https://www.digikey.com/en/products/detail/onsemi/1N4148/458603                             | $27.96                      |
| PCB                      | The main PCB board from JLCPCB                 | 1                      | $21.90         | $21.90           | JLCPCB quote                                                                                 | $51.89                      |
| Mechanical Switches      | The switches that go into the sockets          | 75 (2 packs of 45)                      | $13.99         | $27.98           | https://a.co/d/5nnUy1o                                                                        | $82.46                      |
