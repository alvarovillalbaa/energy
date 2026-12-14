# Energy research

**Can a broader supply mix deliver more useful electricity?** A diversified portfolio met more requests. Feeder constraints removed 11 of its 27 successful single-bus cases. Compare losses at the same delivered service before choosing a storage strategy.

[Read the findings](docs/findings.md) · [Results explorer](docs/index.html) · [Versioned sibling manifest](research-workspace.json)

Open the HTML file locally for filtering and comparisons. The catalogue works offline. Linked reports on GitHub point to the reviewed commits.

## How the projects connect

EN-01 and EN-02 supply resource and storage evidence. EN-03 allocates capacity. EN-06 tests that allocation on constrained feeders. EN-04 and EN-05 provide thermal and flexible-demand baselines. EN-07 changes the delivery route. EN-08 evaluates residential exposure separately.

The EN-02 to EN-03 handoff retains the initial refusal and the corrected v1.0.1 transfer. Eight cases supported three combined timing bands. The direct 25% case remains unresolved. The handoff verifier checks the interval arithmetic from the portable study. The primary-source replay requires the original archives. The EN-03 to EN-06 check separately compares source profiles, allocation, reference outcomes and window order.

## Reproduce the checks

Place this coordinator and each listed repository in one directory as independent Git checkouts. Use CPython 3.12 from this coordinator. Review the pinned code in a trusted checkout before execution. These commands do not fetch, switch branches, install dependencies or capture new outcomes.

```sh
python3.12 -B field.py inventory
python3.12 -B field.py verify
python3.12 -B field.py replay
python3.12 -B field.py synthesis
python3.12 -E -S -B test_field.py
python3.12 -B catalog.py --verify
```

Append a repository name to `verify` or `replay` for one component. Full replay also runs the field evaluation. `run` is an alias for replay. Inventory is informational. Verification checks the declared files and reports local HEAD separately. Add `--strict` to require the exact Git revision as well. A matching revision does not certify every working file. Preserved local branches can legitimately differ from review branches. For a full release check, use clean sibling checkouts at the manifest revisions.

## Components and integration order

| Owner | Revision | Reviews | Checks |
| --- | --- | --- | --- |
| EN-01 · solar-capture | [48a24e54d9](https://github.com/alvarovillalbaa/solar-capture/tree/48a24e54d9557a81cd1ada11cef3b463587a10a0) | [#2](https://github.com/alvarovillalbaa/solar-capture/pull/2) → [#3](https://github.com/alvarovillalbaa/solar-capture/pull/3) | 2 replays |
| EN-02 · storage-density | [1ed34aebbe](https://github.com/alvarovillalbaa/storage-density/tree/1ed34aebbe8a6e1e9865f6c18288ab377739d176) | [#2](https://github.com/alvarovillalbaa/storage-density/pull/2) | Artifact checks |
| EN-03 · energy-orchestration | [22a5e38ca1](https://github.com/alvarovillalbaa/energy-orchestration/tree/22a5e38ca19e0b4d5a51c3988315f452ef121fcc) | [#2](https://github.com/alvarovillalbaa/energy-orchestration/pull/2) → [#3](https://github.com/alvarovillalbaa/energy-orchestration/pull/3) | 3 replays |
| EN-04 · thermal-efficiency | [a0e4540e36](https://github.com/alvarovillalbaa/thermal-efficiency/tree/a0e4540e36e3272dee0dbbf1a1b97e05372f1953) | [#2](https://github.com/alvarovillalbaa/thermal-efficiency/pull/2) | Artifact checks |
| EN-05 · demand-flexibility | [6b9c78a682](https://github.com/alvarovillalbaa/demand-flexibility/tree/6b9c78a68214504eeaf12d9bcab952c3eecb187e) | [#2](https://github.com/alvarovillalbaa/demand-flexibility/pull/2) | Artifact checks |
| EN-06 · distribution-networks | [255e1ed2d5](https://github.com/alvarovillalbaa/distribution-networks/tree/255e1ed2d51351d764021f5bb38ee848ad17df7a) | [#1](https://github.com/alvarovillalbaa/distribution-networks/pull/1) | 2 replays |
| EN-07 · power-transfer | [c28ff341d0](https://github.com/alvarovillalbaa/power-transfer/tree/c28ff341d0639f03a9b8903f6135f34fad293a20) | [#1](https://github.com/alvarovillalbaa/power-transfer/pull/1) | 1 replays |
| EN-08 · residential-electrical-safety | [673fecc54c](https://github.com/alvarovillalbaa/residential-electrical-safety/tree/673fecc54c96715a43a545d7d12c9e3f9987d9d3) | [#1](https://github.com/alvarovillalbaa/residential-electrical-safety/pull/1) | 1 replays |

Review earlier evidence first where a project has two PRs. Check the downstream base after integrating a parent. Update pins only after reviewing the new evidence. Some older experiments rely on locally held sources. Historical publication records list the scope and any exclusions.

## Updating the field

Retain previous protocols, negative outcomes and first refusals. Add a successor in its owning project, rerun the portable checks, and update the reviewed revision, artifact digests and transfer checks together. Record all changed assumptions in the findings. Edit `docs/results.json` and run `python3.12 -B catalog.py` to regenerate the explorer.
