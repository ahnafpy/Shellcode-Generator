input_path = r"C:\Users\Administrator\Downloads\donut_v1.1\loader.bin"  # replace with your desired donut bin file
output_path = r"C:\Users\Administrator\Desktop\Shellcode.txt"   # output path according to your need

with open(input_path, "rb") as f:
    content = f.read()

with open(output_path, "w") as out:
    out.write("unsigned char shellcode[] = {\n")
    for i in range(0, len(content), 16):
        line = content[i:i+16]
        line_str = ", ".join(f"0x{b:02x}" for b in line)
        if i + 16 >= len(content):
            out.write(f"    {line_str}\n")
        else:
            out.write(f"    {line_str},\n")
    out.write("};\n")
    out.write(f"unsigned int shellcode_len = sizeof(shellcode);\n") 

print(f"C++ shellcode array written to {output_path}")

