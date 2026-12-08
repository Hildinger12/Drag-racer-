# Drag Racer

A pixel-art drag racing game made with [Phaser](https://phaser.io). Start with $5,000, buy a car, win street races and upgrade your ride.

## How to play
- Wait for the lights: three ambers, then **green**. Press **Space** (or tap) the moment it turns green. Go early and you red-light!
- Press **Space** again (or tap **SHIFT**) to change gear when the needle is in the **green zone**. Shift too early or too late and you lose time.
- **N** (or Shift, or the NITRO button) fires your one nitrous boost per race. Pick your moment.
- **M** turns the sound off.

## The game
- **Car shop**: you start with $5,000 and can buy one of three starter cars (Brawler, Gold Rush, Bolt). Two more pages hold Pro cars and Legend cars, which open up as you win the leagues.
- **Leagues**: Street (8 races, $500 entry), Pro League (6 races, $2,000 entry) and Legends (6 races, $6,000 entry). Beat the last racer of a league to open the next one. Each race gets harder than the one before.
- **Practice**: a free race against the Old Banger that pays a little, handy when you are broke.
- **Upgrades**: engine, tires, nitro and gears, 3 levels each. Faster cars cost more to upgrade.
- **Paint**: repaint the car you are driving in any of 8 colours, free.
- **Double or nothing**: after a win you can bet your prize on beating the same driver again. Win and you get double back; lose and the stake is gone.
- **2 players**: two people on one keyboard in identical stock cars. Player 1: **A** go/shift, **S** nitro. Player 2: **K** go/shift, **L** nitro.
- Menu music plays in the menus and stops for races. **M** turns all sound off.
- Your progress saves in the browser. For showing off, add `?cash=200000` and/or `?unlock=1` to the address to get money and open every league.

## Run it
Open `index.html` in a browser (an internet connection is needed to load Phaser).

## Credits
The car pictures (muscle car, sports car, coupe and supercar) are original pixel art drawn with the script in `tools/make_cars.py`. The track, crowd and lights are drawn by the game itself, and all sound is made in code. No outside art or sound files are used. Phaser is MIT licensed.
