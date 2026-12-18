# Can a broader supply mix deliver more useful electricity?

A diversified portfolio met more requests. Feeder constraints removed 11 of its 27 successful single-bus cases. Compare losses at the same delivered service before choosing a storage strategy.

The EN-02 to EN-03 handoff retains the initial refusal and the corrected v1.0.1 transfer. Eight cases supported three combined timing bands. The direct 25% case remains unresolved. The handoff verifier checks the interval arithmetic from the portable study. The primary-source replay requires the original archives. The EN-03 to EN-06 check separately compares source profiles, allocation, reference outcomes and window order.

## EN-03 · Supply diversity

**10 / 18** complete windows with ten families. Reallocating 5.2 kW and changing dispatch lifted complete service from 7 to 11 windows. Ten received at least 1% of served energy from each family, nine from all 14 technologies. No cold window passed.

Same synthetic demand and stock. Reusing these windows limits generalization. Compare seasonal storage and flexible demand at fixed capacity on a new cold trace.

[Report](https://github.com/alvarovillalbaa/energy-orchestration/blob/371365b71ae9ee2d5008166dd269376e8ac3196b/studies/EN-03/README.md) · [Allocation](https://github.com/alvarovillalbaa/energy-orchestration/blob/371365b71ae9ee2d5008166dd269376e8ac3196b/studies/EN-03/allocation/README.md) · [PR](https://github.com/alvarovillalbaa/energy-orchestration/pull/3)

## EN-06 · Distribution to 10,000 loads

**16 / 48** complete windows on constrained feeders. The selected mix cleared 27 windows on a single bus. With feeder limits it cleared 16. Against the feeder benchmark, mean unmet demand fell from 75.84 to 46.79 MWh while wire losses rose from 12.04 to 13.11 MWh.

The 1.0.2 replay treats differences within 16 floating-point steps of the feeder target as equality. Two apparent 0.42 kWh deficits relative to the reference became ties on the same cases. All 48 service classifications held. The original 1.0.1 results remain available.

Synthetic radial network and 48-hour events. Serving more energy can raise absolute loss. Match served load before comparing losses and test local storage against feeder upgrades.

[Report](https://github.com/alvarovillalbaa/distribution-networks/blob/32551f4b10dbf0c42b0abcecdc5af2df5f1cc47b/studies/EN-06/README.md) · [Transfer](https://github.com/alvarovillalbaa/distribution-networks/blob/32551f4b10dbf0c42b0abcecdc5af2df5f1cc47b/studies/EN-06/transfer/README.md) · [PR](https://github.com/alvarovillalbaa/distribution-networks/pull/1)

## EN-01 · Light capture and useful yield

**−2.11 kWh/m²** annual AC change with the darker surface. Madrid 2023 saw 133.75 kWh/m² more modeled absorption but less electrical output as the panel heated. Selective optics exported 321.60 versus 296.23 kWh/m² for glass. At fixed glass, 30° south led the five-angle development grid.

Reanalysis weather with assumed optical and electrical properties. The angle study reuses site-years. Hold conversion efficiency constant and measure angle-dependent response and temperature together.

[Report](https://github.com/alvarovillalbaa/solar-capture/blob/feaba71a89c37fc468803f71fa8e360b3b98ad6b/studies/EN-01/README.md) · [Orientation](https://github.com/alvarovillalbaa/solar-capture/blob/feaba71a89c37fc468803f71fa8e360b3b98ad6b/studies/EN-01/orientation/README.md) · [PR](https://github.com/alvarovillalbaa/solar-capture/pull/3)

## EN-07 · Power delivery beyond cables

**100.45 kWh** incident energy for 24 kWh on orbit. Normal operation favored onboard solar. The microwave path took 532.88 kWh and the laser path 639.46. Only microwave met demand in the interrupted case. The terrestrial study separates lines, carriers and wireless routes.

Availability, conversion and buffer limits are assumptions. Orbital and ground missions have different inputs. Use observed availability distributions and size the buffer at equal service reliability.

[Report](https://github.com/alvarovillalbaa/power-transfer/blob/c28ff341d0639f03a9b8903f6135f34fad293a20/studies/EN-07/README.md) · [PR](https://github.com/alvarovillalbaa/power-transfer/pull/1)

## EN-08 · Garage and home battery fires

**37** covered-parking incidents reviewed. Danish counts identified 31 conventional, four electric and one hybrid vehicle fire, leaving one unassigned. The rate ordering flips with assumed parking exposure. The German stationary-storage series has a separate denominator.

The records cannot attribute individual garage risk, motor effects, ignition cause or comparative severity. Link parking hours, charging status, ignition origin and losses by installation type before estimating rates.

[Report](https://github.com/alvarovillalbaa/residential-electrical-safety/blob/673fecc54c96715a43a545d7d12c9e3f9987d9d3/studies/EN-08/README.md) · [PR](https://github.com/alvarovillalbaa/residential-electrical-safety/pull/1)
