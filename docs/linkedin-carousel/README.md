# Swarmway LinkedIn Carousel

Four-slide LinkedIn document carousel (portrait 4:5, 1080 × 1350 px per slide)
built from the real deployed-frontend screenshots in `docs/linkedin-images/`.

## Files

| File | Description |
| --- | --- |
| `Swarmway_LinkedIn_Carousel.pdf` | Final 4-page PDF — upload directly to LinkedIn |
| `build_carousel.py` | Editable source: renders slides, PNG previews, and PDF |
| `previews/slide-1.png` … `slide-4.png` | Individual 1080 × 1350 slide previews |

## Slides

1. **Many robots. One shared floor.** — landing page hook (`01-landing.png`)
2. **Paths that never collide.** — 3D workspace board (`02-workspace-3d-board.png`)
3. **Optimality, one conflict at a time.** — live CBS solve, Constraint Tree explorer (`03-search-constraint-tree.png`)
4. **Built to be verified, not just shown.** — Benchmarks page, run `20261105-1754-5db8a24-dirty-headline` (`04-benchmarks.png`)

## Regenerate

From the repo root:

```bash
uv run --with pillow python docs/linkedin-carousel/build_carousel.py
```

This re-renders `previews/slide-*.png` and
`Swarmway_LinkedIn_Carousel.pdf` from the screenshots in
`docs/linkedin-images/`. To refresh the screenshots themselves, recapture the
live site at https://swarm-way.vercel.app/ into that folder with the same
filenames, then rerun the script.

Requires Pillow (fetched ephemerally by `uv run --with pillow`) and Arial
fonts under `C:\Windows\Fonts` (falls back to Segoe UI).

## Facts used (verified against repo artifacts)

- CBS: 13/24 solved, median sum-of-costs 226 where it solves
- Prioritized: 20/24 solved, median SoC 336.5 — faster, costlier
- Run ID: `20261105-1754-5db8a24-dirty-headline` (`frontend/public/benchmarks/summary.json`)
- Live app: https://swarm-way.vercel.app/ · Video: https://youtu.be/No3Ur-CroiA
