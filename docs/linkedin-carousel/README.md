# Swarmway LinkedIn Carousel

Four-slide LinkedIn document carousel (portrait 4:5, 1080 × 1350 px per slide)
built from the real deployed-frontend screenshots in `assets/` (copies of
`docs/linkedin-images/`).

## Files

| File | Description |
| --- | --- |
| `Swarmway_LinkedIn_Carousel.pdf` | Final 4-page PDF — upload directly to LinkedIn |
| `carousel.html` | Editable design source (light editorial layout, app fonts) |
| `build_carousel.py` | Slices the full-page capture into slides + assembles PDF |
| `fullpage.png` | Full-page capture of `carousel.html` at 1080px wide |
| `previews/slide-1.png` … `slide-4.png` | Individual 1080 × 1350 slide previews |
| `assets/*.png` | Source screenshots (copies of `docs/linkedin-images/`) |

## Slides

1. **Many robots. One shared floor.** — landing page hook
2. **Paths that never collide.** — 3D workspace board + inspector
3. **Optimality, one conflict at a time.** — live CBS solve, Constraint Tree explorer
4. **Built to be verified, not just shown.** — Benchmarks page, run `20261105-1754-5db8a24-dirty-headline`

## Regenerate

1. Edit `carousel.html` (copy or refresh images in `assets/` first if needed).
2. Open `carousel.html` in a browser and take a **full-page screenshot at
   max width 1080**; save it as `fullpage.png` in this folder.
   (In the OpenCode desktop browser: open the file, then capture full page
   with maxWidth 1080.)
3. From the repo root:

```bash
uv run --with pillow python docs/linkedin-carousel/build_carousel.py
```

This slices `fullpage.png` (slide tops at 0 / 1390 / 2780 / 4170 CSS px, each
1080 × 1350) into `previews/slide-*.png` and assembles
`Swarmway_LinkedIn_Carousel.pdf` (4 pages, 518 × 648 pt at 150 dpi).

## Facts used (verified against repo artifacts)

- CBS: 13/24 solved, median sum-of-costs 226 where it solves
- Prioritized: 20/24 solved, median SoC 336.5 — faster, costlier
- Run ID: `20261105-1754-5db8a24-dirty-headline` (`frontend/public/benchmarks/summary.json`)
- Live app: https://swarm-way.vercel.app/ · Video: https://youtu.be/No3Ur-CroiA
