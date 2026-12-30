# Field descent and the finite-field counting boundary

Date: 2026-09-25T22:22:15+09:00
Agent: codex
Status: proved/agent for the elementary field-transport and counting arguments;
the Auslander--Gorenstein conjecture remains open.

Use finite right modules. The owner now permits any convenient field
assumptions. The first working choice is k=F_2, without restricting the
class of finite-dimensional k-algebras. Changing that field choice later
is within the mandate.

## 1. Scalar extension preserves the whole hypothesis

Let K/k be any field extension, A a finite-dimensional k-algebra, and
write A_K=K tensor_k A and M_K=K tensor_k M. No splitness or separability
assumption is needed for the following statements:

1. For every finite A-module M, projective and injective dimensions are
   unchanged by scalar extension, including infinite values.
2. The minimal injective coresolution of A_K is obtained by extending
   the minimal injective coresolution of A, term by term.
3. Every finite-stage Auslander condition, the full Auslander condition,
   and Iwanaga--Gorensteinness hold for A exactly when they hold for A_K.

Here is a direct proof, including the point where a splitness assumption
can be avoided. Put J=rad A. The ideal K tensor_k J is nilpotent and
therefore lies in rad(A_K). Equality of these ideals is not needed.
If P_bullet -> M is a minimal projective resolution, every differential
has image in the radical of its target. Tensoring with K preserves
exactness and projectivity, and its differentials have image in

```text
K tensor_k (P_i J) = (P_i)_K (K tensor_k J)
                  contained in (P_i)_K rad(A_K).
```

Thus the extended resolution is minimal. Each nonzero term stays
nonzero, so projective dimension is unchanged. This also applies to
left modules by passage to the opposite algebra. Finite-dimensional
duality gives the natural A_K-module identification

```text
K tensor_k D_k(M) = D_K(M_K).
```

Dualizing a minimal injective coresolution converts it into a minimal
projective resolution of D_k(M). The preceding argument and this
duality identification prove the injective assertions. In particular
each actual term I^i(A) base-changes to I^i(A_K), and its projective
dimension is unchanged. This proves all three assertions on both sides.

The older
[split-basic scalar-extension note](../../ar-map-counterexample/notes/2026-07-21-110658-scalar-extension-invariance.md)
also preserves the vertex labels and the AR map. Those stronger labelled
statements need its split-basic hypothesis. The present argument only
concerns minimal resolutions and their dimensions and does not assert
preservation of indecomposability or of the number of simple types.

## 2. Universal AGC is invariant under algebraic field extension

Let AG(k) denote the full Auslander--Gorenstein assertion for every
finite-dimensional k-algebra. For any extension K/k,

```text
AG(K) implies AG(k).
```

Indeed extend an algebra satisfying the Auslander condition and use
Section 1 twice, for the hypothesis and the conclusion.

If K/k is algebraic, the converse also holds. Given a finite-dimensional
K-algebra B, choose a basis containing its identity. The finitely many
structure constants lie in a finite extension L/k inside K. They
define a finite-dimensional L-algebra B_0 with

```text
K tensor_L B_0 = B.
```

Associativity and the identity descend because their structure-constant
equations hold in L. If B satisfies the Auslander condition, Section 1
shows that B_0 does too. Regard B_0 as a k-algebra: it is finite-dimensional
because [L:k] is finite. Its finitely generated module category, its
minimal resolutions, and all dimensions in question are unchanged by
this change in the specified central base field. AG(k) therefore gives
finite self-injective dimensions for B_0, and extension to K gives the
conclusion for B. Consequently

```text
AG(k) iff AG(K) whenever K/k is algebraic.
```

In particular AG(F_2), AG(F_(2^m)) for any fixed m>=1, and AG(overline F_2)
are equivalent. A proof over F_2 would meet the amended campaign mandate
and would cover every algebraic extension of F_2. The same statement
holds with any prime field in place of F_2.

This is field transport, not a proof of any AG(k). In particular, no
specialization argument from arbitrary characteristic-two fields to
algebraic extensions of F_2 has been established here.

## 3. What finite-field counting actually supplies

Let A be a nonzero finite-dimensional F_q-algebra of dimension a,
satisfying the full Auslander condition. Put C_0=A and let C_n be its
actual n-th minimal injective cosyzygy. The existing
[finite-injective-generator proof](../../homological-implications/notes/2026-09-09-192536-finite-injective-generators-and-projective-summand-cuts.md)
shows that

```text
C_n != 0 implies pd_A C_n = n
                 and Ext_A^j(C_n,C_n)=0 for every j>0.
```

The argument was checked again for this use. The Auslander bounds give
pd C_n<=n by induction. For n>=1 and C_n nonzero, the exact sequence
0 -> C_(n-1) -> I^(n-1) -> C_n -> 0 is nonsplit by essentiality of the
injective envelope. Its nonzero extension class shifts, through the
preceding injective terms, to Ext_A^n(C_n,A). This proves equality.
The same dimension shifting identifies Ext_A^j(C_n,C_n) with
Ext_A^(j+n)(C_n,A), which is zero for j>0.

Thus nonzero cosyzygies at different indices cannot be isomorphic.
There are at most q^(a*m^2) module structures on a fixed m-dimensional
F_q-vector space: specifying the actions of a basis of A requires a
matrices of size m, and the algebra relations only reduce this count.
Consequently, for every integer D>=1,

```text
#{n >= 0 : 0 < dim_Fq C_n <= D} <= sum_(m=1)^D q^(a*m^2).
```

If the regular coresolution never terminates, dim_Fq C_n therefore tends
to infinity. In particular a uniform bound on these dimensions would
prove termination. Finiteness of the coefficient field alone supplies
no such bound: it makes only each fixed-dimensional set finite.

The finite number of injective types also supplies no bound on their
multiplicities. Treating the injective coresolution as a finite-state
process without controlling those multiplicities would repeat the
missing step. This counting observation does not construct a
nonterminating Auslander coresolution and does not refute AGC.

## 4. Existing prerequisite boundary

The broader implication thread already records substantially more than
the initial finite-grade observation:

- [Claim 94](../../homological-implications/CLAIMS.md#94-finite-pd-modules-under-the-auslander-condition-and-injective-cuts)
  identifies the finite-pd injective sum T, the exact category of
  finite-pd modules, and the canonical tilting modules T direct-sum C_n.
- [Claims 125--128](../../homological-implications/CLAIMS.md#125-exact-grade-and-the-finite-homological-core-under-the-auslander-condition)
  give exact grade, the category of modules orthogonal to A, canonical
  corner reductions, and the remaining higher-Tor obstruction.
- [Claim 174](../../homological-implications/CLAIMS.md#174-injective-wakamatsu-tests-encode-c-together-with-gorenstein-symmetry)
  prevents treating injective Wakamatsu completion as an available
  theorem; its universal form contains major open conjectures.

The finite-pd and exact-grade arguments were read and checked for the
uses above. The deeper corner results retain their recorded agent
provenance; this note does not independently reprove them or use them
to claim a resolution. They should be consulted before revisiting those
routes. The newly permitted field choice does not erase their gaps.

The fresh forward-citation check of the labelled conjecture source,
Klász--Marczinzik, arXiv:2508.19079v1, completed on 2026-09-25:
Semantic Scholar returned four works and OpenAlex zero, both fully
paginated. None supplied a resolution of full AGC. Shen's v2 source
was checked at lines 754--790 for the simple-grade criterion, and
Klász--Kleinau--Marczinzik--Marquardt v2 was checked at lines 195--223
and 373--390 for the distinction between full AGC and the proved
AR-map characterization. Zhao's new arXiv:2609.25539v1, lines 1021--1106,
transfers AGC across suitable Frobenius extensions; it does not prove
AGC for all algebras. These are literature checks, not campaign results.

## Canonical implications

The mandate, goal, ledger, and index now permit freely chosen fields.
Claim 1 records the reusable field-transport theorem. The finite-field
counting boundary remains in this note as a route audit, not a separate
claim of progress toward termination. The full conjecture remains open;
no module computations or data files were produced.
