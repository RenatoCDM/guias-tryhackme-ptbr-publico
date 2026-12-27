from pathlib import Path
import struct
import sys
import zlib
from zipfile import ZipFile


def read_without_crc(archive, info):
    archive.fp.seek(info.header_offset)
    header = archive.fp.read(30)
    fields = struct.unpack("<IHHHHHIIIHH", header)
    if fields[0] != 0x04034B50:
        raise ValueError("Invalid local header")
    name_len, extra_len = fields[-2:]
    archive.fp.seek(name_len + extra_len, 1)
    data = archive.fp.read(info.compress_size)
    if info.compress_type == 8:
        return zlib.decompress(data, -15)
    if info.compress_type == 0:
        return data
    raise ValueError(f"Unknown compression: {info.compress_type}")

jar = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("Extreme.jar")
out = jar.parent / "extreme_extract"
out.mkdir(exist_ok=True)
with ZipFile(jar) as archive:
    for index, info in enumerate(archive.infolist()):
        name = info.filename
        print(index, repr(name[:60]), len(name), info.file_size, hex(info.CRC))
        if name in {"0.class", "1.class", "c.class"} and info.file_size > 100:
            data = read_without_crc(archive, info)
            if data.startswith(b"\xca\xfe\xba\xbe"):
                target = out / f"{index}_{name}"
                target.write_bytes(data)
                print("  extracted:", target.name)
