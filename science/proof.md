# Return measurements and a signed-duration obstruction

## The common time lower bound

Start from H₀=(ε/m)Σ P_j. Its norm is ε by the [spectral comparison](model.md). Conjugate by a uniformly random tensor Pauli to obtain alternatives H. The span is preserved, and the Pauli average of H² is (ε²/m)I. Fix the classical coins and purify the controls with all records retained. For a null input state ψ just before a query, the mean squared norm of the query difference on ψ is at most t² ε²/m, by |exp(i y)−1| ≤ |y|. Telescoping, using the null state before each changed query and norm preservation afterwards, bounds mean final vector distance by Tε/√m. The output probability gap of at least 1/3 after averaging also lower bounds this distance. This proves the common obstruction.

## Return probabilities and amplification

Prepare a maximally entangled state of the queried register and a reference. Evolve one half and project onto the initial state. If λ and λ′ are independent uniform eigenvalues, the rejection probability is

    p(t) = 1 − |Tr exp(i t H)/D|² = E[1−cos(t(λ−λ′))].

For t uniform in [0,L], the average replaces 1−cos by 1−sinc(L(λ−λ′)), using sinc(x)=sin(x)/x extended continuously at zero. This function is bounded above and below by positive constants times min{x²,1}, by its Taylor limit, positivity away from zero and its limit at infinity. Also p(t) is bounded above by a universal constant times its average on this interval, by the pointwise cosine inequality. Take L=1/ε. Since |λ−λ′|≤2‖H‖ and ‖H‖≥ε, the average is at least a constant times E[(λ−λ′)²]/‖H‖² ≥ 2/m times a constant. Plain independent repetition thus costs O(m/ε).

The pointwise upper bound implies a constant chance that p(t) is at least half its mean. For this sampled time amplify the subspace orthogonal to the initial Bell state. Reflection about the evolved state uses one inverse query, a known reflection and a forward query. If sin² β=p(t), then j iterations give rejection sin²((2j+1)β) by a two-dimensional rotation. With probability half take j=0 to handle p≥1/2. Otherwise choose j uniformly from 0 through J−1, J a large constant times √m rounded up. For p between a positive constant divided by m and 1/2, averaging gives

    1/2 − sin(4Jβ)/(4J sin(2β)) ≥ 1/4.

A constant number of independent attempts gives the required reliability. Null rejection is always zero. All times and iteration counts can be sampled before any measurements.

For the local family λ is a polynomial of degree at most two in independent uniform signs. Its fourth moment is at most 81 v⁴. One elementary proof for degree r uses induction on the number of signs. Write the polynomial as A+xB in the last sign. Its fourth moment is at most (‖A‖₄²+3‖B‖₄²)² by expanding and applying Cauchy–Schwarz. Induct with degrees r and r−1 to obtain ‖λ‖₄² ≤ 3^r ‖λ‖₂². It follows that E(λ−λ′)⁴ ≤ 168 v⁴, whereas the second moment is 2v². Cauchy–Schwarz on the event |λ−λ′|≥v bounds its probability below by 1/168. Choosing L=√m/ε now gives constant mean rejection, and a constant number of forward attempts suffices.

## Fourier energy for a hidden mark

Use H_x(θ) from the [register family](model.md), dropping its common phase. Fix the classical random seed and work with purified states ψ_x(θ) and ψ_null just before or after each operation. The null state is independent of θ. Set L=20/ε for this argument. Let g be a unit L² wavefunction of θ whose unitary Fourier transform is

    ĝ(ξ)=L^(−1/2) cos(πξ/(2L)) exp(−3iεξ),   |ξ|≤L,

and zero elsewhere, with kernel exp(−iξθ). By translation and Parseval, the density |g|² has mean 3ε and variance π²/(4L²), since the cosine vanishes at the endpoints. More than 99% lies in [2ε,4ε] by Chebyshev. Also ‖θg‖₂ ≤ 4ε. Outside the promise interval use the same marked unitaries without demanding a decision guarantee.

Let f be the Fourier transform of g(ψ_x−ψ_null). It is initially zero. Free unitaries act pointwise and preserve its weighted norm. Split every query into pieces of length at most L/2, preserving the total budgets. Just before a piece let s be the remaining backward time including that piece. Define

    D₀=4L+2B,     w_s(ξ)=clip((2L+B+s−ξ)/D₀,0,1),
    E_s(f)=∫ w_s(ξ) ‖f(ξ)‖² dξ.

During a query of duration t the unmarked part stays fixed. On the marked space the new f is its old marked part translated by t plus a source

    a(ξ)=[ĝ(ξ−t)−ĝ(ξ)] Π_x ψ_null.

Writing p_x=‖Π_x ψ_null‖² for that step, Parseval gives ‖a‖₂ ≤ 4ε |t|√p_x. This uses the actual phase localization of the packet.

**Forward piece.** For t positive the weight stays indexed by s. Translation decreases the old marked energy. On the source support [−L,L+t] the difference w_s(ξ−t)−w_s(ξ) equals exactly t/D₀, because both arguments lie in the linear region. If z is the ordinary L² norm of the translated old marked part on that interval, the total energy increase is bounded by

    −(t/D₀) z² + 2z ‖a‖₂ + ‖a‖₂² ≤ C ε² (L+B) t p_x.

This follows by maximizing the quadratic over z. Only the source support can contribute a cross term.

**Backward piece.** For t=−u negative, w_(s−u)(ξ−u)=w_s(ξ). The untouched component loses weight. The square root of the energy can therefore increase by at most 4ε u√p_x by the triangle inequality.

Iterate these estimates. Positive energy increments sum under a square root, and the backward norm increments can be added outside it because √((x+y)²+a) ≤ √(x²+a)+y for nonnegative x,y,a. By Cauchy–Schwarz on the backward pieces,

    E_final ≤ C′ ε² (L+B) Σ_steps |t| p_x.

## Turning detection into a lower bound

For each x and promised θ the final measurement probabilities under the alternative and null differ by at least 1/3 after averaging over seeds. Hence the seed-averaged squared vector distance is at least 1/9, by trace-distance contraction and Jensen. Equivalently the mean of 1−Re⟨ψ_null,ψ_x⟩ is at least 1/18. It is nonnegative elsewhere. Integrating against |g|² and applying Parseval gives a constant lower bound on the magnitude of the average inner product of f with ĝ ψ_null. This latter test function has norm one and support [−L,L], where w_0 ≥ 1/4. Weighted Cauchy–Schwarz implies that the mean final energy is bounded below by a constant for every x.

At every step the null probabilities sum to one over all n marks. Sum the energy bounds over x and average over seeds. The result is n ≤ C″ ε² (L+B) T. Substituting L and using m < 2n gives the claimed bound. The ability to learn a mark phase of unknown strength is precisely where a small backward budget fails. A controlled bypass would invalidate the removal of the global phase and is outside the argument.

[Model](model.md) · [Finite check](../verification/check.py) · [Learning guide](../learning/README.md) · [References](../references/RELATED_WORK.md)
