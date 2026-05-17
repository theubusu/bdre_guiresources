import struct
import sys
import os

PALS = []

def ope(id):
    my_pals = []
    res_file = open(f"res/{id}.res", "rb")
    while True:
        unk = res_file.read(36)
        if not unk:
            break #eof
        
        pal = struct.unpack('>I', res_file.read(4))[0]
        res_file.read(8)
        my_pals.append(hex(pal))
        
    print(f"{id}\n{set(my_pals)}\n")
    for p in my_pals:
        PALS.append(int(p, 16))
    
        
for name in sorted(os.listdir("res")):
    if name.lower().endswith(".img"):
        ope(name[:-4])

    
palset = set(PALS)

for n in palset:
    print(hex(n))
    
print(f"\n{len(palset)}")