import struct
import sys
import os


def ope(id):
    res_file = open(f"res/{id}.res", "rb")
    
    with open(f"res/{id}.nam", "r") as namfile:
        NAMES = [line.strip() for line in namfile]
    i=0
    while True:
        
        unk = res_file.read(36)
        if not unk:
            break #eof
        
        pal = struct.unpack('>I', res_file.read(4))[0]
        res_file.read(8)
        
        if hex(pal) == sys.argv[1]:
            print(NAMES[i])
        i += 1
    
        
for name in sorted(os.listdir("res")):
    if name.lower().endswith(".img"):
        ope(name[:-4])
