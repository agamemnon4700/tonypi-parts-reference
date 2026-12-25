"""Print the holes in Hiwonder's bracket DXF drawings (mm). Standard library only.

Usage: python dxf_measure.py <folder that holds the .DXF files>

Coordinates are measured from the leftmost and lowest holes on each drawing sheet.
A sheet holds several views, so compare holes within one view: those differences
are the real spacings (the drawings are 1:1).
"""
import collections
import pathlib
import sys


def pairs(path):
    lines = path.read_text(encoding="gbk", errors="replace").splitlines()
    return [(int(lines[i]), lines[i + 1].strip()) for i in range(0, len(lines) - 1, 2)]


def circles(path):
    """Circles in the model space and in the blocks it inserts."""
    blocks, model = {}, []
    block = entity = section = None
    p = pairs(path)
    for i, (code, value) in enumerate(p):
        if code == 0:
            if value == "SECTION":
                section = p[i + 1][1]
                continue
            if section not in ("BLOCKS", "ENTITIES"):
                continue
            if value == "BLOCK":
                block, entity = [], {"type": value}
                continue
            if value in ("ENDBLK", "ENDSEC"):
                block = entity = None
                continue
            entity = {"type": value}
            (block if block is not None else model).append(entity)
        elif entity is not None:
            entity[code] = value
            if entity["type"] == "BLOCK" and code == 2:
                blocks[value] = block

    def walk(entities, dx=0.0, dy=0.0, depth=0):
        for e in entities:
            x, y = float(e.get(10, 0)), float(e.get(20, 0))
            if e["type"] == "CIRCLE":
                yield x + dx, y + dy, 2 * float(e[40])
            elif e["type"] == "INSERT" and depth < 4:
                yield from walk(blocks.get(e.get(2), []), dx + x, dy + y, depth + 1)

    return list(walk(model))


def main(folder):
    files = sorted(pathlib.Path(folder).rglob("*.DXF"))
    if not files:
        sys.exit("No .DXF files found.")
    for path in files:
        found = circles(path)
        print(f"== {path.stem}: {len(found)} holes")
        if not found:
            continue
        x0 = min(x for x, _, _ in found)
        y0 = min(y for _, y, _ in found)
        sizes = collections.Counter(round(d, 1) for _, _, d in found)
        print("   diameters:", ", ".join(f"{d} mm x{n}" for d, n in sorted(sizes.items())))
        for x, y, d in sorted(found, key=lambda c: (-c[1], c[0])):
            print(f"   x={x - x0:7.2f}  y={y - y0:7.2f}  d={d:.2f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
