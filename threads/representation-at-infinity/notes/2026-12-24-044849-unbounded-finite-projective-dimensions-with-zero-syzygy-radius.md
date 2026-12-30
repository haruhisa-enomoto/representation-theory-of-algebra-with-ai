# Unbounded finite projective dimensions with zero syzygy radius

Date: 2026-12-24T04:48:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be any field of characteristic zero. For a finite-dimensional
k-algebra A write Ω for minimal syzygy and use nonzero finite left
modules X of finite projective dimension throughout. Define

    b_n(A) = sup |Ωⁿ X|/|X|,          r_f(A)=lim b_n(A)^{1/n},
    D_n(A) = min {|X| : pd X=n},
    p_A(N) = max {pd X : |X|≤N}.

Use |−| for k-dimension. In the statements on D_n and p_A we
will have nonempty sets and finite extrema, taking N large enough.

**Theorem.** For each sufficiently large integer a there is an
ordinary split basic finite-dimensional k-algebra A with

    log b_n(A) = −(n/a) log n + O(n),
    log D_n(A) =  (n/a) log n + O(n),                                  (1)
    p_A(N) ∼ a log N / log log N.

All three estimates persist with the same a under k-linear bounded
derived equivalence. In particular A has infinite little finitistic
dimension but r_f(A)=0. The [positive eigenvalue interval](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md)
on the closed cone from finite-pd modules is empty although **no
power** of syzygy vanishes on this cone. On the other hand the
[periodic pure-injective criterion](2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md) gives a
nonzero G with ΩG≅G satisfying every finite implication valid on
these modules.

## Proof

Take the [finitely presented B and substitution σ](2026-12-24-044820-an-exact-corner-functor-with-factorial-loss-of-dimension.md)
with T(V)=σ(1)V acted on via σ. All finite V terminate. The
suprema c_m of |T^m V|/|V| satisfy

    1 / Σ_{j=0}^m ((j+2)!/2)  ≤ c_m ≤ 2/(m+2)!.

Indeed the left side comes from V(m) with T^m V(m)=V(0)≅k as
a vector space. Hence log c_m=−m log m+O(m), by the integral
bounds on log(m!). Use [the realization theorem](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md)
with a=d+1. Further positive shifts in Section 3 of that proof,
lengthening the line in Section 4, give every larger a.

The upper bound (2) there gives the upper estimate on b_n in (1).
For the reverse bound let m=⌈n/a⌉ and i=n−dm. For n large one
has 0≤i≤m, so (3) there gives b_n≥C' c_m. This proves the first
estimate, and |X|≥1/b_n when pd X≥n proves the lower bound on D_n.

For the upper bound take X_m=N(V(m)) as in Section 6 of the
realization, with

    |X_m|=3 Σ_{j=0}^m ((j+2)!/2).

Its reduced resolution C has nonzero homology in degree am and no
homology above am+1, including the odd steps. Thus

    am ≤ pd X_m ≤ am+1+g,

where g bounds the global dimension of the auxiliary algebra G.
With m=⌈n/a⌉ this requires at most a+g syzygies to reach projective
dimension exactly n. Their sizes are bounded by a fixed multiple
of |X_m|. This proves the upper estimate on D_n and gives modules
of every finite projective dimension. The minimum can always be
attained on an indecomposable by taking a summand of greatest pd.

In particular D_n tends to infinity. The largest n with D_n≤N
has the asserted asymptotics by comparison with
(a±ε) log N / log log N for any fixed 0<ε<a. The eventual lower
bound on D_n applies to all n above the larger comparison value.
No monotonicity of D_n is needed.

## Invariance

Let A' be derived equivalent to A. The [shifted transfers](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md)
R,L commute with syzygy on profiles and compose to a fixed power
Ω^h on both sides. Both take finite-pd profiles of actual modules
to such profiles, allowing zero, and increase mass by at most a
constant K≥1. Thus

    b_{n+h}(A) ≤ K² b_n(A'),          b_{n+h}(A') ≤ K² b_n(A).

If pd X=n+h then the image module under R has pd between n
and n+h. Indeed Ωⁿ LRX is nonzero and Ω^{n+h+1} RX vanishes,
where these statements can be read on profiles alone. Taking at
most h additional syzygies gives D_n(A')≤K' D_{n+h}(A) for a
constant K'. The same holds with A and A' interchanged. These
inequalities give (1) on A' and hence the estimate on p_{A'}.
In particular different a give pairwise derived inequivalent
algebras.
