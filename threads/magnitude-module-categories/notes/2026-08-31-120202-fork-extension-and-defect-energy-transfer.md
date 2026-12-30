# Fork extension and two-branch defect-energy transfer

Date: 2026-08-31T12:02:02+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note strengthens Claims 75--76 at a nonlocal mixed three-mesh.  The two
complementary bridges are the coordinate pushouts of one exact sequence with
decomposable kernel, and the farther quotient splits the pullback of that
sequence.  In the Auslander functor category, the defect jump across the
nonlocal factor-order cover contains both escape defects as disjoint quotient
summands, together with one simple top and the previously isolated
intersection excess.

Everything below is cover-free and `proved/agent`.  The result does not prove
the factor-depth transfer lemma `(DT)`: functor-defect length is a different
rank and can jump by more than one at the branching cover.  It does supply a
new possible global route, because one intrinsic jump pays simultaneously for
both escape ladders.

Throughout, `H_Z=Hom(-,Z)` on the finite module category.

## 1. The complementary bridges form one fork extension

Use Claim 75's notation:

```text
0 -> A --(a_j,a_i,a_k)^T-> B_j direct_sum B_i direct_sum B_k
     --(b_j,b_i,b_k)-> X -> 0,
```

where `b_j` is monic, `q:X->C=coker(b_j)`, and

```text
h_i=q b_i,                         h_k=q b_k.
```

For a nonlocal farther occurrence `q':X'->C`, Claims 75--76 give that
`a_i,a_k,h_i,h_k` are epic and

```text
0 -> A --(a_i,a_k)^T-> B_i direct_sum B_k
     --(h_i,h_k)-> C -> 0                            (1)
```

is exact.  Put

```text
K_i=ker(a_i),                         K_k=ker(a_k).
```

Since the first map in `(1)` is monic, `K_i intersection K_k=0` inside `A`.
The mesh relation gives a common epimorphism

```text
theta=h_i a_i=-h_k a_k:A->C.                         (2)
```

The kernel of `theta` is exactly `K_i direct_sum K_k`.  Indeed,
`ker(h_i)` is the image of `K_k` under `a_i`, so the inverse image of
`ker(h_i)` under `a_i` is `K_i+K_k`; the sum is direct by the preceding
intersection calculation.  Thus there is a nonsplit exact fork sequence

```text
0 -> K_i direct_sum K_k -> A --theta-> C -> 0.        (3)
```

Pushing `(3)` out along the two coordinate projections gives exactly the
two complementary bridge sequences:

```text
0 -> K_k -> B_i --h_i-> C -> 0,
0 -> K_i -> B_k --h_k-> C -> 0.                       (4)
```

Claim 75 gives factorizations

```text
q'=h_i r_i=h_k r_k.
```

The pair `(r_i,-r_k):X'->B_i direct_sum B_k` lies in the kernel of
`(h_i,h_k)`.  Exactness of `(1)` therefore gives a map `t:X'->A` with

```text
a_i t=r_i,                 a_k t=-r_k,                 theta t=q'. (5)
```

Equivalently, pulling `(3)` back along `q'` gives a split extension.  This
packages the two bridge factorizations into one exact object rather than two
unrelated cuts.

## 2. Exact defect-energy identity

Retain Claim 76's functor notation

```text
W=Im H_q,               W'=Im H_(q'),
R=rad W=H_i+H_k,        I=H_i intersection H_k,
L_i=Coker H_(a_i),      L_k=Coker H_(a_k).             (6)
```

Claim 75 gives `W'` contained in `I`, and Claim 76 gives

```text
0 -> I/W' -> R/W' -> L_i direct_sum L_k -> 0.          (7)
```

The projective cover `H_X->W` identifies `W/R` with the simple functor
`S_X`.  Hence

```text
0 -> R/W' -> W/W' -> S_X -> 0.                         (8)
```

For any quotient occurrence `v:Y->C`, write

```text
D(v)=length(H_C/Im H_v),
```

and for an epic occurrence `a` write

```text
D(a)=length(Coker H_a).
```

Since `W'` is contained in `W`, there is also an exact sequence

```text
0 -> W/W' -> H_C/W' -> H_C/W -> 0.                    (9)
```

Taking composition lengths in `(7)`--`(9)` yields the exact identity

```text
D(q')-D(q)
  =1+D(a_i)+D(a_k)+length(I/W').                       (10)
```

In particular,

```text
D(q')-D(q) > D(a_i)+D(a_k),                            (11)
```

and each escape defect is strictly shorter than the departing farther
defect.  The dual identity holds for a nonlocal fixed-kernel cover.

This is not the refuted one-bridge waist-cut balance.  Formula `(10)` keeps
both branches, and the nonnegative intersection excess is explicit rather
than discarded.

## 3. Consequences and remaining gap

If the escape-to-anchor intervals are clean two-middle strips, Claim 76
identifies

```text
D(a_i)=e_i+1,                    D(a_k)=e_k+1,
```

where `e_i,e_k` are their factor depths.  Formula `(10)` then shows that the
large jump at a nonlocal cokernel cover contains the entire two escape
ladders as disjoint subquotients.  It still gives no upper bound on
`min(e_i,e_k)` in terms of the number of earlier cokernel occurrences,
because `D(q')-D(q)` can itself be large.  Thus `(DT)` remains open.

The new global alternative is to use defect intervals rather than a
pointwise depth rank.  Successive covers in one fixed-charge order give
disjoint intervals in its defect filtration, while `(7)` embeds the two
opposite-colour escape defects into the interval of every branching cover.
To prove Claim 71 by this route one must show that reuse of an escape interval
at a three-mesh is bounded exactly by the local reserve `q_X-p_X-1`, so that
the interval allocations survive after summing over a deficient closed
network.  This capacity statement is not proved here.

## Canonical implications

- Add the fork sequence `(3)` and defect-energy identity `(10)` as a reusable
  claim.
- Keep `(DT)` open, but treat defect-interval allocation as a second active
  route to the boundary-leaf inequality.
- Do not replace `(10)` by a one-branch length comparison or suppress the
  intersection excess.
