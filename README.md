# Boulder Snow Roof Truss

How tall should a wooden Pratt roof truss be to carry the deepest Boulder snow in
20 years of weather-model data with the least lumber?

MCEN 1030 final project, Fall 2026. Team: Andrew Stollmeyer, Max Williams.

**Answer:** for an 8 m span with trusses 0.6 m apart, the lightest truss is about
**1.8 m tall**, with every member **52 mm square**, weighing **36.5 kg**. Any height
from about 1.2 to 2.6 m is within 5% of that weight.

![Figure 1: the lightest 8 m truss (red tension, blue compression, gray zero force), and truss weight and wholesale lumber cost against height](results/plots.png)

*Figure 1. Top: the lightest 8 m truss. Bottom: weight and wholesale lumber cost
against height. A flat truss is heavy because its chord forces are large; a tall truss
is heavy because its members are long.*

## How to run it

1. Install Python 3 and the four packages:

   ```
   pip install -r requirements.txt
   ```

2. From this folder, start with:

   ```
   python main.py
   ```

   It prints the design summary, saves `results/sweep.csv`, `results/plots.png`
   (Figure 1) and `results/snow_history.png` (Figure 2), and opens the plots. On Windows you can type `py` instead of `python`.

| Command | What it does |
|---|---|
| `python main.py` | Full analysis: lightest height, summary, Figures 1 and 2 (start here) |
| `python slider.py` | Interactive window: set span and snow density, see the lightest truss; saves Figure 3 (`results/window.png`) |
| `python verify.py` | Checks the code against hand-solved cases |
| `python uncertainty.py` | Best height and weight at snow densities of 100, 200 and 300 kg/m³; saves Figure 4 (`results/density.png`) |
| `python compare.py` | Prints the truss so its forces can be checked in an online truss calculator |
| `python fetch_snow.py` | Downloads the snow history again (needs internet) |
| `python fetch_price.py` | Refreshes the lumber price (needs internet) |

## Where the data goes

The data is already saved in `data/`, so everything runs offline:

- `data/snow.csv`: daily maximum snow depth for Boulder, 2005 to 2024, from the
  [Open-Meteo historical weather API](https://open-meteo.com/) (fetched 2026-11-03).
  The query is recorded in `data/provenance.txt`. Weather data by Open-Meteo.com.
- `data/lumber_price.csv`: CME lumber futures price, a wholesale mill price, from a
  Yahoo Finance quote (fetched 2026-11-10). See `data/price_provenance.txt`.

All constants, with units and sources, are in `params.py`.

## Files

| File | Job |
|---|---|
| `params.py` | Every constant, with units and sources |
| `fetch_snow.py`, `fetch_price.py` | Get the data and read it back |
| `truss.py` | The model: geometry, member forces, shared thickness, weight, cut list, cost |
| `sweep.py` | Designs a truss at every height and finds the lightest; self-weight test |
| `plots.py` | The truss diagram, the weight-and-cost curve, and the text summary |
| `main.py`, `slider.py` | The analysis script and the interactive window |
| `verify.py`, `uncertainty.py`, `compare.py` | Checks and uncertainty |

## Spec history

Kept as the project went, dated:

- `proposal.pdf`: the proposal (Nov 5)
- the Git commit history of this repository

## Limitations

This is a tool for understanding trade-offs, not for designing a real roof. It
ignores bending of the top chord from snow on the sheathing (likely overstressed at
these sizes), roof weight, wind, drifting snow, joint design and building codes.
Member sizes are not standard lumber sizes, and the cost is wholesale lumber only.
