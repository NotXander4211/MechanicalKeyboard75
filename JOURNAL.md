# My journal!! Total time spent: 13.2 Hours!

This project was completely designed by myself, Lucas Escobar

## December 1, 2025 - Total time spent: 5.5 hours

### esearched, created schematic, started PCB layout
I first did some research on how to make a full mechanical keyboard. I mainly figured out what MCU to use, which i found to be the Raspberry Pi Pico. I also wanted to incorporate hot-swap sockets, so I searched for how to use those too. The last thing I researched was the encoders, I found that an EC11 type encoder was good to use and how to wire it up. After researching, I created a schematic for the keyboard.

<img src=Images/image1.png>

I initially misread the Raspberry Pi Pico pinout when I was first deciding what layout to use, so I thought I had a couple more pins then I actually had. Since I didn't use every pin, I was luckily able to rewire some of the columns and be within the amount of pins I had available to me. I also decided to include the F keys in my layout because they prove to be useful in most apps I use. I included 2 encoders instead of the usual 1 because I wanted to have a brightness control and a volume control. Lastly, I added a small row of LEDs at the top of the board because I thought it would look cool, and I can use it to show simple data about the keyboard such as the current layout. The last thing I did today was begin to layout the PCB.

<img src=Images/image2.png>

As you see in the picture, I laid out all of the switches and decided on placements for the MCU, encoders, and the row of LEDs. I haven't placed the diodes in their correct locations yet because I'm still trying to decide a spot that will be the best for them to fit in, especially with the PCB not having much room on the left and right sides.

Overall, today went pretty well! I'm happy with the amount of work I have completed so far. Nothing gave me too much of an issue, so that was nice. 

### Revised LED row schematic
I decided to research a bit more about the LEDs in my row of LEDs on the top of my keyboard. I learned that I should incorporate some capacitors and resistors to ensure that there isn't any power errors with the LEDs. The resistor I used was a 330 ohm resistor recommended for my SK6812 MINI-E LEDs on the data line to prevent any sudden spikes in voltage and to ensure that the data line is clean and stable. The capacitors were also recommended in order to prevent the LEDs from flickering if there was a waver in voltage of the system and to prevent the voltage of the system from dropping too low if the LEDs were to suddenly all turn on at max or similar.

<img src=Images/image3.webp>

This is my revised schematic for the LED strip that now incorporates the resistor and capacitors. I used the 0.1 uF capacitors on each LED to prevent sudden voltage changes in the system when each LED turns on or off. Essentially they ensure that the voltage on the entire system is stable. The main capacitor I chose for the front of the LED strip was a large bulk capacitor to prevent larger dips in voltage when all the LEDs turn on or off at the same time. I used some capacitance formulas to end up with a capacitor value of 680 micro farads. I first decided to use the simplified formula of C = (I * Δt) / ΔV which gives a capacitance that a capacitor should be by calculating the change in voltage allowed, max time it can be changed, and the amp usage of the system. My SK6812 MINI E LEDs have a absolute max of 60 miliamps of draw at a blinding max brightness. Instead of calculating the size of capacitor I need with 60 mA per LED, I will limit the max brightness to a normal level which is around 20% which lowers the max power draw down to about 12mA. Then I found the max time the system should be able to drop voltage would be 0.5ms. At this time frame, it will be unnoticeable if the LEDs flicker. Lastly, to get the total amount of volts the system is allowed to drop, I did a google search that showed that a system should be allowed to drop no more than 3%. Using this number and the 3.3V power lines on the Raspberry Pi Pico, I found the max drop of the system to be 99 milivolts. Plugging all these numbers into the equation for capacitance, we get a total capacitance of 505 micro farads. Since 505 uF isn't a common capacitor size, I used a common size that was closest and above 505 uF. This ended up to be 680uF which will be put on the front of my LED row.

Overall, I felt that this research session was very useful and important to my mechanical keyboard. This will ensure I don't run into any issues with the LEDs and I learned a lot about capacitors!

## December 2, 2025 - Totalt ie spent: 8.7 Hours (WOW I really lost track of time)

### Finished routing the PCB
I finished routing the PCB and placing the diodes today!

<img src=Images/image4.webp>

I decided to place the diodes on the left of each switch. I decided on this placement because it was the closest to the row pad on the hot-swap sockets. I also tried to keep the rows and columns on different PCB layers since it was the cleanest way to route them that I found. The encoders and LEDs on the right of the board caused some issues because the traces tended to overlap a decent amount although I was able to get around this. Everything is also on the back of the PCB so when it is in a keyboard it will be facing the right way.

Overall this routing session was somewhat easy after I found the optimal routing paths.

### Finished the CAD for the case

I fully created the CAD for the case!!! I used this keyboard layout creator and this plate generator to create the top plate for the case. I first made the main top plate by following this guide which gave most of the top plate. I then created the bottom part of the case. I gave the part where the PCB inserts into a 1mm tolerance and then I made the thickness of the case 5mm. I'm hoping that in the end the case will look clean. I then resized the the top plate to match the dimensions of the bottom case. After the top plate was sized properly, I was able to add in some cutouts for the MCU, LEDs, and encoders. I also added a fillet on the edges to make it look nicer. Lastly, I added some cylindrical supports and screw holes on the bottom case!

This is the full CAD
<img src=Images/image5.webp>

This is the bottom case
<img src=Images/image6.webp>

This is the top of the top plate
<img src=Images/image7.webp>

And this is the bottom of the top plate
<img src=Images/image8.webp>

I made the CAD have a metallic look with different colors so it would be easy to distinguish between the plates and bottom of the case. I plan to 3D print it with normal colored PLA.

Overall, the whole CAD design was pretty smooth to make, I only ran into a couple of hiccups with the fillets, ended up I was trying to put too much fillet. :( In the end I figured it all out though so it was nice! :)

### Fully added parts to the CAD
I finally finished adding all the electronics and components to the CAD files!! I exported my PCB from KiCad and put that into the case first. Then I found some keyswitch and keycap STEP files online that I used to put on my PCB. Then I found the encoders and a knob to add to it. Lastly I managed to find a STEP file of the LEDs that I was able to put into my CAD!

CAD with case
<img src=Images/image9.png>

CAD without case
<img src=Images/image10.webp>

Overall I am happy with this part of the project, the keyboard looks much better now in CAD!

### Revised LED row schematic again
Turns out after a bit more research, it seems that a bulk capacitor on the front of the LEDs is not needed for only 8 LEDs. It's unfortunate that I had already spent a while figuring how to use them, unfortunately most of the things I read were recommendations for bulk amounts of LEDs

Updated schematic:
<img src=Images/image11.webp>

### Finished writing the KMK firmware
I decided on using the KMK firmware as the main firmware for my mechanical keyboard! Since I can't directly just test my code, I try to do the best I can to just run it though my head to see if my logic makes sense. The firmware was decently easy to write, and that's all thanks to the KMK firmware being python based! Since my keyboard has a slightly weird layout for the columns and rows, I made sure to put that correctly in the keymap! :)

My firmware:
<img src=Images/image12.png>

Overall I had fun writing the firmware, nothing gave me too much of an issue!
