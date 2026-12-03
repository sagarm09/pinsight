# Create the native FreeCAD source file

Fabricate's checker looks for a native CAD file such as `.FCStd` in addition to the STEP export. The package contains the CadQuery source and a FreeCAD macro; a native `.FCStd` has not been generated in this environment because FreeCAD is not installed here.

1. Keep `PinSight_Paired_Controllers.step` and `OPEN_IN_FREECAD_AND_SAVE.FCMacro` in the same folder.
2. Install/open FreeCAD on your computer.
3. In FreeCAD, use **Macro → Macros…**, locate `OPEN_IN_FREECAD_AND_SAVE.FCMacro`, and run it.
4. The macro imports the STEP assembly and saves `PinSight_Paired_Controllers.FCStd` in the same folder.
5. Open the saved file and check the solids, names and placement. The imported STEP parts are editable as solid objects, while the more parametric source used to build the model remains `pinsight_pair.py`.
6. Commit the generated `.FCStd` file to `hardware/cad/` alongside the `.step` and `.py` files.

The generated CAD uses nominal component envelopes. Check the real purchased board dimensions and printer clearances before manufacturing. Do not report the native-source requirement as complete until the `.FCStd` file is actually saved and committed.
