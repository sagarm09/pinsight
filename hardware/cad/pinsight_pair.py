"""PinSight paired BLE controller pods - parametric CadQuery source.

Design intent (rev A): two identical 5 V USB-powered controller pods.
Each user's Android phone/browser supplies camera, display, GPS and internet.
Each pod adds two physical buttons, an ESP32-WROOM-32 controller, an MPU6050
6-axis IMU and a 0.96-in I2C OLED. This is a civilian landmark-sharing
interface accessory, not an optical binocular or a calibrated surveying tool.

All dimensions are millimetres. Electronic shapes are envelope models based on
published nominal board dimensions and must be checked against the exact parts
received before printing. This model is a design proposal, not proof of build.

Run: python pinsight_pair.py
Outputs: PinSight_Paired_Controllers.step, PinSight_Paired_Controllers.stl
"""
from pathlib import Path
import cadquery as cq

OUT = Path(__file__).resolve().parent

# Envelope dimensions (mm)
CASE_L, CASE_W = 145.0, 75.0
BASE_H, LID_H = 20.0, 3.0
WALL, FLOOR = 3.0, 3.0
ESP_L, ESP_W, PCB_T = 51.0, 28.0, 1.6
IMU_L, IMU_W = 20.5, 15.5
OLED_L, OLED_W = 27.0, 27.0
PERF_L, PERF_W = 44.0, 28.0

# Consistent colours for the CAD preview and STEP assembly.
MAT_CASE = cq.Color(0.20, 0.24, 0.31)
MAT_LID = cq.Color(0.30, 0.37, 0.47)
MAT_PCB = cq.Color(0.04, 0.28, 0.16)
MAT_CHIP = cq.Color(0.08, 0.09, 0.11)
MAT_METAL = cq.Color(0.62, 0.67, 0.72)
MAT_SCREEN = cq.Color(0.05, 0.30, 0.36)
MAT_BUTTON = cq.Color(0.12, 0.78, 0.70)
MAT_SENSOR = cq.Color(0.20, 0.25, 0.30)


def centered_box(x, y, z, sx, sy, sz):
    return cq.Workplane("XY").box(sx, sy, sz).translate((x, y, z))


def cylinder(x, y, z, radius, height):
    return cq.Workplane("XY").circle(radius).extrude(height).translate((x, y, z))


def make_pod(label: str, offset_x: float = 0.0, yaw: float = 0.0):
    """Create one pod as a list of (name, shape, colour) items."""
    parts = []

    # Lower enclosure shell: open top cavity, 3 mm floor and side walls.
    outer = centered_box(0, 0, BASE_H / 2, CASE_L, CASE_W, BASE_H)
    cavity_h = BASE_H - FLOOR
    cavity = centered_box(0, 0, FLOOR + cavity_h / 2,
                          CASE_L - 2 * WALL, CASE_W - 2 * WALL, cavity_h + 0.2)
    base = outer.cut(cavity).edges("|Z").fillet(3.5)

    # Four internal PCB support posts. Their exact locations should be
    # adjusted to the received perfboard and dev-board hole pattern.
    standoffs = None
    for x, y in ((-62, -28), (-62, 28), (62, -28), (62, 28)):
        post = cylinder(x, y, FLOOR, 3.0, 5.5)
        standoffs = post if standoffs is None else standoffs.union(post)
    base = base.union(standoffs)
    parts.append((f"{label}_lower_shell", base, MAT_CASE))

    # Top lid plate with screen window, two button apertures and USB service slot.
    lid = centered_box(0, 0, BASE_H + LID_H / 2, CASE_L, CASE_W, LID_H)
    # Display active-area aperture, centered over the OLED module.
    display_cut = centered_box(-50, 13, BASE_H + LID_H / 2, 22.5, 12.0, LID_H + 1)
    lid = lid.cut(display_cut)
    # Two 6 mm tactile-switch plungers. The openings provide a small
    # clearance around the 4.2 mm modelled caps; tune after printer calibration.
    for bx in (32, 56):
        lid = lid.cut(cylinder(bx, -8, BASE_H - 0.2, 2.45, LID_H + 1.0))
    # Micro-USB aperture on the front short edge, aligned with the DevKit port.
    usb_cut = centered_box(0, -CASE_W/2, BASE_H - 5.0, 10.0, 8.0, 7.0)
    lid = lid.cut(usb_cut)
    # A shallow locating skirt gives the printed lid a friction-fit into the
    # base. Fit clearance must be calibrated on the actual printer/material.
    skirt_outer = centered_box(0, 0, BASE_H - 2.0, CASE_L - 7.0, CASE_W - 7.0, 4.0)
    skirt_inner = centered_box(0, 0, BASE_H - 2.0, CASE_L - 11.0, CASE_W - 11.0, 4.2)
    skirt = skirt_outer.cut(skirt_inner)
    lid = lid.union(skirt)
    # The lid is deliberately separate for assembly and service access.
    parts.append((f"{label}_lid", lid, MAT_LID))

    # ESP32-WROOM-32 DevKit envelope: nominal approx. 51 x 28 mm.
    esp_z = 7.8
    # Board is rotated in-plane so its Micro-USB end faces the enclosure edge.
    esp = centered_box(0, -8, esp_z, ESP_W, ESP_L, PCB_T)
    parts.append((f"{label}_ESP32_dev_board", esp, MAT_PCB))
    # Main RF/module can and USB connector envelope on the board.
    module = centered_box(0, -3, esp_z + PCB_T/2 + 2.1, 18, 25, 4.2)
    usb = centered_box(0, -33.5, esp_z + PCB_T/2 + 1.2, 9, 8, 2.8)
    parts += [(f"{label}_ESP32_module", module, MAT_CHIP),
              (f"{label}_micro_USB_connector", usb, MAT_METAL)]

    # OLED module and active panel envelope.
    oled_z = 18.5
    oled_board = centered_box(-50, 13, oled_z, OLED_L, OLED_W, 1.6)
    oled_panel = centered_box(-50, 13, oled_z + 1.1, 21.7, 11.3, 0.8)
    parts += [(f"{label}_OLED_PCB", oled_board, MAT_PCB),
              (f"{label}_OLED_active_panel", oled_panel, MAT_SCREEN)]

    # Perfboard and MPU6050 envelope. The IMU is mounted to this perfboard.
    perf_z = 7.8
    perf = centered_box(48, -2, perf_z, PERF_L, PERF_W, 1.6)
    imu = centered_box(48, 3, perf_z + 1.3, IMU_L, IMU_W, 1.0)
    imu_ic = centered_box(48, 3, perf_z + 2.15, 4.0, 4.0, 1.0)
    parts += [(f"{label}_perfboard", perf, MAT_PCB),
              (f"{label}_MPU6050_module", imu, MAT_SENSOR),
              (f"{label}_MPU6050_IC", imu_ic, MAT_CHIP)]

    # Two 6x6x5 mm through-hole momentary switches mounted on the perfboard.
    # The long cap posts bridge the gap from the switch body to the enclosure lid.
    for idx, bx in enumerate((32, 56), 1):
        switch_body = centered_box(bx, -8, 11.1, 6.0, 6.0, 5.0)
        button_cap = cylinder(bx, -8, 13.6, 2.1, 6.8)
        parts += [(f"{label}_tact_switch_{idx}", switch_body, MAT_METAL),
                  (f"{label}_button_cap_{idx}", button_cap, MAT_BUTTON)]

    # A small printed pod identifier on the lid, separate and editable.
    try:
        tag = (cq.Workplane("XY")
               .text(label.replace("_", " "), 5.5, 0.45, kind="bold")
               .translate((48, 26, BASE_H + LID_H - 0.1)))
        parts.append((f"{label}_label", tag, MAT_BUTTON))
    except Exception:
        pass

    # Place the entire node in the paired-assembly layout.
    placed = []
    for name, shape, colour in parts:
        s = shape.rotate((0, 0, 0), (0, 0, 1), yaw).translate((offset_x, 0, 0))
        placed.append((name, s, colour))
    return placed


def build_assembly():
    assembly = cq.Assembly(name="PinSight_Paired_Controller_Pods_RevA")
    items = []
    items.extend(make_pod("OBSERVER_A", -82.0, 0.0))
    items.extend(make_pod("OBSERVER_B", 82.0, 0.0))
    for name, shape, colour in items:
        assembly.add(shape, name=name, color=colour)
    return assembly, items


if __name__ == "__main__":
    asm, parts = build_assembly()
    step_path = OUT / "PinSight_Paired_Controllers.step"
    stl_path = OUT / "PinSight_Paired_Controllers.stl"
    asm.save(str(step_path), exportType="STEP", mode="default")
    # STL is a preview/printing mesh only; STEP is the neutral CAD exchange file.
    compound = cq.Compound.makeCompound([shape.val() for _, shape, _ in parts])
    cq.exporters.export(compound, str(stl_path), tolerance=0.15, angularTolerance=0.1)
    print(f"Wrote {step_path}")
    print(f"Wrote {stl_path}")
    print(f"Parts: {len(parts)}")
