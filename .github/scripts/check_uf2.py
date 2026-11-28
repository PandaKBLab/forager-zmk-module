"""Check the UF2 files against the nice!nano 0.6.0 / S140 6.1.1 boot layout."""
import struct
import sys
from pathlib import Path

START = 0x26000
END = 0xAD000
EXPECTED = {f"{part}-super-nrf52840.uf2" for part in ("forager-left", "forager-right", "settings-reset")}


def check(path):
    data = path.read_bytes()
    if not data or len(data) % 512:
        raise ValueError(f"{path}: incomplete UF2 file")

    blocks = len(data) // 512
    addresses = set()
    numbers = set()
    reset = None
    for offset in range(0, len(data), 512):
        magic0, magic1, flags, addr, size, number, count, family = struct.unpack_from("<8I", data, offset)
        end_magic, = struct.unpack_from("<I", data, offset + 508)
        if (magic0, magic1, end_magic) != (0x0A324655, 0x9E5D5157, 0x0AB16F30):
            raise ValueError(f"{path}: invalid UF2 signature at {offset}")
        if flags != 0x2000 or family != 0xADA52840 or size != 256:
            raise ValueError(f"{path}: expected nRF52840 application payload")
        if not (START <= addr and addr + size <= END and addr % 256 == 0):
            raise ValueError(f"{path}: unsupported flash address {addr:#x}")
        if number >= blocks or count != blocks or number in numbers or addr in addresses:
            raise ValueError(f"{path}: invalid block sequence at {addr:#x}")
        numbers.add(number)
        addresses.add(addr)
        if addr == START:
            sp, reset = struct.unpack_from("<II", data, offset + 32)
            if not (0x20000000 < sp <= 0x20040000 and sp % 4 == 0):
                raise ValueError(f"{path}: invalid initial stack pointer {sp:#x}")
    if reset is None or not reset & 1 or (reset & ~0xFF) not in addresses:
        raise ValueError(f"{path}: missing or invalid application reset vector")
    print(f"{path.name}: application {min(addresses):#x}..{max(addresses) + 255:#x}, reset {reset:#x}")


if __name__ == "__main__":
    files = sorted(Path(sys.argv[1]).glob("*.uf2"))
    if {path.name for path in files} != EXPECTED:
        raise SystemExit(f"Expected {sorted(EXPECTED)}, found {[p.name for p in files]}")
    for image in files:
        check(image)
