# Personal website

A static site built with [Pelican](https://getpelican.com).

## Set up

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Preview

```powershell
.venv\Scripts\pelican --listen --autoreload
```

Then open http://localhost:8000. Pages rebuild when a file changes; refresh the browser to see it.

## Add a gallery piece

1. Make the web copies. This also removes the photo's metadata, including any GPS location.

   ```powershell
   .venv\Scripts\python tools\images.py "C:\path\to\original.jpg" my-piece
   ```

2. Copy a file in `content/calligraphy/` to `my-piece.md` and fill in the fields. The file name becomes the address: `/calligraphy/my-piece/`.

The page shows only the year from `Date`, which also sets the order. Some fields are optional:

- `Materials` and `Size` appear once they're filled in.
- `Focus: 50% 62%` picks the part of the photo to keep in view when it's cropped across the full width. The newest piece is shown that way on the home and Calligraphy pages.
- `Details: file-name = description; file-name = description` adds close-ups. Make each one with `tools\images.py` first.

## Other fields

- **Code** (`content/code/`): `Picture` is the main picture, and `Facts: Version = 1.0; Built with = Godot` fills the list beside it. Each `##` heading in the write-up sits to the left of its text. While there's only one project, the Code menu link goes straight to it.
- **Order** (`content/code/`): where the project goes on the Code page and in the home page's list, with 1 first. Every project needs one.
- **Shots** (`content/code/`): the pictures beside the project on the Code page, as `file = description; file = description`. Two or three work best. `Button` is the wording of its link, `Shots_note` is a line under the pictures, and `Number: 5,937 = what it counts` puts a large number above them. All are optional.
- **Gallery words** (`content/pages/calligraphy-words.md`): `Summary` is the introduction above the pieces, and the text below it is "Why calligraphy?".
- **Share** (`content/code/`): the picture shown when someone shares a link to the page. It's only needed when `Picture` is an SVG, which link previews can't show.
- **Home** (`content/pages/home.md`): `Featured` is the file name of the gallery piece at the top of the list. Pick one that isn't the newest, because the newest already fills the width further down.
- **Preview** (`content/code/`): the picture beside the list on the home page, if it should differ from `Picture`.
- **Thesis** (`content/maths/thesis.md`): `Pdf` is a file name in `content/pdfs/`, and `University_copy` is a full link. Each button appears once its field is filled in.
- **Master's project** (`content/maths/masters.md`): `Kind: masters`, with its own `Pdf`. The web copy leaves out the signed declaration page and the student number.
- **Maths notes** (`content/maths/`): `Kind: note`, with `Progress` and `Pdf`. Keep `Save_as:` empty, because notes are listed on the Maths page and have no page of their own. `Status: skip` leaves a note off the site; delete that line when it's ready. The list is newest first by `Date`. The licence line only appears once one of them has a PDF.
- **About** (`content/pages/about.md`): `Picture_fade: yes` fades the photo's top and bottom into the page.
- **Now** (`content/pages/now.md`): change `Updated` each month.

The vine border on the home page is `content/images/home/border.svg`, redrawn from the painted border of *Love*. The page's name and text are sized to fit the gap in it, so if you change its shape, check `.opening` in `site.css` too.

## Maths pictures

The Julia set at the top of the Maths page, and its link preview, come from one script. It needs numpy, so run it with a Python that has it:

```powershell
python tools\julia.py
```

The three maths diagrams, and the ones for Small Fusion Systems (`library.tex` and `subgroups.tex`) and FusionConstructions (`subsystems.tex` and `product-systems.tex`), are typeset with LaTeX from `tools/diagrams/`. To change one, edit its `.tex` file, then run these with its name:

```powershell
Set-Location tools\diagrams
latex lattice.tex
dvisvgm --no-fonts=1 --exact-bbox --optimize=all --precision=3 -o ..\..\content\images\maths\lattice.svg lattice.dvi
```

`Picture`, `Picture_alt` and `Caption` in `thesis.md` and `masters.md` say which diagram goes with each. `Preview` is an optional simpler picture for the home page.

## Small Fusion Systems tab

The catalogue is published from its own repo, `fusion-catalogue`, to `/fusion-catalogue/`. To see it in the local preview, with that repo in a folder called `fusion-catalogue-public` beside `website`:

```powershell
.venv\Scripts\python tools\catalogue.py
```

The catalogue has its own copy of the menu: `SITE_MENU` in its `tools/site_text.py`. Change that too after changing `NAV` in `pelicanconf.py`.

## Guideline sheets

The proportions for each script are at the top of `theme/static/js/guides.js`. The generator on the Resources page and the downloadable pack both use them. After changing one, make the pack again (this needs [Node](https://nodejs.org)):

```powershell
.venv\Scripts\python tools\pack.py
```

## Publish

`.github/workflows/publish.yml` tests, builds and publishes the site on every push to `main`, but only in the `willendeavor.github.io` repository. Anywhere else it does nothing. In that repository, Settings > Pages > Source must be "GitHub Actions".

It stops without publishing if any page still says "Placeholder:".

## Test

```powershell
.venv\Scripts\python -m unittest discover tests
node --test tests/guides.test.mjs
```

The Julia set tests are skipped by a Python without numpy.
