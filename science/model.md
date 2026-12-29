# The test, the clocks and the two families

Let n=2^d with d≥2. Use n qubits. Put m=2n−1−d. Both sets below contain all n single-site Z terms.

- **Local family.** Add n−1−d distinct nearest-neighbor ZZ terms on the open line.
- **Register family.** Add every product of at least two distinct Z operators among the first d sites.

There are 2^d−1−d such products, so both sets have size m and binary rank n, the latter because the single sites form a basis. They consist of commuting traceless operators orthogonal under normalized trace.

## Access model

One fixed unknown H lies in the real span of the given terms with operator norm at most one. Distinguish H=0 from operator norm at least ε, for 0 < ε ≤ 1/4. Require success at least 2/3 on every promised input. The oracle applies exp(i t H) for a prescribed real duration t. Choose this sign convention so that positive t means forward evolution. Arbitrary known controls, ancillas and measurements are free. The durations including signs are fixed before running, possibly by private classical coins, and do not depend on measurement records. There is no coherent control of the oracle or bypass path. Total time T=Σ |t| and backward time B=Σ max(0,−t) are worst-case budgets over those coins. Initial states and controls must be independent of H.

Both families have optimal two-sign time Θ(√m/ε). Forward evolution suffices at this order in the local family. In the register family,

    T ε (1+B ε) ≥ c m

for a universal positive c. Thus forward-only time is Θ(m/ε), and T=O(√m/ε) requires B=Ω(T). We do not claim attainability of the entire intermediate curve.

## A common spectral comparison

Write D=2^n, λ a uniformly sampled eigenvalue and v²=E λ². Tracelessness gives E λ=0. If H=Σ h_j P_j in these Pauli coordinates then v²=Σ h_j². Consequently ‖H‖ ≤ √m v. For both families the choice of equal coefficients saturates this by evaluating on the all-zero computational vector. The two families differ in the shapes of their spectra even though this extremal ratio agrees.

For a sharp defect, write Π_x for the projector onto the first d bits equal to x, tensor identity on the rest. For θ between 2ε and 4ε the Hamiltonians

    H_x(θ) = θ(Π_x − I/n)

are promised alternatives in the register family. Expand each bit projector as (I±Z)/2. The constant cancels and all remaining products are allowed. A uniform spectral sample sees the marked subspace with probability 1/n. The query-global phase may be dropped, since the duration is prescribed and the whole state undergoes the query.

[Continue to the proof](proof.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
