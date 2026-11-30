# Garage Align: phone wheel-alignment tool

## Print (PETG or PLA, 4 walls, 40% infill, no supports)
- `foot.stl` ×2: flat side down, prong up
- `cradle.stl` ×1: flat base down

The cradle is sized for a phone 78 mm wide and 11 mm thick, measured with the case on.
For a different phone, edit `PHONE_W` / `PHONE_T` in `align_tool.py` and run it again
(`pip install manifold3d trimesh numpy`).

## Hardware
- 500 mm 2020 aluminium extrusion (T-slot or V-slot)
- 4× M5×10 button-head screws and 4× M5 drop-in T-nuts
- 1 rubber band (it sits in the grooves on the cradle walls)

## Assemble
1. Bolt the cradle to the middle of one face of the bar.
2. Bolt the two feet to the **opposite** face, with the prongs pointing away from the cradle.
3. Slide the feet so the prong tips sit on the flat face of the rim lip: about 400 mm apart for 15" wheels, 425 mm for 16".
   Keep the prongs inside the tyre bulge.
4. Put the phone in the cradle with the screen facing out (away from the wheel). The V-notch end is "UP".

## App
Host `index.html` on any **https** site and open it in Safari on the iPhone.
iOS only gives motion sensors to pages served over https.
In Safari, use Share → Add to Home Screen to get an app icon.

## Accuracy
- **Camber:** the A/B flip cancels errors in the printed tool. Floor cross-slope adds directly to the reading.
- **Caster:** the steering sweep cancels the tool offset.
- **Toe:** the gyro method cancels tool yaw error and removes measured drift. Treat it as about ±0.1°,
  and confirm final toe with tape measures or strings using the app's Tape check tab.
