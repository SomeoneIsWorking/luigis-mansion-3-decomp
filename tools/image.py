"""The program module the tools read, and its unwind table."""

import argparse
import pathlib
import struct


def add_argument(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("image", type=pathlib.Path, help="main.elf as Hotel Luigi's setup writes it (targets/exefs/main.elf)")


def load(path: pathlib.Path) -> bytes:
    """The module as it lies in memory, from address 0."""
    elf = path.read_bytes()
    if elf[:6] != b"\x7fELF\x02\x01":
        raise SystemExit(f"{path} is not a 64-bit little-endian ELF")
    table, count = struct.unpack_from("<Q", elf, 32)[0], struct.unpack_from("<H", elf, 56)[0]
    memory = bytearray()
    for index in range(count):
        kind, _, offset, address, _, size, memory_size, _ = struct.unpack_from("<IIQQQQQQ", elf, table + 56 * index)
        if kind != 1:
            continue
        memory.extend(bytes(max(0, address + memory_size - len(memory))))
        memory[address : address + size] = elf[offset : offset + size]
    return bytes(memory)


def function_starts(image: bytes) -> list[int]:
    """Entries of the module's sorted unwind table (.eh_frame_hdr)."""
    module = struct.unpack_from("<I", image, 4)[0]
    if image[module : module + 4] != b"MOD0":
        raise SystemExit("not a Switch module: no MOD0 header")
    table = module + struct.unpack_from("<i", image, module + 16)[0]
    if image[table : table + 4] != bytes.fromhex("011b033b"):
        raise SystemExit("the unwind table has an unknown form")
    count = struct.unpack_from("<I", image, table + 8)[0]
    entries = struct.iter_unpack("<ii", image[table + 12 : table + 12 + 8 * count])
    return [table + start for start, _ in entries]
