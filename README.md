# Optimization Kernels

Shared Rust crates for exact combinatorial optimization, used by the optimization and hypergraph repositories of
[symonyeal](https://github.com/symonyeal). Each crate is tested against an independent oracle and consumed by a git
dependency pinned to a revision, so every consuming repository still builds on its own.

| Crate | Contents | Consumers |
| --- | --- | --- |
| `transversal` | Minimal transversals (minimal hitting sets) of a hypergraph: normalization and twin reduction, MMCS enumeration (Murakami and Uno, 2014) with an optional size bound, an independent checker, a census of search effort | Minimal-Metabolic-Interventions, Football-Hypergraph-Analytics |

## Use

```toml
[dependencies]
transversal = { git = "https://github.com/symonyeal/Optimization-Kernels", rev = "<commit>" }
```

## Check

```text
python gate.py
```

`gate.py` runs `cargo fmt --check`, clippy with warnings as errors, and the tests. `transversal`'s tests compare every
search configuration with a brute-force enumeration of minimal transversals.

## Origin

`transversal` is the hypergraph part of the `mcs` library of
[Minimal-Metabolic-Interventions](https://github.com/symonyeal/Minimal-Metabolic-Interventions) at commit 3fca38c,
moved without change.

## Licence

MIT.
