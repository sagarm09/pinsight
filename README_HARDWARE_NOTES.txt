PINSIGHT HARDWARE REV A — DESIGN NOTES (NOT A FABRICATE SUBMISSION README)

Physical design in this package:
- Two matching handheld BLE controller pods, Observer A and Observer B.
- Each pod uses one ESP32-WROOM-32 DevKit V1, one GY-521 MPU6050, one 0.96-inch SSD1306 I2C OLED and two momentary buttons.
- Each pod is hand-wired on perfboard; there is no custom PCB, no KiCad project and no Gerber output.
- Each pod is powered from regulated 5 V USB at the DevKit's Micro-USB port.
- A user's existing phone supplies the camera, screen, GPS and internet connection. It is an external host, not an item purchased for the pod.
- The MPU6050 provides accelerometer/gyroscope data and a basic tilt estimate. It has no magnetometer, so it does NOT provide compass heading or absolute geographic bearing.
- The current hardware does NOT contain binocular optics, a camera module, a LiDAR sensor, or a world-locked AR display. Those are future research possibilities only.

CAD files:
- PinSight_Paired_Controllers.step: neutral-format paired assembly with component envelope geometry.
- pinsight_pair.py: editable CadQuery parametric source used to create the STEP/STL exports.
- OPEN_IN_FREECAD_AND_SAVE.FCMacro: imports the STEP into FreeCAD and saves a native .FCStd file. Run after opening the macro in a local FreeCAD installation.
- Electronic component envelopes use nominal published dimensions; verify against the exact purchased board variants before 3D printing.

Firmware:
- PlatformIO project is in firmware/pinsight_node.
- Environments observer_a and observer_b compile the same firmware with different BLE device names.
- Firmware is provided as an untested starting point. It has not been flashed or validated on physical hardware.

Fabricate honesty checklist:
- Do not claim this is physically built or tested until you have actually assembled and tested it.
- Do not invent journal entries or use AI-generated JOURNAL.md / README.md as submission content. Write these yourself and include genuine photos from your work.
- A genuine full assembly STEP and editable native CAD file are still required. The FCStd macro is supplied to create the native document locally; run it and commit the resulting .FCStd file.
- The repository README should be rewritten by the project owner in their own words to comply with Fabricate's no-AI-README rule. Include the actual CAD render, real build photos, the wiring diagram, and a BOM table.
- No PCB is designed in this revision. Choose Fabricate's no-custom-PCB / perfboard explanation only if the final build also uses off-the-shelf modules and hand wiring.
