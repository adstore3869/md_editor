"""
ESP32 + SG90 Servo Wall Switch Pusher Case
Build123d implementation for 3D printing

Components:
- ESP32 WROOM-32 with USB-C
- SG90 Servo Motor
- Wall mount mechanism
- Switch pusher arm

Author: Generated for ESP32 Remote Switch Project
"""

from build123d import *
from ocp_vscode import show, show_object, set_port, set_defaults, Camera

# Set up OCP VSCode viewer
set_defaults(reset_camera=Camera.KEEP)

# ============================================================================
# PARAMETERS - Adjust these to fit your specific components
# ============================================================================

# ESP32 WROOM-32 dimensions (with some clearance)
esp32_length = 50.0
esp32_width = 28.0
esp32_height = 13.0
usb_c_width = 10.0
usb_c_height = 4.0

# SG90 Servo dimensions
servo_length = 23.0
servo_width = 12.5
servo_height = 29.0
servo_mount_hole_spacing = 28.0  # Distance between mounting holes
servo_mount_hole_diameter = 2.0
servo_shaft_offset = 6.0  # Distance from servo body to shaft center

# Case parameters
wall_thickness = 2.0
clearance = 0.5
case_width = esp32_width + servo_width + wall_thickness * 3 + clearance * 2
case_length = max(esp32_length, servo_mount_hole_spacing + 10) + wall_thickness * 2
case_height = max(esp32_height, servo_height) + wall_thickness * 2

# Wall mount parameters
mount_hole_diameter = 3.5  # For standard wall screws
mount_hole_spacing = 40.0

# Servo arm parameters
arm_length = 30.0  # Length of pusher arm
arm_width = 8.0
arm_thickness = 3.0
servo_horn_diameter = 7.0  # Servo horn attachment

# ============================================================================
# MAIN CASE BODY
# ============================================================================

with BuildPart() as case_body:
    with BuildSketch() as case_outline:
        Rectangle(case_length, case_width)
    extrude(amount=case_height)

    # Hollow out the interior
    with BuildSketch(Plane.XY.offset(wall_thickness)) as interior:
        offset(case_outline.sketch, amount=-wall_thickness)
    extrude(amount=case_height - wall_thickness, mode=Mode.SUBTRACT)

    # ESP32 compartment
    with BuildSketch(Plane.XY.offset(wall_thickness)) as esp32_area:
        with Locations((0, servo_width/2 + wall_thickness/2, 0)):
            Rectangle(esp32_length + clearance, esp32_width + clearance)
    extrude(amount=esp32_height + clearance, mode=Mode.SUBTRACT)

    # USB-C port cutout (on the side)
    with BuildSketch(Plane.XZ.offset(-case_width/2)) as usb_cutout:
        with Locations((0, wall_thickness + esp32_height/2, 0)):
            Rectangle(usb_c_width + 1, usb_c_height + 1)
    extrude(amount=wall_thickness + 2, mode=Mode.SUBTRACT)

    # Servo compartment
    with BuildSketch(Plane.XY.offset(wall_thickness)) as servo_area:
        with Locations((0, -(esp32_width/2 + wall_thickness/2), 0)):
            Rectangle(servo_length + clearance, servo_width + clearance)
    extrude(amount=servo_height + clearance, mode=Mode.SUBTRACT)

    # Servo shaft hole (extends to top of case)
    with BuildSketch(Plane.XY.offset(wall_thickness)) as servo_shaft:
        with Locations((servo_shaft_offset, -(esp32_width/2 + wall_thickness/2), 0)):
            Circle(4.0)  # Hole for servo shaft to extend through
    extrude(amount=case_height, mode=Mode.SUBTRACT)

    # Servo wire slot
    with BuildSketch(Plane.XY.offset(wall_thickness)) as wire_slot:
        with Locations((case_length/2 - 5, -(esp32_width/2 + wall_thickness/2), 0)):
            Rectangle(6, 4)
    extrude(amount=5, mode=Mode.SUBTRACT)

    # Wall mounting holes on back
    with BuildSketch(Plane.XY) as mount_holes_sketch:
        with Locations((mount_hole_spacing/2, 0), (-mount_hole_spacing/2, 0)):
            Circle(mount_hole_diameter/2)
    extrude(amount=wall_thickness + 1, mode=Mode.SUBTRACT)

    # Screw posts for lid
    screw_post_positions = [
        (case_length/2 - 5, case_width/2 - 5),
        (case_length/2 - 5, -(case_width/2 - 5)),
        (-(case_length/2 - 5), case_width/2 - 5),
        (-(case_length/2 - 5), -(case_width/2 - 5))
    ]

    with BuildSketch(Plane.XY.offset(wall_thickness)) as posts:
        with Locations(*screw_post_positions):
            Circle(3.0)
    extrude(amount=case_height - wall_thickness - 2)

    # Screw holes in posts
    with BuildSketch(Plane.XY.offset(case_height - 5)) as screw_holes:
        with Locations(*screw_post_positions):
            Circle(1.2)  # M2.5 screw hole
    extrude(amount=6, mode=Mode.SUBTRACT)

# ============================================================================
# LID/COVER
# ============================================================================

with BuildPart() as lid:
    # Main lid plate
    with BuildSketch() as lid_outline:
        Rectangle(case_length - 0.5, case_width - 0.5)
    extrude(amount=wall_thickness)

    # Reinforcement ribs
    with BuildSketch(Plane.XY.offset(wall_thickness)) as ribs:
        with Locations((0, 0)):
            Rectangle(case_length - 10, 1.5)
            Rectangle(1.5, case_width - 10)
    extrude(amount=2)

    # Screw holes for attachment
    with BuildSketch(Plane.XY) as lid_screw_holes:
        with Locations(*screw_post_positions):
            Circle(1.5)  # Clearance hole for M2.5 screw
    extrude(amount=wall_thickness + 1, mode=Mode.SUBTRACT)

    # Label area (recessed)
    with BuildSketch(Plane.XY.offset(wall_thickness - 0.5)) as label:
        with Locations((0, 0)):
            Rectangle(30, 15)
    extrude(amount=0.6, mode=Mode.SUBTRACT)

# ============================================================================
# SERVO PUSHER ARM
# ============================================================================

with BuildPart() as pusher_arm:
    # Main arm body
    with BuildSketch() as arm_sketch:
        Rectangle(arm_length, arm_width)
    extrude(amount=arm_thickness)

    # Servo horn attachment (standard servo horn pattern)
    with BuildSketch(Plane.XY) as horn_attach:
        with Locations((-(arm_length/2 - 8), 0)):
            Circle(servo_horn_diameter/2 + 1)  # Fit over servo horn
    extrude(amount=arm_thickness + 2)

    # Center hole for servo screw
    with BuildSketch(Plane.XY) as servo_screw:
        with Locations((-(arm_length/2 - 8), 0)):
            Circle(1.5)  # Servo horn screw hole
    extrude(amount=arm_thickness + 3, mode=Mode.SUBTRACT)

    # Pusher tip (rounded end)
    with BuildSketch(Plane.XY) as pusher_tip:
        with Locations((arm_length/2 - arm_width/2, 0)):
            Circle(arm_width/2)
    extrude(amount=arm_thickness)

    # Reinforcement ribs on arm
    with BuildSketch(Plane.XY.offset(arm_thickness)) as arm_ribs:
        with Locations((0, 0)):
            Rectangle(arm_length - 10, 1.5)
    extrude(amount=1.5)

# ============================================================================
# WALL MOUNT BRACKET (Optional reinforcement)
# ============================================================================

with BuildPart() as wall_bracket:
    # Simple L-bracket shape
    bracket_height = 15
    bracket_depth = 10

    with BuildSketch() as bracket_profile:
        with Locations((0, 0)):
            Rectangle(mount_hole_spacing + 20, bracket_depth)
    extrude(amount=wall_thickness)

    # Vertical part
    with BuildSketch(Plane.XZ.offset(bracket_depth/2)) as vertical:
        Rectangle(mount_hole_spacing + 20, bracket_height)
    extrude(amount=wall_thickness)

    # Mounting holes
    with BuildSketch(Plane.YZ.offset(0)) as bracket_holes:
        with Locations((0, bracket_height/2), (0, -bracket_height/2)):
            Circle(mount_hole_diameter/2)
    extrude(amount=mount_hole_spacing + 25, mode=Mode.SUBTRACT)

# ============================================================================
# DISPLAY IN OCP VSCODE
# ============================================================================

# Show all parts with different positions for visibility
show_object(case_body.part, name="Case_Body", options={"color": (100, 150, 200)})
show_object(lid.part.move(Location((0, 0, case_height + 10))),
           name="Lid", options={"color": (150, 200, 100)})
show_object(pusher_arm.part.move(Location((0, case_width + 20, 0))),
           name="Pusher_Arm", options={"color": (200, 100, 100)})
show_object(wall_bracket.part.move(Location((case_length + 20, 0, 0))),
           name="Wall_Bracket", options={"color": (200, 200, 100)})

# ============================================================================
# EXPORT STL FILES
# ============================================================================

def export_stl_files():
    """Export all parts as STL files for 3D printing"""
    case_body.part.export_stl("hardware/esp32_case_body.stl")
    lid.part.export_stl("hardware/esp32_case_lid.stl")
    pusher_arm.part.export_stl("hardware/servo_pusher_arm.stl")
    wall_bracket.part.export_stl("hardware/wall_bracket.stl")
    print("STL files exported successfully!")

# Uncomment to export:
# export_stl_files()

print("ESP32 Servo Switch Case Design Complete!")
print(f"Case dimensions: {case_length:.1f} x {case_width:.1f} x {case_height:.1f} mm")
print("\nTo export STL files, uncomment the export_stl_files() call at the end of the script")
