import sys
import os

folder = "."

for name in sorted(os.listdir(folder)):
    if name.lower().endswith(".res"):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            size = os.path.getsize(path)
            print(f"{name:<20} {int(size/48)}")