# How the cards are built

The finished cards are in the two folders at the top of the repository. This folder holds what is needed to rebuild or change them.

| Folder | Card | Finished files |
| --- | --- | --- |
| `christmas-v1/` | Christmas card, kittens on a blanket | `Christmas-2026-Postcard/` |
| `christmas-v2/` | Christmas card, snowy cobbled street | `Christmas-2026-Postcard/Version-2-Snowy-Street/` |
| `new-year-2027/` | Happy New Year 2027, three cats at the window | `New-Year-2027-Greeting/` |

Each card folder has:

- `scenes/`: the 4K pictures the card starts from.
- `bg_land.jpg`, `bg_45.jpg`, `bg_916.jpg`: the backgrounds, cropped and toned for the 6x4 postcard, the 4:5 post and the 9:16 Story.
- `card.py`: the wording, sizes and positions. It writes one web page per format.
- `prep.py` (and `prep2.py`): make the backgrounds from the scenes.
- `base.css`: fonts and colours.

`assets/` has the two logos, `fonts/` the two typefaces, and `tools/` the scripts that turn the pages into PNG and PDF files.

## Rebuild a card

```bash
./build.sh new-year-2027 /path/to/output-folder
```

This writes the three PNG files and the print-ready PDF (6x4 in with 0.125 in bleed). Use `christmas-v1` or `christmas-v2` for the other cards. To change the wording or layout, edit that card's `card.py` and run the command again.

Add `--prep` to rebuild the backgrounds from the 4K scenes first:

```bash
./build.sh christmas-v2 /path/to/output-folder --prep
```

A rebuild with `--prep` gives exactly the delivered files.

It needs Python 3 with Pillow, NumPy and pypdf, and Node.js with Playwright and Chromium. The New Year card with `--prep` also needs OpenCV (`opencv-python-headless`).

## The photos in the New Year card

The New Year scenes in `scenes/` have plain green rectangles in the photo frames. `frames.py` finds them and puts the real photos in, with the right perspective. It reads them from `new-year-2027/photos/`:

- `team_mall.png`, `team_red.png`, `team_bday.png`: the three team photos.
- `strip_trim.png`: the photo-booth strip, straightened.

That folder is not kept in this repository, so `--prep` for the New Year card works only once the photos are put there. Without `--prep` the card rebuilds from the saved backgrounds, which already have the photos in the frames.

## Credits

- The scenes and the cats are AI-generated. The photos in the frames are real.
- Fonts: Borel and Delius, under the SIL Open Font License (see `fonts/OFL-borel.txt` and `fonts/OFL-delius.txt`).
- The MYC.my and YouthSocial.asia logos belong to their owners. The photo-booth strip shows other companies' logos, which belong to them.
