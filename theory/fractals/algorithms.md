# Fractal Algorithms

Most famous fractals in this repo come from three families.
Each family starts with a tiny rule and lets repetition reveal the shape.

## 1. Escape-time

For each pixel, treat its position as a complex number and iterate:

```text
z ← f(z, c)
```

Ask how quickly `|z|` escapes to infinity.
Points that never escape form the dark body; escaped points are colored by speed.

Examples:

- Mandelbrot set
- Julia sets
- Burning Ship
- Newton fractal, with convergence basins instead of escape speed

## 2. Iterated Function Systems

Pick a weighted affine map, apply it, plot the point, and repeat.
This is the chaos game: randomness converges to a deterministic attractor.

Examples:

- Sierpinski triangle
- Barnsley fern

## 3. L-systems

Start with a string.
Rewrite every symbol using production rules.
Then let a turtle walk the final string.

Examples:

- Koch snowflake
- Recursive tree

## Comparison

| Family | Mental model | Good for |
|---|---|---|
| Escape-time | iterate each pixel | complex-plane boundaries |
| IFS | compose transformations | self-similar attractors |
| L-system | rewrite instructions | branching plants and curves |

## Key Files

| Path | Purpose |
|---|---|
| [`../../fractals/escape.py`](../../fractals/escape.py) | Escape-time renderers |
| [`../../fractals/ifs.py`](../../fractals/ifs.py) | Chaos-game renderers |
| [`../../fractals/lsystem.py`](../../fractals/lsystem.py) | L-system renderers |
