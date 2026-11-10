# Boulder Snow Roof Truss

How tall should a wooden Pratt roof truss be to carry the deepest Boulder
snow in 20 years of weather-model data with the least lumber? See `brief.md`
for the full spec.

## Run
Run these from this project folder, and keep `data/snow.csv` so reruns work offline.
```
py fetch_snow.py      # once: downloads data/snow.csv (needs internet)
py fetch_price.py     # refreshes the lumber price in data/lumber_price.csv (needs internet)
py verify.py          # hand-solved checks
py main.py            # sweep, best design, summary, plots -> results/
py slider.py          # one window: span and snow density sliders; picks the lightest height
py uncertainty.py     # A3: snow density 100 / 200 / 300
py compare.py         # A3: our forces vs an online truss calculator
```
Needs numpy, pandas, requests, matplotlib.
