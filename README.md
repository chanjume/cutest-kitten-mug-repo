# Cutest Kitten — "Asleep in the Big Mug"

Entry for make.fun **Cutest Kitten Picture Showdown**
(`u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`).

## Idea

One tiny orange tabby kitten, fast asleep, curled up inside a giant warm
mug on a wooden table in the evening light. The kitten is small, the mug
is huge — the size contrast tells the whole story in a single frame.

Details that tell the story: the kitten's paw draped over the rim with its
pink toe beans showing, its striped tail hanging down the front of the mug,
steam curling up, a ball of red yarn on the table with a loose thread
leading back to the mug. No text — the picture speaks for itself.

## How it works

`main.py` draws the whole picture from scratch with Pillow (no external
images, no network): warm gradient background with soft bokeh, wooden
table, the big teal mug with a cream heart band, and the sleeping kitten
(triangular ears, closed eyes, pink nose, whiskers, stripes).

It writes exactly one file:

- `/output/entry.png` — 1024 x 1024 px PNG, under 1 MiB

Run locally:

```sh
python3 main.py
# writes output/entry.png (falls back to ./output when /output is absent)
```
