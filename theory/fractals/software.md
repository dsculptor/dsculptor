# Fractals in Software

I have a conviction that great codebases are beautiful fractals.
Not mathematically exact fractals, but practical ones: the same organizing ideas
repeat at different scales.

## The pattern

A webpage is composed of sections.
A section is composed of cards.
A card is composed of typography, spacing, and state.
A glyph is composed of vectors and pixels.

Software does the same thing:

| Scale | Repeated shape |
|---|---|
| System | services composed of services |
| App | modules composed of modules |
| Module | functions composed of functions |
| Function | expressions composed into values |

The good version feels calm because each zoom level uses familiar moves.
The bad version feels noisy because every level invents a new grammar.

## Practical rule

> Pick a clean atom, then echo it.

That does not mean every file must look identical.
It means every layer should rhyme:

- narrow inputs;
- explicit transformations;
- clear outputs;
- few hidden side effects;
- names that reveal the shape.

## What this changes in day-to-day coding

1. **Refactor toward repeated shapes.** If three features solve the same problem
   differently, extract the shared grammar.
2. **Push primitives down.** Lower layers should be reusable and boring.
3. **Keep orchestration high.** Top layers compose; leaf layers compute.
4. **Prefer links over walls of text.** Docs should reveal depth one click at a time.
5. **Let iteration reveal structure.** Do not over-design; refactor when the pattern
   is visible.

## Anti-patterns

| Anti-pattern | Fractal fix |
|---|---|
| One giant script | extract repeated transforms |
| Many clever one-offs | name the shared atom |
| Deep inheritance | compose smaller pieces |
| Hidden fallbacks | make boundaries explicit |
| README as encyclopedia | split into linked pages |

## Key Files

| Path | Purpose |
|---|---|
| [`README.md`](./README.md) | Fractal learning path |
| [`../../README.md`](../../README.md) | Compact profile section |
