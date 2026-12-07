# The configuration cost of antiferromagnetic exchange

On a uniform Heisenberg ring, the best single Néel determinant has exchange energy per site $`-J/4`$. A product of singlets on alternating bonds already reaches $`-3J/8`$. How many independently optimized determinants does it take to recover *any fixed fraction* of this difference? The answer is exponential in the number of sites. The conclusion holds for a sum of nonorthogonal determinants with arbitrary coefficients, even in the limit of singular decompositions.

A second way to obtain spin correlations is to prepare a determinant with charge fluctuations and coherently select one particle per site. The success probability then enters the bound. For an exact array of singlets the best possible tradeoff between the number of orthogonal input configurations and the probability of acceptance can be attained for every integer configuration count.

## Physical model and results

Take $`L=2m\ge4`$ sites with periodic boundary conditions and antiferromagnetic exchange $`J>0`$. Site $`i`$ has two fermionic modes, spin up and spin down, and the physical spin space has exactly one electron per site. Choose the order of modes by site, then by spin. This fixes the fermionic representation in which orbitals, Slater determinants, and Gaussian states are counted. In that space,

```math
H=J\sum_{i=1}^{L}\mathbf{S}_{i}\cdot\mathbf{S}_{i+1},
```

where $`P_{i}=\vert s_{i}\rangle\langle s_{i}\vert`$ projects onto the bond singlet and $`\mathbf{S}_{i}\cdot\mathbf{S}_{i+1}=I/4-P_{i}`$. Here $`\vert s_{i}\rangle`$ is the two-spin singlet on sites $`i,i+1`$ and $`L+1`$ means site 1. Off the spin space, extend each local $`P_{i}`$ by zero on charge sectors outside the two singly occupied sites. Write $`E=\langle H\rangle`$ and $`p=1/4-E/(JL)`$, the mean singlet probability of all bonds in the spin space.

For $`p>1/2`$ define the binary relative entropy in nats by

```math
d(p)=p\ln(2p)+(1-p)\ln(2(1-p)).
```

At $`p=1`$ take $`0\ln0=0`$. In the proofs below put $`d_+(p)=d(p)`$ on $`p>1/2`$ and $`d_+(p)=0`$ otherwise. This extension is convex and nondecreasing.

| Resource for a normalized pure physical output | Bound at $`p>1/2`$ |
| --- | --- |
| $`K`$ orthonormal fermionic Gaussian configurations in a span containing the state | $`\ln K\ge (L/2)d(p)`$ |
| $`K`$ arbitrary Slater determinants, allowing independent global orbitals and border rank | $`\ln K\ge [L^2/(4(L-1))]d(p)`$ |
| One coherent single-occupancy projection of an orthonormal $`K`$-Gaussian input, accepted with probability $`a`$ | $`\ln(K/a)\ge (L/2)d(p)`$ |

The second row concerns determinants of fixed particle number. The first and third rows also cover pure Bogoliubov Gaussian basis states. The physical single-occupancy promise is on the output state. Individual basis states in either linear expansion may have empty and doubly occupied sites.

## From energy to a disjoint matching

The even and odd bonds form two perfect matchings of $`m`$ dimers each. Their average singlet probabilities have mean $`p`$. Choose a matching with mean at least $`p`$. Only projectors in the chosen matching are multiplied.

On one bond the singlet has two equal-magnitude occupation amplitudes on disjoint pairs of modes. A mode permutation and phase change put it in the [four-mode normal form](model.md#exact-equivalence-to-the-standard-fermionic-magic-state). Both operations preserve Gaussianity. For every subset of $`r`$ edges of the matching, [the subset fidelity lemma](orthogonal_configurations.md) therefore bounds the probability that any pure Gaussian passes all $`r`$ tests by $`2^{-r}`$. The input may have correlations across the whole ring. Permuting entire sites across the periodic boundary is a fermionic permutation. Its sign on a physical spin string is independent of the spins.

More generally, take $`s`$ commuting projectors for which a family of normalized vectors obeys this same subset bound. For $`t\ge0`$ the operator $`A=\exp(t\sum_{j}P_{j})`$ has a product expansion in factors $`I+(e^t-1)P_{j}`$ with nonnegative coefficients. Every vector of the family then satisfies $`\langle A\rangle\le[(1+e^t)/2]^s`$. If a normalized state in an orthonormal span of $`R`$ such vectors passes a mean fraction $`f`$, Jensen's inequality and the trace of this positive operator on that span give

```math
e^{tsf}\le\langle A\rangle\le R\left(\frac{1+e^t}{2}\right)^s.
```

For $`1/2\lt f\lt 1`$ choose $`t=\ln(f/(1-f))`$. Use $`t=0`$ for $`f\le1/2`$ and take $`t\to\infty`$ at $`f=1`$. Thus $`\ln R\ge s d_+(f)`$. Applying this with the selected matching gives the orthonormal Gaussian bound in the table.

There is also a full-Fock-space version of this row. Give each nonsingly occupied site the energy penalty $`U(n_{i}-1)^2`$, where $`n_{i}`$ is its total occupation. With $`Q_{i}`$ the projector onto single occupancy, the full bond identity is $`\mathbf{S}_{i}\cdot\mathbf{S}_{i+1}=Q_{i}Q_{i+1}/4-P_{i}`$. Since $`1-Q_{i}Q_{i+1}\le(1-Q_{i})+(1-Q_{i+1})`$, the penalized Hamiltonian at $`U\ge J/2`$ satisfies $`H_{U}\ge JL/4-J\sum_{i}P_{i}`$. The first row therefore applies with $`p=1/4-\langle H_{U}\rangle/(JL)`$ as a lower bound on the mean singlet fraction. This model has exchange and charge penalties. The result does not require a Hubbard strong-coupling approximation.

## Arbitrary nonorthogonal Slater determinants

The trace argument on the original Gaussian list needs orthogonality. To handle separately optimized, possibly almost linearly dependent Slaters, use two different partitions of the same physical state.

**Cut the particles.** Let $`V`$ be the single-electron space of dimension $`2L`$, and $`k=L/2`$. Contraction of the $`L`$-electron exterior vector $`\psi`$ defines a linear map

```math
F_\psi:\bigwedge^k V^*\longrightarrow\bigwedge^{L-k}V.
```

For a single determinant the image is the exterior power of order $`L-k`$ of its $`L`$-dimensional occupied space. Its dimension is $`B=\binom{L}{k}`$. By linearity and rank subadditivity, $`K`$ determinants give $`\operatorname{rank}F_\psi\le KB`$. This inequality also holds for limits of such sums because every minor of order $`KB+1`$ vanishes throughout the sequence. No condition on orbital overlaps or coefficients enters.

**Cut the sites.** When $`\psi`$ has one electron per site, contraction with two spin modes of one site gives zero. Contracting $`k`$ distinct sites $`A`$ leaves no particle on those sites and one on every remaining site. Different $`A`$ occupy disjoint blocks on both sides of the contraction matrix. Inside such a block the entries are the spin amplitudes arranged by assignments on $`A`$ and its complement. The exterior reordering sign depends only on the subset of sites. Thus the block's matrix rank is the spin Schmidt rank $`R_{A}`$ of $`\psi`$ across that cut. Averaging uniformly over all balanced cuts gives

```math
K\ge \frac{\operatorname{rank}F_\psi}{B}
=\frac{1}{B}\sum_{\lvert A\rvert=k}R_{A}.
```

**Use exchange on the crossing edges.** For a given cut keep just the $`s`$ matching edges which cross it. A vector that is product across the cut may be entangled within either side. On the endpoints of any $`r`$ of these edges its density operator still factors across the cut. The product of $`r`$ singlets is maximally entangled in dimension $`2^r`$ across those endpoints. The overlap of a product density operator with this target is at most $`2^{-r}`$, by convexity and the largest squared Schmidt coefficient. The $`R_{A}`$ Schmidt product vectors of $`\psi`$ form an orthonormal family to which the moment argument applies. If the crossing edges have average singlet probability $`f_{A}`$, then $`\ln R_{A}\ge s d_+(f_{A})`$, including a zero bound for an empty crossing set.

Each selected edge crosses a uniformly random balanced cut with probability $`c=L/[2(L-1)]`$. Therefore $`\mathbb{E} s=cm`$, and $`\mathbb{E}[s f_{A}]/(cm)`$ is the chosen matching's average singlet fraction. Jensen's inequality, first for the logarithm and then for $`d_+`$ with weights proportional to $`s`$, now gives

```math
\begin{aligned}
\ln K &\ge \mathbb{E}\ln R_{A} \\
&\ge cm\,d_+\!\left(\frac{\mathbb{E}[s f_{A}]}{cm}\right) \\
&\ge \frac{L^2}{4(L-1)}d_+(p).
\end{aligned}
```

This proves the second row for Slater border rank. It gives no $`K`$-only bound here for a nonorthogonal expansion in particle-number-indefinite paired Gaussians. Border rank takes a limit to the specified physical state. It is distinct from allowing a fixed vector-norm error to that state.

## Comparison at the same energy accuracy

A Néel occupation string is one determinant. Every bond has singlet probability $`1/2`$, so $`E/(JL)=-1/4`$. The bounds thus identify the sharp asymptotic best density for subexponentially many determinants. An alternating singlet array has singlet fraction 1 on its own bonds and $`1/4`$ between independent dimers. It reaches $`-3J/8`$ per site with parallel two-spin preparation gates.

For a comparison relative to the true ground energy $`E_0`$, take $`L\ge32`$ divisible by $`16`$ and request $`E-E_0\le JL/16`$. Prepare a ground state of each open 16-site block, with definite total spin and spin component zero. Each site has zero mean spin by rotations about the $`z`$ axis and by a half turn about $`x`$. The product has zero expectation on the omitted bonds. Each omitted bond lowers the ground energy by at most $`3J/4`$, so the product's energy exceeds $`E_0`$ by at most $`3JL/64`$. At fixed block size a compiled circuit uses constant depth and $`O(L)`$ gates. Fixed precision suffices since the target permits a further $`JL/64`$ of error. The dimer trial implies $`E_0\le-3JL/8`$, so *every* state at the requested accuracy has $`p\ge9/16`$. Both configuration bounds are exponential at exactly that accuracy. The block calculation also gives a compact classical solution.

## The price of a single occupancy projection

Define $`P=\prod_{i} Q_{i}`$. Prepare a normalized seed $`\phi`$ in a span of $`K`$ orthonormal Gaussians, make one coherent yes/no measurement of single occupancy on all sites, and accept only on success. It must preserve the spin superposition within the accepted subspace. The accepted state is $`P\phi/\sqrt a`$, with $`a=\Vert P\phi\Vert^2>0`$. All attempts count.

The projector $`P`$ commutes with the matching's singlet projectors, so $`PAP\le A`$ for its positive exponential moment. Replacing the upper bound on the accepted expectation by $`\langle\phi\vert A\vert\phi\rangle/a`$ proves the third row. In particular, a single optimized Gaussian seed needs exponentially many independent trials on average to reach a fixed sub-Néel exchange density with this filter.

For the exact product of $`m`$ specified singlets choose its aligned matching, where $`f=1`$. The optimal acceptance probability is

```math
a_{\max}(K)=\min\{1,K/2^m\}.
```

To see the construction, take the bonding and antibonding orbitals on each dimer. Filling both spins in the bonding orbital gives one determinant. Filling both spins in the antibonding orbital gives an orthogonal determinant. The accepted piece of each has magnitude $`1/\sqrt2`$ along the same singlet, with opposite signs. All $`2^m`$ product choices are mutually orthogonal determinants from one common orbital basis. Choose any $`K\le 2^m`$ of them and add their normalized amplitudes with equal weight $`1/\sqrt K`$, correcting those signs. Projection leaves exactly the target times $`\sqrt{K/2^m}`$. For $`K\ge2^m`$ the target itself is allowed as a seed in the span. Preparing the chosen coherent combination is an input resource. No efficiency bound for preparing every $`K`$-term combination is needed for the acceptance optimum.

The [source comparison](../references/related_work.md#uniform-exchange-and-projected-determinants) discusses physical Gutzwiller filters and configurations selected from spin samples. Calculating a projected ansatz classically or regenerating failed dimers locally uses different resources from this one-shot projection. [Finite checks](../verification/README.md#exchange-ring-and-projection) reproduce the energy, particle-cut, and exact-acceptance examples.
