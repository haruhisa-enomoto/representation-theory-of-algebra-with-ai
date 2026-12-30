# Isotypic base change in the mixed-characteristic candidate

Date: 2026-09-16T06:54:22+09:00
Agent: Codex

Evidence status: `proved/agent` for Sections 2–5. The equivalent axiom
used in Section 1 is `proved/literature` at the stated hypotheses.
The candidate is still not known to be extriangulated.

Use C,E,s from the [construction](2026-09-16-062447-mixed-characteristic-presentation-candidate.md)
and [lifting audit](2026-09-16-063952-mixed-characteristic-lifting-and-composition.md).
Thus k=F_p, End(M)=Z/p², t=p id_M, and

```
b u=ε_P,  u b=−t,  v a=ε_I,  a v=t.
```

The five nonzero elementary labels are δ,q,−εδ,−r,e, with sequences

```
δ:    P → 0 → I,
q:    P --ε→P --u→M,
−εδ:  P --u→M --v→I,
−r:   M --v→I --−ε→I,
e:    M --(b,v)→P⊕I --(u,a)→M.
```

## 1. An equivalent remaining axiom

For a sequence A --x→ B --y→ C of class η and any f:A→D, choose a
sequence D --d→ E --e₀→ C realizing f_*η. The good-base-change property
asks for g:B→E such that

```
g x=d f,    e₀ g=y,
A --(-f,x)→ D⊕B --(d,g)→ E realizes e₀*η.
```

Since (ET1)–(ET3), their dual lifting axiom, and composition closure of
inflations have already been proved for the candidate, (ET4) is equivalent
to this property for all η and f. This is the condition called (ET4-2)
in Kong–Lin–Wang, *The (ET4) axiom for Extriangulated Categories*,
[arXiv:2112.06445v1](https://arxiv.org/abs/2112.06445v1), Theorem `thm3`.
Checked local source:
`references/items/arxiv/2112.06445v1/source/arxiv-source.tex`,
lines 500–521 for the precise equivalence and lines 263–278 for the
base-change convention. The theorem assumes a pre-extriangulated category
and explicitly includes (ET0), composition closure of inflations.
It does not assert that (ET0) alone suffices. The source proof constructs
the octahedron from good squares and uses (ET0) to choose a conflation
for the composite.

The theorem proved below checks this property when η is a direct sum
of copies of one elementary nonzero label, with arbitrary split summands.
The multiplicity, the target D, and the prime p are unrestricted.

## 2. Elementary reductions valid before (ET4)

Good base change is invariant under isomorphisms of the input and chosen
output sequences. It is also invariant under replacing f by f+m x.
Indeed, replace a good g by g+d m. The middle shear

```
[[1,−m],[0,1]] : D⊕B → D⊕B
```

sends (-f,x) to (−f−m x,x) and intertwines the two second maps.
The extension class e₀*η is unchanged, and (m x)_*η=0.

In particular, every case with f_*η=0 is automatic. The Hom–E exact
sequence, which follows already from the lifting axioms, gives f=m x.
Use the split output D→D⊕C→C and g=(m,y). The resulting sequence is
isomorphic by a shear to the direct sum of the input sequence and
0→D --1→D, with precisely the required class. The Hom–E fact is also
stated for pre-extriangulated categories in the cited source, Lemma
`lem2.0`, lines 207–212. Alternatively its exactness here follows from
the normal-form lifting audit.

Isomorphisms f are automatic as well: transport the input sequence;
the good-square sequence is split because its first component −f is
invertible, and its prescribed extension class is zero.

Adding an unused direct summand to D adds an identity split summand to
the output and a sequence 0→X --1→X to the good-square sequence. Thus
it suffices to test the part of D used by f.

## 3. Four nontrivial elementary squares

After the preceding reductions, the following table lists all needed
nontrivial cases. Each output is written as D --d→ E --e₀→ C.

| Input label | f | Output sequence | g |
| --- | --- | --- | --- |
| δ | ε:P→P | P --u→M --−v→I | 0 |
| δ | u:P→M | M --−v→I --−ε→I | 0 |
| q | u:P→M | M --(b,v)→P⊕I --(u,a)→M | (1,0):P→P⊕I |
| −r | b:M→P | P --u→M --v→I | −a:I→M |

The output classes are respectively εδ,r,e,−εδ. The two squares in
each row commute by the displayed multiplication table. We check the
good-square sequences and their labels, not just the commutativity.

In the first row the good-square sequence is P --−ε→P --u→M, of
class −q. This is exactly (−v)*δ.

In the second row it is P --−u→M --−v→I, of class −εδ. Both signs
are removed by multiplying its middle term by −1; the required class
is (−ε)*δ.

In the third row it is

```
P --(-u,ε)→ M⊕P --[[b,1],[v,0]]→ P⊕I.
```

Replacing the P coordinate in the middle by p′=p+b m splits off
0→P --1→P. The remaining sequence is P --−u→M --v→I, of class
εδ. This agrees with (u,a)*q=(0,εδ).

In the fourth row it is

```
M --(-b,v)→ P⊕I --(u,−a)→ M,
```

of class −e, as follows by changing the sign of the P middle summand
and then of the last map in the elementary e sequence. The required
class is v*(−r)=−e. This checks the signs for odd p too.

For completeness, the map (b,v):M→P⊕I applied to −r reduces to
(b,0): its difference factors through the input inflation v. The
shear of Section 2 therefore handles this case. On e, both b and v
annihilate the extension, so it is a zero-pushforward case.

## 4. All multiplicities of a single type

We first record normal forms for arbitrary maps from powers of P or M.
These are statements about the actual additive category, not the
nonadditive digit comparison.

Every map P^n→D is isomorphic, under source and target automorphisms,
to a direct sum of

```
1:P→P,    ε:P→P,    u:P→M,    P→0,
```

with unused target summands. To see this, write its components as an
R-matrix into P summands and a k-matrix times u into M summands;
the component into I is zero. Split off units of the R-matrix, then
rank-reduce the u component. The operation b u=ε removes the residual
ε components on those source columns. The remaining ε matrix is
rank-reduced on complementary source and target spaces.

Every map M^n→D is similarly a direct sum of

```
1:M→M,    p:M→M,    b:M→P,    v:M→I,
(b,v):M→P⊕I,    M→0.
```

For this assertion write the components as B b, Z, D₀ v, where Z is
over Z/p² and B,D₀ are over k. Split off every unit block of Z.
Then Z=p T. The two row spaces of B and D₀ in (k^n)* admit a common
adapted basis: separate their intersection, their two complements,
and the complement to their sum. This gives respectively the (b,v),
b-only, v-only, and neither components. Maps from P and I target
summands to M target summands remove the p T entries on the first
three parts, using u b=−p and a v=p. Rank reduction of the remaining
p T gives p:M→M blocks and zeros. Every general linear transformation
over k needed on an M space lifts to one over Z/p². No coefficient-field
section is being assumed.

For each fixed elementary label τ, every automorphism of the first
object of τ^n extends to an isomorphism of its realizing sequence,
allowing an automorphism of the last object. Explicitly:

- for δ^n, use the same R-matrix on the last I^n;
- for q^n, use the same R-matrix on the middle P^n and any invertible
  lift of its residue on the last M^n;
- for (−εδ)^n, use residue matrices on the middle M^n and last I^n;
- for (−r)^n, use residue matrices on the two I^n terms;
- for e^n, use residue matrices on both middle summands and the same
  source matrix on the last M^n.

These formulas commute with both differentials and respect the label,
by the radical annihilation relations. Hence the map normal forms just
proved may be imposed without changing the isotypic nature of the input.

The problem is now a direct sum of the elementary cases of Section 3,
the isomorphism cases, and zero-pushforward cases. Direct sums of good
squares are good by additivity of s. This proves good base change for
τ^n and arbitrary f:P^n→D or f:M^n→D, respectively.

Here the elementary zero-pushforward assertions used in the reduction
are ε_*q=ε_*(εδ)=u_*(εδ)=0, v_*r=0, b_*e=v_*e=0, and pE=0.
They are identities of the already defined bimodule.

## 5. Arbitrary split summands and the exact frontier

The result survives adding any split summands to the input. For a
summand L_X=(X --1→X→0), the component of f on X factors through
the input inflation. Remove it by the shear reduction of Section 2;
it then contributes only a split summand to the good-square sequence.
For R_Y=(0→Y --1→Y), the input extension is zero on that last Y
summand. Choose the output with the same R_Y summand and take g to be
the identity on Y. The remaining square is the previously proved one.
Restoring the removed component of f uses the same shear. The construction
also covers a wholly split input.

Thus, for every prime and every multiplicity, good base change holds
whenever the nonzero elementary normal form of the input uses at most
one of the five types. A failure of the equivalent (ET4-2) test, if one
exists, must involve at least two distinct nonzero types. By the verified
duality the corresponding isotypic pullback tests hold as well.

This is not a proof of (ET4). A general f can mix first objects belonging
to different elementary types. Their stabilizer groups are smaller than
the full source automorphism groups used in Section 4, so that reduction
does not justify separating the mixed input. Nor may good-square pasting
be assumed here as though (ET4) had already been established.

## Canonical implications

The remaining axiom test is now the interaction between distinct
elementary types, not arbitrarily large isotypic matrices or the map
p id_M by itself. The candidate's extriangulated status and its realization
in an arbitrary triangulated category remain open. No algebra software
computation or data output was used. The newly fetched literature artifact
is local under `references/items/arxiv/2112.06445v1/`.
