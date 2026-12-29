# How much of a supply gain reaches the load?

## Questions and order

1. Which demand windows pass on a single bus and fail after applying feeder limits?
2. At equal served load, how much energy does each configuration lose?
3. Does the ranking of local storage and feeder upgrades hold on an unseen cold trace?

## Hypotheses

The feeder constraints may account for the change in complete service. If matching delivered load changes the loss ranking, total losses alone would give a misleading comparison.

## Reasoning

Serving more load can increase absolute loss. The [EN-06 results](../../findings.md) also show how rounding at a target can change apparent deficits without changing complete-service classifications.

## Method

Use the [transfer check](../../../evaluation/transfer.py) to match the allocation, source profiles and event order. Compare service before losses. For the next comparison, fix served load, declare the numerical tolerance in advance and reserve the cold trace until the ranking is fixed.

## Evidence and status

The [synthetic comparison](../../findings.md) recorded 27 complete windows on one bus and 16 with feeder limits. A matched-load comparison on a new trace remains open.

[Sources](../../../SOURCES.md) · [Open checks](../../../GAPS.md)
