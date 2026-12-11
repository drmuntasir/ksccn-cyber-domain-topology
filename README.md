# The Topology of Emergent Cybersecurity Domains: interactive figures and open data

Replication package for **Mamun, S.M. (2026) _The Topology of Emergent Cybersecurity Domains: Definitional Paradigms, Spacetime Mathematical Foundations, and Geo-Temporal Security Architectures_ (expanded edition). KSCCN.**

- Paper (open access, CC BY 4.0): https://doi.org/10.5281/zenodo.25102143
- First edition (9 December 2026): https://doi.org/10.5281/zenodo.25016899
- Live interactive gallery: https://drmuntasir.github.io/ksccn-cyber-domain-topology/
- Author: Dr Syed Muntasir Mamun, ORCID [0000-0001-6845-2853](https://orcid.org/0000-0001-6845-2853)

## Interactive figures (`interactive/`)

Open `index.html` for the gallery, or any file directly in a browser. Hover for values; the charts zoom and pan.

| # | File | What it shows | Status |
|---|------|---------------|--------|
| 1 | fig1_six_stratum_architecture_vulnerability_map.html | Six-stratum cyber-spacetime architecture, attestation and cascade flows, stratum evidence | Added |
| 2 | fig2_ip_geolocation_failure_and_false_decline_cost.html | IP-geolocation failure by region and network type; false-decline cost | Source graphic, augmented |
| 3 | fig3_pnt_holdover_drift_and_gnss_spoofing.html | Holdover drift vs causal radius; GNSS spoofing escalation | Added |
| 4 | fig4_timing_lightcone_and_PLOB_fiber_limit.html | Light-cone radius by timing regime; PLOB capacity vs fiber distance | Source graphic, augmented |
| 5 | fig5_joint_sheaf_diagnostics.html | Spectral gap and global-section dimension of the spacetime sheaf Laplacian | Source graphic, augmented |
| 6 | fig6_composable_bounds_and_roaming_automaton.html | Composable security bound, trust-degradation automaton, state-continuity latency | Added |
| 7 | fig7_gatekeeping_enclave_architecture.html | Enclave-confined spacetime gatekeeping architecture | Source graphic, augmented |
| 8 | fig8_post_quantum_overhead_and_corridor_npv.html | Post-quantum artefact sizes; five-year corridor NPV sensitivity | Source graphic, augmented |
| 9 | fig9_constitutional_safeguards_and_legal_timeline.html | Location-privacy milestones 2014–2026; four mandatory predicates | Added |

Static 300 dpi renders used in the PDF are in `figures/`.

## Datasets (`data/`)

Sixteen CSV files, rebuilt by `python3 data/build_datasets.py` (standard library only). Every value is transcribed from the paper's text, Tables 1–4 or its graphics; the PLOB curve is computed from the paper's Equation (3). `data/manifest.json` lists SHA-256 checksums, row counts and descriptions. Values for 2027 and later, and the corridor NPV model, are projections or modelled estimates, as labelled in the paper.

## Citation

See `CITATION.cff`. Licence: CC BY 4.0 (`LICENSE`). Personal academic views only.
