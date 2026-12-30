# Annihilators of syzygies of cyclic-winding bands

Date: 2026-11-06T15:15:23+09:00
Agent: Codex

Status: proved/agent. Constructing-agent proof, not independently audited
or owner-checked. This excludes another class from the delayed-annihilator
search for Problem 12. It neither constructs controlled embeddings for
these syzygies nor resolves the problem. No historical novelty claim is made.

## 1. Statement and conventions

Let A=kQ/I be a finite-dimensional basic bound-quiver algebra over any
field k. We use right modules and multiply paths in traversal order.
Let S be an oriented cycle graph which is not a directed cycle, and
w:S→Q a quiver map locally injective on arrows entering a vertex and
on arrows leaving a vertex. Choose one arrow b of S. For λ∈k× and n≥1,
put kⁿ at every vertex of S, assign J_n(λ) to b and identities to the
other arrows, and push down along w. Denote the resulting representation
by M_n(λ).

Assume these representations satisfy I for every λ∈k× and n≥1. For
example, this holds for a cyclic winding through a monomial quotient of
A. Neither primitivity nor indecomposability is needed for the statement.
Write Ω_A M for the kernel of a minimal projective cover.

**Theorem.** There is an ideal D_w⊂A, independent of λ and n, such that

```text
ann_A Ω_A M_n(λ) = D_w                 for every λ∈k× and n≥2.
```

Every element of D_w also annihilates Ω_A M_1(λ), for every λ∈k×.
Consequently D_w is the common annihilator of all these syzygies.
The analogous assertion holds for the cokernels of minimal injective
envelopes, with a possibly different common ideal.

This assertion permits non-monomial relations in A. It does not assert
that these modules form Auslander–Reiten tubes. If, in an application,
the M_n(λ) are an actual homogeneous tube and their syzygies are another
whole tube with quasi-length n, the second syzygy module already detects
the latter tube's common annihilator.

## 2. A projective cover with fixed path coordinates

Call a vertex p of S a peak if both its incident arrows leave p. The
radical of M_n(λ) is the direct sum of the coordinate spaces at the
non-peaks. Indeed, each such position has an incoming arrow, its arrow
map is invertible, and local injectivity ensures that the corresponding
individual coordinate space lies in the radical. No arrow enters a
peak. Thus the top consists of n copies of the simple at w(p) for each
peak p, with multiplicities when peaks have the same image in Q.

For each peak take a separate copy of e_{w(p)}A, and put

```text
P = ⊕_{p a peak} e_{w(p)}A,       P_n = kⁿ ⊗_k P.
```

The map π_n(λ):P_n→M_n(λ) sending the generator in each peak summand
to that peak's coordinate space is a minimal projective cover. It is
surjective since every vertex of the finite acyclic quiver S can be
reached from a peak by a directed path. It induces an isomorphism on tops.

Choose, once and for all, a basis of each e_{w(p)}A consisting of residue
classes of paths, separately in each endpoint component e_{w(p)}Ae_v.
Such bases exist because path classes span these spaces; no monomial
assumption on I is needed. Let E be the resulting basis of P, retaining
which peak summand each basis vector belongs to.

From a fixed peak there is at most one lift of a prescribed Q-path,
by local injectivity on outgoing arrows. A directed path in S cannot
pass through b twice. Therefore, for each x∈E, the restriction of
π_n(λ) to kⁿ⊗x is either zero or maps into one fixed position s of S
by precisely I_n or J_n(λ). The alternative and the position s are
independent of n and λ. This remains true when distinct positions have
the same image in Q: those positions are separate coordinate summands
of M_n(λ).

Partition E into E_0, whose images are zero, and sets E_s indexed by
positions s, whose images lie in the s-coordinate. Every E_s is nonempty
because π_n(λ) is surjective. Write ε_x=0 or 1 according as x∈E_s maps
by I_n or J_n(λ).

## 3. Kernel generators with only I and J

Set J=J_n(λ). Choose a reference x_s∈E_s for each position. The kernel
K_n(λ)=ker π_n(λ) is spanned as a vector space by the following vectors,
where v ranges through kⁿ:

* v⊗x for x∈E_0;
* v⊗x−v⊗x_s when x∈E_s\{x_s} and ε_x=ε_{x_s};
* v⊗x−(vJ)⊗x_s when ε_x=1 and ε_{x_s}=0;
* (vJ)⊗x−v⊗x_s when ε_x=0 and ε_{x_s}=1.

All these vectors lie in the kernel. They span it because the map on
each E_s is a row of invertible blocks, and these are the usual relations
against one chosen block. In the last case multiplying the free variable
by J is permissible since λ≠0. Together with E_0 they account for the
entire domain partition. In particular, no inverse or higher power of J
is needed in these spanning vectors.

For r∈A write its right action on the fixed basis of P as

```text
x r = Σ_{y∈E} c_{x,y}(r)y.
```

The coefficients c_{x,y}(r) are k-linear functions of r, independent of
λ and n. Right multiplication on P_n acts on the P factor only.
It follows from the displayed kernel generators that r annihilates K_n(λ)
exactly when a fixed list of block equations holds. Each equation has
one of the forms

```text
c(r) I_n = 0,       c(r) I_n + d(r) J_n(λ) = 0,
```

with c,d fixed linear forms on A. These equations are obtained by taking
the coefficient of every y∈E after multiplying each generator by r.
Their list does not depend on λ or n.

For n≥2, the matrices I_n and J_n(λ) are linearly independent: the
superdiagonal first forces the coefficient of J_n(λ) to vanish, and
then the diagonal forces that of I_n to vanish. Hence the annihilator
is the common kernel of the same scalar linear forms c and d for all
λ∈k× and n≥2. Call it D_w. It is an ideal because it is a module
annihilator. Vanishing of these scalar forms also suffices at n=1,
proving the assertion about all parameters and sizes.

## 4. Injective envelopes and relevance to Problem 12

Apply the theorem to the k-dual modules over Aᵒᵖ. Reversing the arrows
of S gives the same type of winding. Transposing the exceptional Jordan
block can be changed back to Jordan form by a simultaneous change of
basis at all positions. The dual of a minimal injective envelope is a
minimal projective cover. Dualizing its kernel therefore proves the
assertion for cokernels of injective envelopes. Annihilators correspond
under the identification of the underlying vector spaces of A and Aᵒᵖ.

For a selfinjective algebra, syzygy preserves stable Auslander–Reiten
components. When the original band tube and its syzygy component are
whole homogeneous tubes with quasi-length preserved, the theorem applies
to their tube annihilators. It rules out a drop after quasi-length four
in this class, without assuming any controlled embedding transports
through syzygy. Such transport has additional hypotheses in
[the earlier syzygy construction](2026-11-06-121703-problem-12-syzygy-transport.md).

In particular, testing higher Jordan-block sizes in first syzygies of
cyclic-winding bands cannot produce the delayed-annihilator obstruction
of [the annihilator note](2026-11-06-131003-problem-12-annihilators.md).
This is a structural exclusion, independent of the finite-field probes
which suggested it. No computation is used in the proof.

One application motivating the search is the largest string quotient of a
weighted surface algebra. Erdmann–Skowroński, *Weighted surface algebras*,
[arXiv:1703.02346v3](https://arxiv.org/abs/1703.02346v3), constructs this
quotient in section 10: local file
`references/items/arxiv/1703.02346v3/source/arxiv-source.tex`, lines
7228–7262. Its ideal is generated by the individual paths αf(α) and
A_α. Thus its cyclic-winding bands satisfy the hypothesis over the
weighted surface algebra as well. The source does not assert that all
modules, or all homogeneous tubes, arise from this quotient or its
syzygies. That classification gap remains open in this investigation.

## Canonical implications

Add the annihilator theorem as a reusable claim and remove first syzygies
and cosyzygies of these winding families from the delayed-annihilator
search. Controlled embeddings for those components remain a separate
question. Problem 12 remains unresolved for arbitrary tame algebras.
