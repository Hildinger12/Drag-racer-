# Drag Racer

A pixel-art drag racing game made with [Phaser](https://phaser.io). Start with $5,000, buy a car, win street races and upgrade your ride.

## How to play
- Wait for the lights: three ambers, then **green**. Press **Space** (or tap) the moment it turns green. Go early and you red-light!
- Press **Space** again (or tap **SHIFT**) to change gear when the needle is in the **green zone**. Shift too early or too late and you lose time.
- **N** (or Shift, or the NITRO button) fires your one nitrous boost per race. Pick your moment.
- **M** turns the sound off.

## The game
- **Car shop**: you start with $5,000 and can buy one of three starter cars (Brawler, Gold Rush, Bolt).
- **Street races**: 8 races, each $500 to enter, getting harder each time. Beat a race to unlock the next and win prize money.
- **Practice**: a free race against the Old Banger that pays a little, handy when you are broke.
- **Upgrades**: engine, tires, nitro and gears, 3 levels each. You will need them for the later races.
- Your progress saves in the browser. Add `?cash=20000` to the address for testing money.

## Run it
Open `index.html` in a browser (an internet connection is needed to load Phaser).

## Credits
The car pictures are original pixel art drawn with the script in `tools/make_cars.py`. The track, crowd and lights are drawn by the game itself, and all sound is made in code. No outside art or sound files are used. Phaser is MIT licensed.
