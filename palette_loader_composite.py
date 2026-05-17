import struct

APPLI_BASE_PAL_OFFS = 0x2968718
FIRST_PAL_ADDR = 0x2d68718

pal_file = open("composite_palettes.bin", "rb")
appli = open("../OS_/usr/local/bdre11g/balthasar2/bin/Appli", "rb")

for i in range(26):
    pal_id = struct.unpack('>I', pal_file.read(4))[0]
    unk1 = struct.unpack('>I', pal_file.read(4))[0] #4
    unk2 = struct.unpack('>I', pal_file.read(4))[0] #1
    unk3 = struct.unpack('>I', pal_file.read(4))[0] #0
    unk4 = struct.unpack('>I', pal_file.read(4))[0] #256
    unk5 = struct.unpack('>I', pal_file.read(4))[0]
    pal_address = struct.unpack('>I', pal_file.read(4))[0]
    
    print(f"PAL {hex(pal_id)}, ADDRESS: {hex(pal_address)}, unk5: {unk5}")
    
    #pal_offset_in_appli = APPLI_BASE_PAL_OFFS + (pal_address - FIRST_PAL_ADDR)
    #pal_size_bytes = pal_size*(int(color_size/8))
    
    #print(f"- offs: {pal_offset_in_appli}, size: {pal_size_bytes}")
    #total_size += pal_size_bytes
    
    #appli.seek(pal_offset_in_appli)
    #pal_d = appli.read(pal_size_bytes)
    
    #with open(f"pal/{hex(pal_id)}.pal", "wb") as outf:
    #    outf.write(pal_d)
    