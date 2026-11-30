# Garage Align: phone wheel-alignment tool

App: https://kaicx1.github.io/align (open it in Safari on the iPhone; Share → Add to Home Screen).
The app's **Build the tool** tab has the same files and instructions, with pictures.

Print everything in PETG (or PLA if the garage stays cool): 0.2 mm layers, 4 walls, 40% infill, no supports,
flat side down as it comes in the file. Every part fits a 256 mm bed (Bambu P1S).

## Version A: all-printed (only needs rubber bands)
| File | Qty |
|---|---|
| spine.stl | 1 |
| arm.stl | 2 |
| foot_slide.stl | 2 |
| pin.stl | 6 (2 spare) |
| cradle_iphone16pro.stl (bare iPhone 16 Pro) **or** cradle.stl (other phones in a case) | 1 |

1. Push an arm into each end of the spine, with the notched end first, until it bottoms out. Crush ribs make it tight.
2. Push a pin sideways through the spine and arm at each end.
3. Press the cradle onto the spine's two pegs until they click.
4. Slide a foot onto each arm with the prong on the side away from the cradle. Pin each foot about
   200 mm from the centre for 15" wheels, or 212 mm for 16".
5. Wrap a rubber band round the cradle to hold the phone.

## Version B: aluminium bar
`foot.stl` ×2 and a cradle, plus a 500 mm 2020 extrusion, 4× M5×10 screws and 4× M5 T-nuts.
Bolt the cradle to one face of the bar and the feet to the opposite face, with the prongs pointing away from the cradle.

## Phone placement
The screen faces out, away from the wheel. The top of the phone goes at the cradle's UP end:
the V-notch end, or the closed end of the 16 Pro cradle.

## Other phones
Edit `PHONE_W` / `PHONE_T` in `align_tool.py`, then run `pip install manifold3d trimesh numpy && python3 align_tool.py`.

## Accuracy
- **Camber:** the A/B flip cancels errors in the printed tool.
- **Caster:** the steering sweep cancels the tool's offset.
- **Toe:** the gyro loop removes drift and cancels the tool's yaw error. Treat it as about ±0.1°,
  and confirm with the Tape check.
- **Floor:** measuring the floor slope is optional but recommended. It corrects camber and caster.
