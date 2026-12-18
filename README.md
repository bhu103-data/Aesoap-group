# Aesoap · Object & Ritual

**What makes hand wash worth $49?** An interactive case study by Beier Hu and Minji Jung for ENGL 130. Aesoap is a fictional brand we created to explore perceived value. The project is independent of Aesop.

[Open the case study](https://bhu103-data.github.io/Aesoap-group/#case-study) · [Enter the reading room](https://bhu103-data.github.io/Aesoap-group/) · [Watch the short film](https://bhu103-data.github.io/Aesoap-group/#parody)

| A $49 budget | The same 100 mL |
| --- | --- |
| [![An interactive chart compares one Aesop bottle with 37 bottles of Softsoap for the same $49 budget.](experiences/reading-room/comparison.jpg)](https://bhu103-data.github.io/Aesoap-group/#case-study) | [![Aesop cost $9.80 per 100 mL compared with $0.58 for Softsoap.](experiences/reading-room/unit-prices.jpg)](https://bhu103-data.github.io/Aesoap-group/#case-study) |

## The comparison

A $49 budget covers one bottle of Aesop or 37 bottles of Softsoap at the prices in our classroom sample. The bottles have different capacities. Switching to a common volume changes the ratio to about 16.9 to 1, which is why the interface shows both measurements.

| Historical sample | Price per bottle | Whole bottles for $49 | Change | Price per 100 mL |
| --- | ---: | ---: | ---: | ---: |
| Aesop | $49.00 | 1 | $0.00 | $9.80 |
| Softsoap | $1.29 | 37 | $1.27 | $0.58 |
| Dial | $2.49 | 19 | $1.69 | $0.77 |
| Method | $3.89 | 12 | $2.32 | $1.32 |
| Mrs. Meyer’s | $5.29 | 9 | $1.39 | $1.43 |

Switch between **Whole bottles** and **Per 100 mL** to see how the answer changes. The first view counts complete bottles. The second view plots the cost of 100 mL on a shared $0–$10 scale. Your selected price difference carries into the reading room introduction.

The chart reads shelf prices and rounded unit prices from the product exhibition. Integer cents keep the calculation exact for whole bottles and change. The price data illustrates a difference in cost. It cannot establish product quality or how much a visitor would pay. [Review the historical sources and method](https://bhu103-data.github.io/Aesoap-group/#compare).

## Inside the site

- [Interactive case study](experiences/reading-room/case-study.html) · A native dialog links directly from a résumé. Arrow keys turn pages or select a brand when the comparison has focus. Escape returns to the site.
- [Reading room camera](experiences/reading-room/home-camera.js) · Choose **Walk through the room** on the last page to begin a guided desktop tour. Scroll to take control, drag to look around, or press Escape to pause. A still option and a photographic layout keep the chapters available with reduced motion or on smaller screens.
- [Film preparation](scripts/reference-281-r5-film.py) · The release script compares audio packet hashes and checks the 48.55-second timeline. The site keeps the original 28 English caption cues.
- [Browser tests](scripts/home-camera-qa.py) · Playwright exercises the budget calculation, keyboard navigation, image viewer, camera and film. [GitHub Pages](.github/workflows/pages.yml) builds the static site from the versioned release and additive scripts.

## Local preview

Use Python 3, FFmpeg and FFprobe. Run the assembly steps in the [Pages workflow](.github/workflows/pages.yml) in order, starting from a clean checkout. Once the site is assembled, serve it locally with the following command.

```sh
python3 -m http.server --directory site 8000
```

Open [the local case study](http://localhost:8000/#case-study). The shop, account and bag are classroom demonstrations. They collect no personal information and process no payments.
