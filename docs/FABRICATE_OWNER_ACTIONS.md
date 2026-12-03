# Fabricate owner actions — do not submit this checklist as a project README

This file is a build checklist. It is not a substitute for the project's own README or genuine journal.

## Files supplied in this patch

- `BOM.csv`: India-facing product-page links, GST-inclusive prices where available, a shipping allowance, and a total.
- `hardware/cad/PinSight_Paired_Controllers.step`: paired assembly export with enclosure and electronics envelope geometry.
- `hardware/cad/pinsight_pair.py`: editable parametric CadQuery source used to generate the model.
- `hardware/cad/OPEN_IN_FREECAD_AND_SAVE.FCMacro`: imports the STEP assembly into FreeCAD and saves a native `.FCStd` file beside it.
- `hardware/firmware/pinsight_node/`: PlatformIO firmware source for Observer A and Observer B; it is not yet compiled or tested.
- `hardware/wiring/`: wiring illustration and machine-readable pin map.
- `assets/`: generated CAD concept render and wiring illustration. These are design illustrations, not photographs of a finished physical build.
- `hardware/pcb/NO_CUSTOM_PCB.txt`: explains the perfboard/off-the-shelf-board architecture for this revision.
- `.github/workflows/pages.yml`: static GitHub Pages deployment workflow.

## Required owner work before shipping

1. **Rewrite the repository-root `README.md` yourself, in your own words.** Fabricate prohibits AI-generated READMEs. The repository already had an AI-assisted README in an earlier draft; do not submit that unchanged. Explain the project honestly, why you chose it, actual build status, limitations, and how someone can reproduce it.
2. In your own README, include actual project pictures, the full CAD assembly screenshot/render, the wiring diagram, and a BOM table. Since Rev A has no custom PCB, explain that clearly rather than adding fake PCB or schematic screenshots. Add real photographs after the hardware is assembled.
3. Open `hardware/cad/OPEN_IN_FREECAD_AND_SAVE.FCMacro` in FreeCAD and run it. Confirm the imported bodies appear correctly, save `PinSight_Paired_Controllers.FCStd`, and commit that file next to the STEP. The automated checker explicitly looks for a native CAD extension such as `.FCStd`; the CadQuery `.py` source alone may not satisfy it.
4. Compare every nominal CAD envelope against the exact purchased modules. Board variants differ. Measure them with calipers/ruler, check USB connector alignment, OLED active window, button height, standoff positions and lid clearance. Edit the CadQuery source and regenerate STEP/STL as needed before printing.
5. Print the enclosure and physically fit the electronics. The current model is a concept envelope assembly, not proof that a printed unit fits. Record fit changes and print settings.
6. Build the perfboard wiring from `hardware/wiring/PinSight_Wiring_Diagram.png` and `pin-map.csv`. Have another person sanity-check the low-voltage wiring before power is applied. Verify the module voltage requirements and common ground.
7. Compile and flash the firmware using `FIRMWARE_BUILD_STEPS.txt`. Test I2C detection, the two buttons, OLED output, BLE advertising/notifications and reconnect behaviour. It is currently untested; write down real results and fixes.
8. Do not claim cross-device pin sharing is complete until the phone-side BLE bridge and backend relay have actually been implemented and tested. The current firmware emits BLE events to a connected phone; it does not directly connect the two ESP32s to each other.
9. **Write your own `JOURNAL.md` or use Fabricate's journal sync.** Do not use AI-generated journal entries. Each entry must describe work you actually did, stay under five hours, and include at least one genuine photo/video from that session. Record only actual hours. Fabricate can sync journal data from its dashboard; use that to create the root journal file.
10. Ask a technically capable person to sanity-check the design. Record who reviewed it, what they checked, and what changed as a result.
11. Replace the shipping allowance in `BOM.csv` with actual checkout shipping after checking the sellers' delivery coverage to your own pin code. Listed prices and stock can change.

## Truthful dashboard choices for this exact Rev A architecture

- **Custom PCB question:** choose the no-custom-PCB / perfboard option only if the final physical build truly uses the off-the-shelf DevKit boards and hand-wired perfboard.
- **STEP/native CAD:** after running the macro and committing `.FCStd`, the checker should be able to find both `.STEP` and `.FCStd`. Until then this requirement is not complete.
- **Firmware/software:** firmware source is present under `hardware/firmware/pinsight_node/`, but it is untested. Do not say it was flashed or verified until that happens.
- **README pictures:** the supplied CAD render and wiring illustration are generated technical images, not actual photographs. Add genuine photos of your printed parts, assembled electronics and tests.
- **Journal:** this patch deliberately does not create a fake `JOURNAL.md`. Create it only from genuine, user-authored Fabricate journal entries with real media.

## Architecture scope and limitations

Rev A is a pair of USB-powered BLE controller pods. Each observer's existing phone supplies camera, display, map/GPS and internet access. Each pod has an ESP32-WROOM-32, GY-521 MPU6050, SSD1306 OLED, two tactile buttons and hand-wired perfboard. The MPU6050 provides tilt/motion data only; it has no magnetometer and cannot provide compass heading. This is not a pair of optical binoculars, a laser rangefinder, surveying instrument, precision navigation aid, or world-locked AR system. Those capabilities are not included in Rev A.
