# Spec History

MCEN 1030 final project, Andrew Stollmeyer and Max Williams.

How we used AI: After creating the initial outline of our project, we gave Claude context on what we wanted it to be when complete, and it helped us outline the minor features and API connection. Throughout the development, it also helped fix bugs, test, and simplify the code in places.

## 11/3/2026: First spec

Question: How tall should a wooden Pratt roof truss be to carry the deepest
Boulder snow in 20 years of data with the least lumber, and how much do our
assumptions matter?

Decisions:
- Python with numpy, pandas, requests and matplotlib.
- 4-panel pitched Pratt truss (8 joints, 13 members), solved by the method of joints.
- 8 m span by default, trusses 0.6 m apart.
- Douglas Fir-Larch No. 2 lumber.
- Design snow depth = deepest day in about 20 years of Open-Meteo data.
- Snow density fixed at 200 kg/m^3, loads placed on the top joints.
- Members sized for tension, crushing and Euler buckling.
- Sweep heights from 0.5 m up and pick the lightest truss.

Assumptions:
- Pin joints with loads only at the joints (ignores top chord bending).
- Roof weight, wind, drifting snow and building codes are not modeled.
- Truss self-weight ignored, then tested by adding it back.
- Snow density varied from 100 to 300 kg/m^3 to check the effect.
- No member thinner than 38 mm.

Planned checks:
- Hand-solve a simple triangle by the method of joints.
- Hand-size one tension member and one compression member.
- Match all 13 forces of an 8 m, 1.5 m tall truss against hand section cuts.
- Compare the best truss with an online truss calculator.
- Compare the 0.58 m snow depth with a Boulder gauge record.

Build: Built the first working model of the simulation, with trouble shooting and minor feature additions from Claude code.
Problems found and fixed while the draft was being built: the
zero-force side posts were sized to 0 m (fixed with the 38 mm minimum), and
the equilibrium check in verify.py did not really check equilibrium
(rewritten).

## 11/5/2026: Shared member size and sourced density

- The best height depended on the minimum member size we picked (1.2 to 2.5 m).
  We changed it so all members share one size, set by the member that needs
  the most. The best height is now a stable 1.83 m.
- Replaced our wood density guess with 545 kg/m^3 (USDA FPL Bulletin 208).
- Dropped the 1.5 x snow what-if because it gave the same answer as
  300 kg/m^3 density. Replaced it with a 10 m span what-if.
- Added a check of all 13 member forces in verify.py.
- Added member lengths to the output.

## 11/10/2026: Automatic height and cost

- Removed the height slider. The window now picks the lightest height for the
  chosen span and snow density.
- Added a live lumber price (fetch_price.py), a cost axis and a cut list.
- Member lengths moved from the truss diagram to the cut list because the
  labels overlapped on flat trusses.

## 12/2/2026: Final changes

- Span slider snaps to 0.1 m steps.
- Cost is labeled as wholesale lumber cost.
- Added Figures 2-4 (snow history, slider window, snow density range).
- Cut the online calculator comparison (compare.py was never finished) and the
  balsa truss test because we ran out of time. No Boulder gauge record was
  found for the snow depth comparison.
