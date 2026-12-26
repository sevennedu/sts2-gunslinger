import struct, sys, os, re

pck = r"C:\Program Files (x86)\Steam\steamapps\common\Slay the Spire 2\SlayTheSpire2.pck"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sts2-refs", "pck")
pattern = re.compile(sys.argv[1] if len(sys.argv) > 1 else r"localization/(eng|ptb)/")
list_only = len(sys.argv) > 2 and sys.argv[2] == "list"

with open(pck, "rb") as f:
    magic = f.read(4)
    assert magic == b"GDPC", magic
    pack_ver, vmaj, vmin, vpat = struct.unpack("<4I", f.read(16))
    flags = 0
    file_base = 0
    dir_ofs = None
    if pack_ver >= 2:
        flags, file_base = struct.unpack("<IQ", f.read(12))
        if pack_ver >= 3:
            dir_ofs = struct.unpack("<Q", f.read(8))[0]
    print("pack", pack_ver, vmaj, vmin, vpat, "flags", flags, "base", file_base, "dir", dir_ofs)
    if dir_ofs is not None:
        f.seek(dir_ofs)
    else:
        f.read(16 * 4)
    count = struct.unpack("<I", f.read(4))[0]
    print("files", count)
    n = 0
    for _ in range(count):
        sl = struct.unpack("<I", f.read(4))[0]
        path = f.read(sl).rstrip(b"\0").decode("utf-8", "replace")
        ofs, size = struct.unpack("<QQ", f.read(16))
        md5 = f.read(16)
        fflags = struct.unpack("<I", f.read(4))[0] if pack_ver >= 2 else 0
        if pattern.search(path):
            n += 1
            if list_only:
                print(path, size)
                continue
            pos = f.tell()
            f.seek(file_base + ofs)
            data = f.read(size)
            f.seek(pos)
            rel = path.replace("res://", "")
            dst = os.path.join(out, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "wb") as o:
                o.write(data)
    print("matched", n)
