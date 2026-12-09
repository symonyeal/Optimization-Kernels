# Optimization Kernels

Shared Rust crates for exact combinatorial optimization, used by the optimization and hypergraph repositories of
[symonyeal](https://github.com/symonyeal). Each crate is tested against an independent oracle and consumed by a git
dependency pinned to a revision, so every consuming repository still builds on its own.

| Crate | Contents | Consumers |
| --- | --- | --- |
| `transversal` | Minimal transversals (minimal hitting sets) of a hypergraph. On dynamic bitsets: normalization and twin reduction, MMCS enumeration (Murakami and Uno, 2014) with an optional size bound, an independent checker, a census of search effort. On fixed-width bitsets: Berge's transversal, the FK-A and FK-B duality tests (Fredman and Khachiyan, 1996) and the dualization loop, under a cooperative deadline | Minimal-Metabolic-Interventions, Football-Hypergraph-Analytics, Resilient-Supplier-Panels |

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

In `transversal`, `bits`, `hg`, `srch`, `chk` and `cen` are the hypergraph part of the `mcs` library of
[Minimal-Metabolic-Interventions](https://github.com/symonyeal/Minimal-Metabolic-Interventions) at commit 3fca38c,
moved without change. `word`, `clock` and `dual` come from
[Resilient-Supplier-Panels](https://github.com/symonyeal/Resilient-Supplier-Panels) at commit 1b8ac5c (`bits`, `run`,
`thesis`), changed only by rustfmt and module paths; `dual` transcribes the Python of
[Hypergraph-Dualization](https://github.com/symonyeal/Hypergraph-Dualization) at 1bb9de4, and Resilient-Supplier-Panels'
tests check its agreement with that code on 300 random instances.

## Licence

MIT.
