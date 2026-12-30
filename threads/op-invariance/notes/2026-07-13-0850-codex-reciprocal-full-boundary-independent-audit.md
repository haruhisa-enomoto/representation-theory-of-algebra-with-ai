Date: 2026-07-13 08:50 JST
Agent: codex
Type: proof

# Independent audit of the A5 reciprocal classification and symmetric boundary kernel

## 0. Verdict

I independently audited
`2026-07-13-0847-codex-a5-reciprocal-full-boundary.md` against the exact
translation incidence, A5 wall inequalities, literal factor ladders, and the
normalized sigma-completion lemmas.  The result passes.

In the reciprocal topology

```text
a -> u -> b -> d,              tau(b)=a,       tau(d)=u,
pred(b)={u} disjoint_union X,
pred(d)={b} disjoint_union Y,                              (0.1)
```

the following conclusions are sound.

1. The connector row `u in P, b in I` is A5-impossible.
2. The only A5 row is `u notin P, b notin I`; exactness then forces
   `X subset I`, `Y subset P`, and full coverage forces `a in P`, `d in I`.
3. A5 makes each exclusive fan uniform.  Up to reversal, `X` is a nonempty
   PI fan and `Y` is one P-only arm.
4. Before imposing A5, the entire minimally wall-completed boundary with
   arbitrary PI/I-only arms on the first side and PI/P-only arms on the
   second has the symmetric-kernel polynomial claimed in the 08:47 note.
5. Its arbitrary singleton completion satisfies the hypotheses of the
   globally normalized full-string lemma; no illicit local tail multiplier
   is used.

The formula is graded by deleted-set size.  Comparisons with the standard
ladder engine must reverse the coefficient list because that engine returns
kept size.  After this convention correction all independent controls agree.

## 1. Connector-status classification

Let `f>0` satisfy the mesh equalities and strict projective/injective wall
inequalities.  If `u` is nonprojective, a nonprojective `y in Y` would add
`tau(y)` to the existing predecessor `a` in the mesh ending at `u`, giving a
third branching mesh.  Hence `Y subset P`.  Dually,

```text
b noninjective  =>  X subset I.                           (1.1)
```

The two mixed rows die immediately.  If `u in P` and `b` is noninjective,
then `X subset I`, while

```text
sum_X f=f(a)+f(b)-f(u)<f(b)                               (1.2)
```

because the projective wall inequality at `u` contains `a`.  But every
injective arm `x->b` has `f(x)>f(b)`, contradiction.  The row
`u` nonprojective, `b in I` is dual.

It remains to audit the wall-wall row.  Assume `u in P,b in I`.  Equation
`(1.2)` shows that no member of `X` can be injective, and the dual branch
equation shows that no member of `Y` can be projective.  For `x in X`, put

```text
s_x=tau^(-1)x,                    f(x)+f(s_x)=f(b).       (1.3)
```

The injective wall inequality at `b` contains `d` and all the distinct
`s_x`.  If `n=|X|`, then

```text
f(b)>f(d)+sum_X f(s_x)
     =f(d)+(n-1)f(b)-f(a)+f(u).                           (1.4)
```

Since `f(u)>f(a)`, this forces `n=1` and then

```text
f(a)+f(b)>f(u)+f(d).                                     (1.5)
```

The literal dual wall inequality at `u` forces `|Y|=1` and the opposite
strict inequality.  This contradiction proves that the wall-wall connector
is impossible.

Thus `u,b` are both nonwall.  Statement `(1.1)` gives `X subset I,Y subset
P`.  Write `p=tau(u)`.  The singleton mesh at `u` gives

```text
f(p)+f(u)=f(a),                   f(p)<f(a).              (1.6)
```

If `a` were nonprojective, its nonbranching mesh would contain `p` and hence
would give `f(tau a)+f(a)=f(p)`, contradicting `(1.6)`.  Thus `a in P`;
dually `d in I`.  This rederives all four central statuses independently.

## 2. Uniform exclusive fans and the unique one-sided arm

Put

```text
A=f(a), U=f(u), B=f(b), D=f(d),
p=A-U>0,                         s=D-B>0.                 (2.1)
```

The branch sums are

```text
sum_X f=p+B,                         sum_Y f=U+s.          (2.2)
```

An arm of `X` is injective.  A PI arm is larger than both `A` and `B`; an
I-only arm lies strictly between `B` and `A`.  If both types occurred, their
sum would exceed `A+B=p+U+B>p+B`, contradicting `(2.2)`.  Thus `X` is pure.

If all `v` arms are I-only, the projective wall inequality at `a` contains
`p` and their translates.  Using `(2.2)` it becomes

```text
A>p+sum_X(A-f(x))=vA-B,                                  (2.3)
```

so `B>(v-1)A`.  Since every such arm also gives `A>B`, one has `v=1`.
If instead `X` is a nonempty PI fan, `(2.2)` gives `B>U`.

The dual alternatives for `Y` are a nonempty PI fan, which forces `U>B`, or
one P-only arm.  Therefore a PI fan on one side forces the unique one-sided
arm on the other.  If both sides were their unique one-sided arms, their two
mesh values would give simultaneously `B<U` and `U<B`.  This proves exactly
the A5 specialization in the audited note.

## 3. Independent reconstruction of the transfer formula

Use the wall-completed nonwall connector

```text
p -> a -> u -> b -> d -> s,
tau(u)=p, tau(b)=a, tau(d)=u, tau(s)=b.                   (3.1)
```

Let the first fan have `c` PI and `v` I-only arms, and the second `d` PI and
`w` P-only arms.  Put `r=1+t` and

```text
B(c,v)=r^(c+v)
       +tr{r^v(r^(c+v)-1)-v t^2 r^(v-1)},

S(c,v)=r^(c+v)+t r^v{1+r(r^(c+v)-1)}.                    (3.2)
```

I reconstructed the Boolean split used in the 08:47 proof.  After factoring
the free projective root `p` and the `v` projective tails, let `sigma,xi` be
the selections of `a,u`, let `k` count selected I-only arms, and let `C`
mean that a PI arm is active.  Then

```text
H_0=C or [sigma and k>=2],
H_1=C or [sigma and xi+k>=2].                             (3.3)
```

The endpoint `b` is eligible exactly when `H_1`; its residual flux into the
second fan is one exactly when `b` is selected and `H_0` holds.  The complete
second fan is `B(d,w)` at flux zero and `S(d,w)` at flux one.

Before selecting `b`, the total first-state weight and the `H_0`-active
weight are

```text
A_0=r^c+t r^(c+v+1),
E=(r^c-1)(1+t r^(v+1))+tr(r^v-1-vt).                     (3.4)
```

The sole row `H_1=1,H_0=0` has one selected I-only arm and selected `a,u`,
of weight `v t^3`; selecting `b` adds one more `t`.  Hence

```text
F=r^(v+1){(A_0+v t^4)B(d,w)+tE S(d,w)}.                  (3.5)
```

Direct polynomial collection with only `r=1+t` gives the two identities

```text
r^(v+1)(A_0+v t^4)=-tr B(c,v)+r^2 S(c,v),
r^(v+1)tE=             r^2 B(c,v)-r S(c,v).              (3.6)
```

Substitution in `(3.5)` yields

```text
F(c,v;d,w)
 =[B(c,v),S(c,v)]
   [ -tr   r^2 ] [B(d,w)]
   [  r^2  -r  ] [S(d,w)].                               (3.7)
```

The kernel is symmetric, so reversal
`(c,v;d,w)<->(d,w;c,v)` leaves `(3.7)` unchanged.  This is a symbolic proof;
the entries in `(3.6)` were also independently expanded with `r=1+t` while
treating `r^c,r^v,c,v` as formal parameters.

As hostile diagnostics only, I compared `(3.7)` with the repository's
positive-part factor-ladder engine on the mixed packets

```text
(c,v;d,w)=(1,1;1,1), (0,2;2,0), (2,0;0,2),              (3.8)
```

as well as both minimal A5 orientations.  In every case Q and S agreed, and
the reversed kept-size list was exactly the deleted-size polynomial `(3.7)`.
This check is not proof input.

The multivariate PI extension is also valid: the derivation uses PI arms
only through the empty/nonempty product, so `r^c` may be replaced by the
formal activation product `prod(1+z_gamma)`.

## 4. Sigma completion

The wall-completed central Q roots are

```text
p,a; the v nominal projective tails; the c+d PI arms;
the w P-only arms,                                        (4.1)
```

and the S list is the exact reverse with `d,s`, the I-only arms, and the
nominal P-only successors.  Both counts are

```text
W=2+c+v+d+w.                                             (4.2)
```

The first-state calculation factors every promoted Q occurrence in `(4.1)`
as a literal free coordinate `r^(v+1)`; reversal gives the same statement
for the promoted S occurrences.  Since `a` is genuinely projective and `d`
genuinely injective, an external sigma orbit beyond one of these promoted
occurrences cannot re-enter a nonlinear fan.  All later meshes are
singletons.

Therefore the hypotheses of
`2026-07-13-1205-codex-two-branch-sigma-endpoint-normalization.md`, with
`2026-07-13-1220-codex-sigma-endpoint-normalization-scope-correction.md`,
are satisfied coefficientwise.  Peeling a promoted coordinate divides the
central tensor by `r` and lowers its wall count by one; the normalized tensor
is unchanged.  Complete external root degrees pair under sigma, and the
remaining degree-zero roots balance by `|P|=|I|`.  This confirms arbitrary
finite singleton completion without assuming that a nominal tail is already
an old wall and without replacing it by a local polynomial multiplier.

## 5. Scope

The audit proves the reciprocal result in the finite acyclic exact
multiplicity-free, full-coverage, exactly-two-branch, CBHR, A5 scope stated in
the 08:47 note.  It does not extend the result to transitive-triangle
superpositions, three branching meshes, cyclic or valued translation
quivers, or general OP.

## Proposed ledger changes

None.  This note independently verifies the 08:47 reciprocal theorem; no
ledger edit is authorized.
