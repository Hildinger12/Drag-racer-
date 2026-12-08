"""Draws the car pictures for Drag Racer: original pixel art made with code (no outside art).

Makes inside assets/cars/:
  <name>.png   96 x 32 car body facing right (the wheels are a separate picture so they can spin)
  wheel.png    16 x 16 wheel with spokes
Cars: a classic muscle car and a modern sports car, each in six colours (red, yellow, green, black, blue, white).
Run it with:  python3 tools/make_cars.py   (needs the Pillow library)
"""
import os
from PIL import Image, ImageDraw

OUT = 'assets/cars'
os.makedirs(OUT, exist_ok=True)

def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)

GLASS = (150, 205, 235, 255)
GLASS_D = (95, 150, 190, 255)
BLACK = (24, 24, 30, 255)
CHROME = (215, 220, 228, 255)
HEAD = (255, 240, 150, 255)
TAIL = (230, 40, 50, 255)
WHEEL_Y = 25          # wheel centre (the wheels are drawn on top by the game)
WHEEL_X = (20, 75)

def arches(d):
    for x in WHEEL_X:
        d.ellipse([x - 9, WHEEL_Y - 9, x + 9, WHEEL_Y + 9], fill=BLACK)

def muscle(color):
    img = Image.new('RGBA', (96, 32), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    body = [(3, 25), (3, 15), (8, 13), (30, 13), (37, 5), (58, 5), (68, 13), (86, 13), (92, 16), (93, 25)]
    d.polygon(body, fill=color, outline=BLACK)
    d.polygon([(4, 20), (92, 20), (93, 25), (3, 25)], fill=shade(color, 0.72))        # darker lower side
    d.line([(8, 14), (30, 14)], fill=shade(color, 1.25)); d.line([(69, 14), (85, 14)], fill=shade(color, 1.25))
    d.polygon([(34, 12), (39, 7), (49, 7), (49, 12)], fill=GLASS)                     # rear window
    d.polygon([(51, 12), (51, 7), (57, 7), (64, 12)], fill=GLASS)                     # windshield side glass
    d.line([(50, 7), (50, 12)], fill=color)                                           # pillar
    d.line([(34, 12), (64, 12)], fill=GLASS_D)
    d.rectangle([72, 11, 80, 12], fill=BLACK)                                         # hood scoop
    d.rectangle([89, 16, 91, 18], fill=HEAD)                                          # headlight
    d.rectangle([3, 15, 4, 19], fill=TAIL)                                            # tail light
    d.rectangle([91, 22, 93, 24], fill=CHROME); d.rectangle([3, 24, 7, 25], fill=CHROME)   # bumpers
    d.rectangle([40, 21, 54, 22], fill=shade(color, 0.55))                            # door line
    arches(d)
    d.rectangle([1, 24, 4, 26], fill=(110, 110, 120, 255))                            # exhaust pipe
    return img

def sport(color):
    img = Image.new('RGBA', (96, 32), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    body = [(3, 25), (3, 17), (10, 14), (30, 12), (46, 5), (62, 5), (72, 12), (90, 16), (94, 19), (94, 25)]
    d.polygon(body, fill=color, outline=BLACK)
    d.polygon([(4, 21), (93, 21), (94, 25), (3, 25)], fill=shade(color, 0.7))
    d.line([(10, 15), (30, 13)], fill=shade(color, 1.25)); d.line([(72, 13), (89, 17)], fill=shade(color, 1.25))
    d.polygon([(45, 11), (49, 7), (60, 7), (66, 11)], fill=GLASS)
    d.line([(45, 11), (66, 11)], fill=GLASS_D)
    d.rectangle([36, 15, 44, 17], fill=shade(color, 0.55))                            # side vent
    d.rectangle([88, 17, 92, 18], fill=HEAD)                                          # thin headlight
    d.rectangle([3, 17, 5, 19], fill=TAIL)
    d.rectangle([4, 9, 14, 10], fill=BLACK); d.rectangle([7, 10, 8, 14], fill=BLACK); d.rectangle([11, 10, 12, 14], fill=BLACK)   # rear wing
    d.rectangle([90, 22, 94, 24], fill=CHROME)
    arches(d)
    return img

COLORS = {
    'red': (205, 40, 45, 255), 'yellow': (238, 190, 40, 255), 'green': (40, 150, 70, 255),
    'black': (45, 45, 55, 255), 'blue': (45, 100, 215, 255), 'white': (235, 238, 245, 255),
}
CARS = {}
for cname, col in COLORS.items():
    CARS['muscle-' + cname] = muscle(col)
    CARS['sport-' + cname] = sport(col)
for name, img in CARS.items():
    img.save(f'{OUT}/{name}.png')

# Wheel: tyre, rim and spokes (the game rotates it)
w = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(w)
d.ellipse([0, 0, 15, 15], fill=(28, 28, 34, 255))
d.ellipse([3, 3, 12, 12], fill=(205, 210, 220, 255))
for a, b in [((8, 3), (8, 12)), ((3, 8), (12, 8)), ((4, 4), (11, 11)), ((4, 11), (11, 4))]:
    d.line([a, b], fill=(120, 125, 140, 255))
d.ellipse([6, 6, 9, 9], fill=(80, 84, 96, 255))
w.save(f'{OUT}/wheel.png')
print('saved', ', '.join(CARS), 'and wheel')
