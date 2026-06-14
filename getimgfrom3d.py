# import os
# import FreeCAD
# import FreeCADGui
# import ImportGui

# DATA_DIR = r"C:\Users\sriha\OneDrive\Desktop\cnn\data"

# azimuths = range(0, 360, 30)
# elevations = [15, 35, 55, 75]

# for part_id in os.listdir(DATA_DIR):

#     part_dir = os.path.join(DATA_DIR, part_id)

#     if not os.path.isdir(part_dir):
#         continue

#     model_dir = os.path.join(part_dir, "3d")
#     image_dir = os.path.join(part_dir, "images")

#     if not os.path.exists(model_dir):
#         continue

#     os.makedirs(image_dir, exist_ok=True)

#     igs_files = [
#         f for f in os.listdir(model_dir)
#         if f.lower().endswith((".igs", ".iges"))
#     ]

#     if not igs_files:
#         print(f"No IGS found for {part_id}")
#         continue

#     igs_path = os.path.join(model_dir, igs_files[0])

#     print(f"\nProcessing {part_id}")

#     doc = FreeCAD.newDocument(part_id)

#     ImportGui.insert(
#         igs_path,
#         doc.Name
#     )

#     view = FreeCADGui.ActiveDocument.ActiveView

#     view.viewFront()
#     view.fitAll()

#     base_rot = view.getCameraOrientation()

#     count = 0

#     for el in elevations:

#         for az in azimuths:

#             rot_az = FreeCAD.Rotation(
#                 FreeCAD.Vector(0, 0, 1),
#                 az
#             )

#             rot_el = FreeCAD.Rotation(
#                 FreeCAD.Vector(1, 0, 0),
#                 -el
#             )

#             rot = (
#                 rot_az
#                 .multiply(rot_el)
#                 .multiply(base_rot)
#             )

#             view.setCameraOrientation(rot)

#             view.fitAll()
#             view.redraw()

#             filename = (
#                 f"{part_id}"
#                 f"_az{az:03d}"
#                 f"_el{el:02d}.png"
#             )

#             output_file = os.path.join(
#                 image_dir,
#                 filename
#             )

#             view.saveImage(
#                 output_file,
#                 512,
#                 512,
#                 "Transparent"
#             )

#             count += 1

#     print(f"Saved {count} images")

#     FreeCAD.closeDocument(doc.Name)

# print("\nDONE")


import os
import shutil
import FreeCAD
import FreeCADGui
import ImportGui

DATA_DIR = r"C:\Users\sriha\OneDrive\Desktop\cnn\data"

azimuths   = range(0, 360, 15)
elevations = [-75, -55, -35, -15, 15, 35, 55, 75]

for part_id in os.listdir(DATA_DIR):

    part_dir = os.path.join(DATA_DIR, part_id)

    if not os.path.isdir(part_dir):
        continue

    model_dir = os.path.join(part_dir, "3d")
    image_dir = os.path.join(part_dir, "images")

    if not os.path.exists(model_dir):
        continue

    igs_files = [
        f for f in os.listdir(model_dir)
        if f.lower().endswith((".igs", ".iges"))
    ]

    if not igs_files:
        print(f"No IGS found for {part_id}, skipping")
        continue

    # Clear old renders
    if os.path.exists(image_dir):
        shutil.rmtree(image_dir)
    os.makedirs(image_dir)

    igs_path = os.path.join(model_dir, igs_files[0])
    print(f"\nProcessing {part_id}")

    doc = FreeCAD.newDocument(part_id)
    ImportGui.insert(igs_path, doc.Name)

    view = FreeCADGui.ActiveDocument.ActiveView
    view.viewFront()
    view.fitAll()

    base_rot = view.getCameraOrientation()

    count = 0
    total = len(azimuths) * len(elevations)

    for el in elevations:
        for az in azimuths:

            rot_az = FreeCAD.Rotation(
                FreeCAD.Vector(0, 0, 1),
                az
            )
            rot_el = FreeCAD.Rotation(
                FreeCAD.Vector(1, 0, 0),
                -el
            )
            rot = (
                rot_az
                .multiply(rot_el)
                .multiply(base_rot)
            )

            view.setCameraOrientation(rot)
            view.fitAll()
            view.redraw()

            # encode negative elevation with 'n' prefix so filename is safe
            el_str = f"n{abs(el):02d}" if el < 0 else f"p{el:02d}"

            filename = (
                f"{part_id}"
                f"_az{az:03d}"
                f"_el{el_str}.png"
            )

            output_file = os.path.join(image_dir, filename)

            view.saveImage(
                output_file,
                512,
                512,
                "Transparent"
            )

            count += 1
            print(f"  [{count}/{total}] az={az:3d} el={el:3d}")

    print(f"  Done — {count} images saved")
    FreeCAD.closeDocument(doc.Name)

print("\nDONE")