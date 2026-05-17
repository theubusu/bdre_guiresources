import struct
import sys
import os
import numpy as np
from PIL import Image

def load_palette(palette_file):
    palette_size = os.path.getsize(palette_file)

    with open(palette_file, "rb") as f:
        palette_data = f.read() 
     
    palette = []
    for i in range(int(palette_size/4)):
        a = palette_data[i*4 + 0]
        r = palette_data[i*4 + 1]
        g = palette_data[i*4 + 2]
        b = palette_data[i*4 + 3]  
        palette.extend([r, g, b, a])
        
    return palette

def ope(id):
    img_file = open(f"res/{id}.img", "rb")
    res_file = open(f"res/{id}.res", "rb")
    
    with open(f"res/{id}.nam", "r") as namfile:
        NAMES = [line.strip() for line in namfile]
        
    output_folder = f"out/{id}"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    i = 0
    while True:
        image_id = res_file.read(4)
        if not image_id:
            break #eof
        
        image_id = struct.unpack('>I', image_id)[0]
        image_type = struct.unpack('>I', res_file.read(4))[0]
        sub_type = struct.unpack('>I', res_file.read(4))[0]
        res_file.read(4)    #unused/padding
        
        width = struct.unpack('>I', res_file.read(4))[0]
        height = struct.unpack('>I', res_file.read(4))[0]
        un1 = struct.unpack('>I', res_file.read(4))[0]
        un2 = struct.unpack('>I', res_file.read(4))[0]
        
        un3 = struct.unpack('>I', res_file.read(4))[0]
        palette_id = struct.unpack('>I', res_file.read(4))[0]
        size = struct.unpack('>I', res_file.read(4))[0]
        res_file.read(4)     #unused/padding
    
        name = NAMES[i]
    
        print(f"{i}. ID: {hex(image_id)} {width}x{height}, type: {image_type}, palette: {hex(palette_id)}, size: {size}, img off: {img_file.tell()}, name: {name}")
    
        out_path = os.path.join(output_folder, f"{i}_{name}.png")
    
        data = img_file.read(size)
        
        if data.startswith(b"\x89PNG"):
            print("- PNG format")
            image = data
            with open(out_path, "wb") as outf:
                outf.write(image)
            
        elif width*height == size:
            print("- Bitmap format")

            img = np.frombuffer(data, dtype=np.uint8).reshape((height, width))
            image = Image.fromarray(img, mode="P")
            
            pal_path = f"pal/{hex(palette_id)}.pal"
            if os.path.isfile(pal_path):
                print("- Use palette")
                palette = load_palette(pal_path)
                image.putpalette(palette, rawmode="RGBA")
            else:
                print("- Not found palette")
                
            image.save(out_path)
        
        else:
            print("- this image has unknown format, skipping !")
    
        pad = ((size + 0xF) & ~0xF) - size    
        img_file.read(pad)
        i += 1
        
if sys.argv[1] == "all":
    for name in sorted(os.listdir("res")):
        if name.lower().endswith(".img"):
            print(f"\n== {name} ==")
            ope(name[:-4])
else:
    ope(sys.argv[1])