# When Pauli error detection needs backward evolution

**Two sets of commuting Pauli terms can have the same size and binary rank but require different amounts of time reversal.** Test a zero Hamiltonian against operator norm at least ε. Durations are prescribed before a run, with classical randomization allowed. Each evolution is unconditional.

| Allowed terms | Forward time alone | Best total time with both signs |
|---|---|---|
| Single-site Z and selected adjacent ZZ | Θ(√m/ε) | Θ(√m/ε) |
| Single-site Z and every Z product on a small register | Θ(m/ε) | Θ(√m/ε) |

Both families have m terms. In the second, any protocol attaining the fastest order spends a constant fraction of its time evolving backward. The proof bounds the information gained by a mark of unknown strength. In the first, the spectral fourth moment already guarantees a constant rejection probability in a forward return test.

## Read the argument

- [The test, the clocks and the two families](science/model.md)
- [Return measurements and a signed-duration obstruction](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the example

Use Python 3.10 or later with NumPy and SciPy. From the repository root run

~~~sh
python3 verification/check.py
~~~

At n=64 a marked phase of 3.1 radians gives Bell rejection about 0.0615. The packet mass in the promise interval exceeds 0.99. The script also checks both translation identities on finite grids. The continuous-time bound uses the analytical norm estimates.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
