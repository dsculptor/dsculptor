# Fractal Gallery

Every image below is rendered by the Python package in this repo.
Click an image for the full-resolution PNG.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="../../gallery/mandelbrot.png"><img src="../../gallery/mandelbrot.png" alt="Mandelbrot set"/></a>
      <br/><strong>Mandelbrot set</strong>
      <br/><sub><code>z ← z² + c</code>, starting from <code>z₀ = 0</code></sub>
    </td>
    <td align="center" width="50%">
      <a href="../../gallery/julia.png"><img src="../../gallery/julia.png" alt="Julia set"/></a>
      <br/><strong>Julia set</strong>
      <br/><sub><code>z ← z² + c</code>, with fixed <code>c</code></sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <a href="../../gallery/burning_ship.png"><img src="../../gallery/burning_ship.png" alt="Burning Ship"/></a>
      <br/><strong>Burning Ship</strong>
      <br/><sub><code>z ← (|Re z| + i·|Im z|)² + c</code></sub>
    </td>
    <td align="center">
      <a href="../../gallery/newton.png"><img src="../../gallery/newton.png" alt="Newton fractal"/></a>
      <br/><strong>Newton fractal</strong>
      <br/><sub>Newton's method for <code>z³ − 1</code></sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <a href="../../gallery/sierpinski.png"><img src="../../gallery/sierpinski.png" alt="Sierpinski triangle"/></a>
      <br/><strong>Sierpinski triangle</strong>
      <br/><sub>three half-scale affine maps</sub>
    </td>
    <td align="center">
      <a href="../../gallery/fern.png"><img src="../../gallery/fern.png" alt="Barnsley fern"/></a>
      <br/><strong>Barnsley fern</strong>
      <br/><sub>four weighted affine maps</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <a href="../../gallery/koch.png"><img src="../../gallery/koch.png" alt="Koch snowflake"/></a>
      <br/><strong>Koch snowflake</strong>
      <br/><sub><code>F → F+F--F+F</code></sub>
    </td>
    <td align="center">
      <a href="../../gallery/tree.png"><img src="../../gallery/tree.png" alt="Recursive tree"/></a>
      <br/><strong>Recursive tree</strong>
      <br/><sub><code>F → FF+[+F-F-F]-[-F+F+F]</code></sub>
    </td>
  </tr>
</table>

## Render them locally

```bash
uv run build-all
uv run fractals --help
```

## Key Files

| Path | Purpose |
|---|---|
| [`../../gallery/`](../../gallery/) | Generated images |
| [`../../fractals/README.md`](../../fractals/README.md) | Renderer CLI docs |
