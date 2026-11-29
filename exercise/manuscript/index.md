# Target index and proof coverage

A theorem name in the last column identifies the exact Lean component. The word **step** means that the named declaration proves the indicated part of the written argument. Python checks replay finite examples, symbolic identities or records. A row can have a complete written proof without a Lean formalization. The numbered sections above give the premises, proofs and unresolved estimates.

| Target | Result and scope | Evidence or next obligation |
|---|---|---|
| A.1 | Finite Wilson law and canonical coarse disintegration | Haar change of variables; transfer-matrix limit [1,2]; link residual tests |
| A.2 | Infinite stationary DLR states exist | Compactness and local specification argument |
| A.3 | Uniform positive probability of a finite prescribed patch | Explicit bound; Lean positivity step `finiteEnergyPositive` |
| A.4 | Uniqueness and clustering for $\beta<1/[24(d-1)]$ | Dobrushin comparison with explicit row sum |
| A.5 | Finite Wilson samples | Chain CSVs, autocorrelation diagnostics and slices |
| A.6 | Adjacency IDS and regular-torus Bass pushforward | Local moment proof; full irregular planar limit requires more input |
| B.1 | Weighted Euler and trace identities | Rooted-cycle proof and independent primitive enumeration |
| B.2 | Unitary Bass identity | Elimination proof and determinant residuals |
| B.3 | Fixed regular square-root criterion | Pole proof; Lean discriminant step `exteriorQuadratic` |
| B.4 | Gap notions logically separate | Two interval models and direct covariant eigenvalues |
| B.5 | Fixed-base norm limit and finite Haar grid | Strong asymptotic freeness [5]; strict-edge probability unresolved |
| B.6 | Irregular boundary determinant | Schur identity and exact open-box Perron vector |
| C.1 | Finite-volume Landau bound with exterior main term | Written counting proof; Lean `primitiveError` combines the two errors |
| C.2 | Two-link threshold and exterior pushforwards | Singular value argument; root tests |
| C.3 | Near-flat Dirichlet trial bound | Axial gauge and sine trial; Lean `patchEnergy` squares the error |
| C.4 | Rare cubic patches reach the free edge | Local support, min–max and even moment proof |
| C.5 | One-sided IDS tail bound | Matching law open; finite spectra and window-dependent fits |
| C.6 | Conditional trace variance | Assumes the interacting Poincaré inequality; Lean division step `normalizedVariance` |
| C.7 | Two concentration windows | Chebyshev proof under C.6; independent pinned Haar samples |
| D.1 | Quenched log germ exists | Walk counting and dominated convergence |
| D.2 | Log derivative on reciprocal-support complement | Resolvent integral, with branch restrictions |
| D.3 | Cubic graph RH fails for the full law | Positive exterior moments and Pringsheim's theorem |
| D.4 | Completed regular reciprocity | Determinant algebra; Lean scalar factor `bassReciprocity` |
| D.5 | One degree gives one frequency grid | Period computation and uniqueness of Dirichlet series |
| E.1 | Geometric staircase fails | Prime number theorem; Lean `plateauEndpointError` and `noPlateauApproximation` |
| E.2 | Small gauge correction leaves the arithmetic criterion equivalent | Lean `smallCorrectionIff` and `sqrtScaleCorrection`; classical RH criterion [7] |
| E.3 | Proposed Weil-form realization | Open; test-function map and equality of forms needed |
| E.4 | Proposed Hecke realization | Open; prime-indexed operators and arithmetic representation needed |
| E.5 | Proposed deformation of zeros | Open; scaling, limiting kernel and zero control needed |
| E.6 | One-character inference fails | Explicit $SU(2)$ counterexample; Frobenius correspondence open |
| E.7 | Six transfer routes compared | Decision table with four criteria |
| F.1 | Arithmetic reproduction | Sieve, zero brackets, independent counts and explicit formula |
| F.2 | Gauge and finite-graph reproduction | Seeded simulation and spectrum scripts; data dictionary |
| F.3 | Local formal verification | Four modules, 17 declarations, canonical packet and axiom transcript |
| F.4 | Tagged Python replay | One named record per check |
| F.5 | Packaged exercise and research draft | Manifest and release links supplied; hosted record pending |
| G.1 | Normalized tree log vanishes and $H$ is forced | Counting proof; Lean `treeTraceLimit` and `collapsedFactor` |
| G.2 | Spectral and one-grid obstructions | Zero-germ and periodicity arguments with explicit domains |
| G.3 | Conditional continuation of the sum | Holomorphic logarithm; normal convergence needs its own proof |
| G.4 | Wilson prime-power coefficients vanish for this limit | Mellin calculation and Lean `zeroWeightedSum` |
| G.5 | Cubic rare-region inference fails on trees | Different geometry; G.1 applies even at identity transport |
| G.6 | Sufficient implication; an independent arithmetic construction is open | Lean `collapsedZeroFree`, `canonicalPostulate`, `actualZetaExclusion`, `canonicalEmbeddingIff` |
| G.7 | Five-prime finite test | Prespecified faces and correction; raw predictions, weights and held-out errors |
| G.8 | Typed conditional formalization | `PostulateZ`, regularized value at one, and local axiom audit |

# Corrections and dependencies

1. The Wilson Boltzmann weight is $e^{-S}$ for the positive plaquette action. The finite-time isotropic transfer matrix and the continuous-time Hamiltonian have different definitions.
2. We count seven units and 44 targets. The six-unit W2c-R geometry programme is background. One rebuilt W2c-R image gives a free lower bound $1/27648$, while later notes refer to $1/64$. Transferring either number requires the exact model, eliminated subspace and normalization of its certificate. No theorem of this exercise depends on choosing between them.
3. A finite graph has a conditional exterior measure defined by its fine spectrum. Obtaining it from a coarser law independently remains a separate requirement. A variance bound alone leaves its mean undetermined.
4. Strong convergence controls the spectral edge within any fixed positive tolerance. It leaves the probability of strict finite-rank undershoot undecided. The sharp Lifshitz law also remains open.
5. The prime-indexed limiting model loses every fixed Wilson-cycle coefficient. A free holomorphic correction makes the embedding an arithmetic zero-exclusion condition. A reverse theorem using independent surviving Wilson data requires a different observable.
6. The numerical prime-indexed Wilson model needs specified faces. For the experiment we chose edge-disjoint squares, $\beta=1$, and $H=1$ before fitting. Other choices define other finite models.
