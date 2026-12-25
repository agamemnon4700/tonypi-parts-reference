# Brackets

## Hiwonder's LX-824HV bracket set (from the drawings)

Source: `Bracket.rar` in [Hiwonder's LX-824HV drawings folder](https://drive.google.com/drive/folders/1eRquX3Mo_XX6xnQUlwl2nR_cqLMPjrNA). It holds 1:1 DXF and IGS files. The archive is dated 2018 and does not name TonyPi.

| Part (file name) | Outside size, mm | inches | Horn hole positions |
|---|---|---|---|
| Long U (长U支架) | 64.5 x 56 x 25 | 2.54 x 2.20 x 0.98 | axis 52 from the outer face of the base, 12.5 from the arm tip |
| Short U (短U支架) | 42.5 x 56 x 25 | 1.67 x 2.20 x 0.98 | axis 30 from the outer face of the base, 12.5 from the arm tip |
| Slanted U (斜U支架) | 56 wide, views of 46.3 and 41.0 | 2.20; 1.82 and 1.61 | see the drawing |
| U beam (U梁) | 90 x 30 x 44 | 3.54 x 1.18 x 1.73 | three patterns along the 90 length, at 11.5, 45 and 78.5 |
| L (L架) | legs 30 and 37, 25 wide | 1.18, 1.46, 0.98 | 12.5 from each rounded tip |
| Straight link (一字支架) | 63 x 25 x 2 | 2.48 x 0.98 x 0.08 | two patterns 38 (1.50) apart, center to center |
| Multi-function (多功能支架) | 58.3 x 37 x 25.5 | 2.30 x 1.46 x 1.00 | three patterns, plus pairs of 3.8 to 3.9 holes 10 apart |
| Foot plate (脚板) | 63 x 123 x 2 | 2.48 x 4.84 x 0.08 | patterns as above, plus six 15.8 lightening holes |

The foot plate is **not** TonyPi's: Hiwonder's TonyPi diagram gives a foot of 113 x 78.5 mm.

To get every hole coordinate, download the archive yourself, extract it (7-Zip handles the Chinese file names) and run:

```powershell
python tools/dxf_measure.py path\to\extracted
```

## Brackets sold separately by Hiwonder (published)

[Double-shaft servo frame / bracket](https://www.hiwonder.com/products/double-shaft-servo-frame-bracket), listed for LX-824 among other servos. The page does not mention TonyPi. Sizes as printed; axis order is not defined.

| Frame | Size, mm | Aluminium | Weight |
|---|---|---|---|
| Long U | 56 x 64 x 25 | 2 mm | 22 g |
| Short U | 56 x 44 x 25 | 2 mm | 16.5 g |
| Big cross U | 55 x 34 x 55 | 1.5 mm | 19.5 g |
| Big U | 54 x 33 x 23 | 1 mm | 7.8 g |
| Small U | 43 x 27 x 23 | 1 mm | 6 g |
| Side cover | 42.5 x 13 x 42.5 | 1 mm | 7 g |
| Small U connector | 43 x 22 x 42 | 1 mm | 9.4 g |

The short U is 44 mm here and 42.5 mm in the drawing. Measure before relying on either.

## Cheaper look-alikes (MG995 / MG996R sets)

Sets sold as "multi-functional bracket, long U, short U, L" for MG996R-class servos look similar and have close outside sizes (for example a [long U of 64.5 x 56 x 25.5](https://racer.lt/item/servo-bracket-u-type-l-type-normal-type-multifunction-type-optional-for-mg995-mg996-servo-8116.html), seller figure). **Fit to the LX-824HV is unverified.** The LX-824HV body is 51.1 mm on its long axis, and the horn holes may differ. Compare against the 13 mm pattern before buying several.
