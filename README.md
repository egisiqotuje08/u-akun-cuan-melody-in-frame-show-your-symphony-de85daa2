# Melody in Frame: Show Your SYMPHONY Prelude Notes

[![make.fun competition](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![Rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/egisiqotuje08/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![Reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/egisiqotuje08/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

Bounty: <https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2>

## The entry

One 1024x1024 PNG of a "Your Melody" score card, rendered entirely from code
by `main.ts` on Node 22 with the standard library only.

- Eight-note melody: **G A B C D C B G**, each note drawn as a filled note
  head on a five-line treble staff, with a treble clef built from arcs and
  lines, and every note labelled with its letter name.
- **Melody No. 2048**, set large in its own plate beneath the staff.

The melody line and the Melody No. are presented values composed for this
entry. They are not a claim of an on-chain SYMPHONY Prelude registration.

## How it renders

`main.ts` contains a small software rasterizer (antialiased rect, ellipse,
line, polygon and arc primitives), a hand-defined stroke font covering every
character used in the image, and a hand-built PNG encoder that writes the
IHDR, IDAT and IEND chunks with real CRC-32 values over `node:zlib` deflate.
There is no network access, no clock read, no randomness, no downloaded
image and no downloaded font, so two runs are byte-identical.

```
node main.ts                              # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=. node main.ts         # writes ./entry.png
```

## Files

| Path | Purpose |
|------|---------|
| `main.ts` | entry point; renders `entry.png` |
| `entry.png` | the committed 1024x1024 entry image |
| `SCORECARD.md` | eight candidate concepts scored per judge criterion |
| `tools/checkimg.py` | ASCII preview, ink stats and edge-safety check |
| `tools/geometry.py` | staff-line and note-head geometry verification |
| `tools/zoom.py` | region zoom helper for inspection |

## Verification (recorded 28 Nov 2026)

Two runs produced the same sha256
(`b4b1abf0997d22497e3de9fd8a461c076ee6e388ea0f99d220647fbcd4949f00`); the
file is 1024x1024 and 39,028 bytes, well inside the 1 MiB cap. Whole-image
OCR (tesseract `--psm 4`) reads `SYMPHONY PRELUDE`, `YOUR MELODY`,
`GABCDCBG`, `MELODY NO.` and `MELODY NO. 2048`; a zoomed OCR crop reads the
plate number as `2048` and the letter-name row as `GABCDCBG`. The geometry
check finds five staff lines at y=350/390/430/470/510, eight evenly spaced
note heads at x≈300..804, and no ink inside the outer 40 px border.

## License

MIT. See [LICENSE](LICENSE).
