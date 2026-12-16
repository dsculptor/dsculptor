# Fractals

> *"Clouds are not spheres, mountains are not cones, coastlines are not circles,
> and bark is not smooth, nor does lightning travel in a straight line."*
> — Benoît Mandelbrot, *The Fractal Geometry of Nature* (1982)

Fractals are patterns with structure at many scales.
Zoom in and the object keeps answering with more detail.

This repo renders eight classic examples with Python, then uses them as a lens
for thinking about software architecture.

<p align="center">
  <a href="../../gallery/mandelbrot.png">
    <img src="../../gallery/mandelbrot.png" alt="Mandelbrot set" width="680"/>
  </a>
</p>

## Hierarchical tour

1. [`history.md`](./history.md) — where the "monster curves" came from.
2. [`algorithms.md`](./algorithms.md) — three ways to generate fractals.
3. [`gallery.md`](./gallery.md) — the rendered images in this repo.
4. [`in-the-wild.md`](./in-the-wild.md) — where fractals show up outside math.
5. [`software.md`](./software.md) — why good codebases often feel fractal.

## One-minute definition

A fractal usually has three traits:

- **Self-similarity** — parts resemble the whole.
- **Detail at every scale** — zooming in does not make it simple.
- **Non-integer dimension** — rougher than a line, less full than a plane.

For a self-similar set of `N` copies scaled by `1/r`, dimension is:

```text
D = log(N) / log(r)
```

| Shape | Dimension |
|---|---:|
| Cantor ternary set | `log 2 / log 3 ≈ 0.631` |
| Koch snowflake perimeter | `log 4 / log 3 ≈ 1.262` |
| Sierpinski triangle | `log 3 / log 2 ≈ 1.585` |
| Mandelbrot boundary | exactly `2` |

## Run the renderers

```bash
git clone git@github.com:dsculptor/dsculptor.git
cd dsculptor
uv sync
uv run build-all
```

Renderer docs live in [`../../fractals/README.md`](../../fractals/README.md).

## Key Files

| Path | Purpose |
|---|---|
| [`../../README.md`](../../README.md) | Compact profile view |
| [`../../fractals/README.md`](../../fractals/README.md) | Renderer usage and internals |
| [`../../gallery/`](../../gallery/) | Generated PNG gallery |
