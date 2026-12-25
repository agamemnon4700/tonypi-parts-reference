# TonyPi parts reference

Mechanical sizes for the [Hiwonder TonyPi](https://www.hiwonder.com/products/tonypi) humanoid robot, collected for people who want to repair it, make covers for it, or build parts that bolt onto it. Unofficial; not affiliated with Hiwonder.

Checked 2026-12-25. Sizes are in millimeters with inches beside them.

## Start here

| I want to... | Read |
|---|---|
| Make or buy a bracket | [docs/brackets.md](docs/brackets.md) |
| Make a front or back cover | [docs/covers.md](docs/covers.md) |
| Know the robot's overall and joint sizes | [docs/body.md](docs/body.md) |
| Look up the servos and screws | [docs/servos.md](docs/servos.md) |
| Find the original files and other projects | [docs/sources.md](docs/sources.md) |

## The most useful fact

Across Hiwonder's LX-824HV bracket drawings, the servo horn pattern is almost always the same:

- four holes, **3.1 mm (0.12 in)**, on a circle **13 mm (0.51 in)** across (6.5 mm from center)
- around a center hole of about **8.2 mm (0.32 in)**

One exception: a face of the slanted U has its four holes on a **14 mm (0.55 in)** circle, turned 45 degrees.

## How far to trust this

Each figure says where it came from.

- **Drawing:** read out of Hiwonder's 1:1 DXF files with [tools/dxf_measure.py](tools/dxf_measure.py).
- **Published:** printed by Hiwonder on a product page, manual or diagram.
- **Community:** from someone else's model.
- **Measured:** taken from one owner's robot.
- **Estimate:** a guess or a design choice. Check it before you cut metal.

**Not confirmed:** that the brackets on a TonyPi are the same parts as Hiwonder's LX-824HV bracket set. The set's foot plate is a different size from TonyPi's published foot. Compare holes on your own robot first.

## Still missing

Corrections and measurements are welcome.

- Which bracket goes at which joint, and a screw list per joint
- Factory front and back cover drawings
- TonyPi foot plate hole pattern
- Servo output spline and mounting hole pattern (they may be in Hiwonder's servo CAD files)

## License

The text and tool here are MIT licensed. Vendor drawings and CAD files are **not** copied into this repo; [docs/sources.md](docs/sources.md) links to them.
