# Learning guide · When Pauli error detection needs backward evolution

## Bridge from the literature

Read [Mark M. Wilde, *From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), arXiv:1106.1445v8, §§5.2–5.4, 9.1–9.3 and 9.5.

Use a purification to retain the entire adaptive control history without changing a prescribed query schedule. The Bell return probability is the entanglement fidelity of one unitary against the identity. The measurement gap is bounded by trace distance and then by pure-vector distance. The Fourier weight that tracks backward time and the spectral fourth-moment estimate are derived separately here.

## Map of the argument

Ten initial steps locate the two distinct sources of spectral difficulty. The longer proof phase compares a constructive test with an argument that tracks both clocks. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

### Background and preliminaries

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M01 | [Which error is detectable?](../science/model.md) | Distinguish the traceless Pauli span from an arbitrary global phase. | Source bridge |
| M02 | [What norm defines the promise?](../science/model.md) | Compare a maximal eigenvalue magnitude with its root mean square. | M01 |
| M03 | [What is charged?](../science/model.md) | Count total absolute duration and negative duration separately. | M02 |
| M04 | [Why prescribe times?](../science/model.md) | Separate free controls from choosing later query lengths. | M03 |
| M05 | [Which operators span the local family?](../science/model.md) | Build a degree-two polynomial of computational signs. | M04 |
| M06 | [How many terms are in the register family?](../science/model.md) | Count the nonempty subsets of d sites. | M05 |
| M07 | [Why does binary rank agree?](../science/model.md) | Locate all single-coordinate generators. | M06 |
| M08 | [How large is the common extremal ratio?](../science/model.md) | Evaluate aligned coefficients on the zero vector. | M07 |
| M09 | [What hides a concentrated defect?](../science/model.md) | Expand a rank fraction 1/n projector into allowed terms. | M08 |
| M10 | [When is dropping a phase valid?](../science/model.md) | Use unconditional evolution on the entire query register. | M09 |

### Narrative and innovation

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M11 | [Why randomize by Paulis?](../science/proof.md) | Turn a squared Hamiltonian into its normalized trace. | M10 |
| M12 | [How does a single query change a state?](../science/proof.md) | Bound its displacement on a null trajectory. | M11 |
| M13 | [What is the common speed limit?](../science/proof.md) | Sum hybrid distances and compare with the test gap. | M12 |
| M14 | [Which measurement probes the spectrum?](../science/proof.md) | Express Bell rejection by two independent eigenvalues. | M13 |
| M15 | [Why randomize durations?](../science/proof.md) | Average the oscillating phase into a sinc difference. | M14 |
| M16 | [What sets a useful amplitude?](../science/proof.md) | Relate rejection to normalized spectral variance. | M15 |
| M17 | [Why does amplification use both signs?](../science/proof.md) | Implement reflection about the evolved state. | M16 |
| M18 | [How is the amplitude uncertainty handled?](../science/proof.md) | Average a bounded number of rotations. | M17 |
| M19 | [What helps a quadratic spectrum?](../science/proof.md) | Bound its fourth moment by conditioning on one sign. | M18 |
| M20 | [Which return time is sufficient?](../science/proof.md) | Convert a constant spectral tail into constant rejection. | M19 |
| M21 | [How is strength uncertainty encoded?](../science/proof.md) | Center a smooth-bandwidth packet on the promise interval. | M20 |
| M22 | [What is propagated?](../science/proof.md) | Fourier transform the difference from the null state. | M21 |
| M23 | [Where does a source arise?](../science/proof.md) | Translate the marked part of the null packet. | M22 |
| M24 | [Why is the weight decreasing?](../science/proof.md) | Charge positive translations against lost energy. | M23 |
| M25 | [How are interference terms absorbed?](../science/proof.md) | Use the linear interval and complete a square. | M24 |
| M26 | [What can reverse time restore?](../science/proof.md) | Track the moving weight and bound the source norm. | M25 |
| M27 | [How do the two clocks combine?](../science/proof.md) | Sum energy and norm increments separately. | M26 |
| M28 | [Why must energy remain?](../science/proof.md) | Test the terminal difference against the initial packet. | M27 |
| M29 | [Why sum over marks?](../science/proof.md) | Exhaust the null probability at each step. | M28 |
| M30 | [Which family needs substantial reversal?](../science/proof.md) | Compare signed-time bounds with the forward construction. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)
