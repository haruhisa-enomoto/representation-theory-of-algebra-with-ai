# Durable claims: weak Gorenstein symmetry counterexample

### 1. An ultimately closed coresolution of the regular module gives an Ext window and right weak Gorensteinness

Status: proved/agent

Statement: Let `A` be an Artin algebra whose minimal injective coresolution
of the left regular module `_AA` is ultimately closed at stage `n`.  Then
for every finitely generated left module `M`,

```text
Ext_A^i(M,A)=0 for 1<=i<=n  =>  Ext_A^i(M,A)=0 for all i>=1.
```

Consequently the `℧`-quiver of left `A`-modules has no component of type
`ℕ`, and `A` is right weakly Gorenstein.

Evidence:
- [`2026-09-02-083040-finite-certificate-and-triangular-criteria.md`](notes/2026-09-02-083040-finite-certificate-and-triangular-criteria.md) (section 1)

Dependencies: Ringel--Zhang arXiv:1808.01809v4, Theorem in 1.5 (items (1), (2''), (3), (5)) and Remark 3

### 2. Finite witness certificate

Status: proved/agent

Statement: In the situation of claim 1, suppose a finitely generated left
`A`-module `M` satisfies `Ext_A^i(M,A)=0` for `1<=i<=n` and is not
torsionless.  Then `M` is semi-Gorenstein-projective and not
Gorenstein-projective, `A` is not left weakly Gorenstein, and `A` refutes
`WGSC_all`.

Evidence:
- [`2026-09-02-083040-finite-certificate-and-triangular-criteria.md`](notes/2026-09-02-083040-finite-certificate-and-triangular-criteria.md) (section 2)

Dependencies: 1

### 3. Exact one-point-coextension criteria

Status: proved/agent

Statement: Let `A=[[k,N],[0,C]]`, with `C` finite-dimensional over `k`,
`N` a finite-dimensional right `C`-module, `U=DN`, and
`F(W)=(N tensor_C W,W,id)`. Then the semi-Gorenstein-projective left
`A`-modules are exactly `F(W) direct-sum (Ae_1)^c` with
`Ext_C^{>0}(W,C)=Ext_C^{>0}(W,U)=0`.
For semi-Gorenstein-projective `W'` without projective summands,
`F(Omega W')` is semi-Gorenstein-projective iff
`Ext_C^{>=2}(W',U)=0`, and is torsionless iff `Ext_C^1(W',U)=0`.

Let `g:DN tensor_k N -> DC` be evaluation, choose a projective cover
`Q -> coker g` and a lift `q:Q -> DC`, and set `K=ker(g,q)`.
As right `A`-modules,
`Omega_A^(j+1) D(_A A)=(0,Omega_C^j(N direct-sum K),0)` for every `j>=0`.
Thus ultimate closure of the projective resolutions of `N` and `K`
implies ultimate closure of the injective coresolution of `_A A`.

Evidence:
- [`2026-09-05-101047-coextension-criteria-audit.md`](notes/2026-09-05-101047-coextension-criteria-audit.md)

Dependencies: none

### 4. Ultimately closed attachments preserve weak Gorensteinness on each side

Status: proved/agent

Statement: Let `C` be a finite-dimensional algebra over any field and
let `N` be a finite-dimensional right `C`-module with an ultimately
closed projective resolution. For `A=[[k,N],[0,C]]`,

```
C left weakly Gorenstein  => A left weakly Gorenstein;
C right weakly Gorenstein => A right weakly Gorenstein.
```

In particular, a finite iteration of such attachments starting from an
algebra weakly Gorenstein on both sides remains weakly Gorenstein on both
sides.

Evidence:
- [`2026-09-05-101746-ultimately-closed-attachment-obstruction.md`](notes/2026-09-05-101746-ultimately-closed-attachment-obstruction.md)

Dependencies: 3

### 5. A socle certificate for the right side and a growth constraint on witnesses

Status: proved/agent

Statement: Let `C` be a finite-dimensional split local `k`-algebra,
`N` a nonzero finite-dimensional right `C`-module, and
`s=dim_k soc(N)>u=dim_k(N/soc(N))`. For `A=[[k,N],[0,C]]`, every
semi-Gorenstein-projective right `A`-module is projective. The algebra
`A` fails left weak Gorensteinness iff there is a nonprojective left
`C`-module `W` with `Ext_C^{>0}(W,C)=Tor_{>0}^C(N,W)=0`.
For `u>0`, every such `W` satisfies
`beta_(i+1)(W)>=(s/u) beta_i(W)` for all `i>=1`.
If `NJ^2=0` and `soc(N)=NJ`, these are equalities and `s/u` is an
integer at least two. If `u=0`, no such `W` exists.

If all semi-Gorenstein-projective left `C`-modules have bounded Betti
numbers, `A` is semi-Gorenstein-projective-free on both sides.
This applies, in particular, to every non-self-injective split local
`C` with `J^3=0`.

Evidence:
- [`2026-09-05-102928-socle-test-and-betti-obstruction.md`](notes/2026-09-05-102928-socle-test-and-betti-obstruction.md)

Dependencies: 3; Ringel--Zhang arXiv:1912.02081v6, Theorem 1.4(1), for the short-local specialization

### 6. Tate-Ext characterization over commutative self-injective cores

Status: proved/agent

Statement: Let `C` be a finite-dimensional commutative self-injective
`k`-algebra, `N` a finite-dimensional `C`-module, and `A=[[k,N],[0,C]]`.
For a finite `C`-module `V`, define `P_C(V)` by: every finite `C`-module
`Z` with `Ext_C^{>0}(Z,V)=0` has `TateExt_C^i(Z,V)=0` for every integer
`i`. Then `A` is left weakly Gorenstein iff `P_C(DN)`, and right weakly
Gorenstein iff `P_C(N)`. In particular, if `DN` is isomorphic to `N`,
then `A` satisfies weak Gorenstein symmetry.

Evidence:
- [`2026-09-05-103434-self-dual-attachments-and-ext-asymmetry.md`](notes/2026-09-05-103434-self-dual-attachments-and-ext-asymmetry.md)

Dependencies: 3

### 7. Arbitrary one-point attachments to Ringel--Zhang cores satisfy weak Gorenstein symmetry

Status: proved/agent

Statement: Let `k` be any field, let `q in k` have infinite multiplicative
order, and put
`C=k<x,y,z>/(x^2,y^2,z^2,yz,xy+q yx,xz-zx,zy-zx)`.
For every finite-dimensional right `C`-module `N`, the algebra
`A=[[k,N],[0,C]]` satisfies exactly one of these alternatives: all
semi-Gorenstein-projective modules on both sides are projective; or `A`
is neither left nor right weakly Gorenstein. In particular, `A` satisfies
weak Gorenstein symmetry, without restrictions on the resolution of `N`.

For `d=dim_k N>0` and `t>=1`, let `rho_t` be the generic rank on `N^t`
of right multiplication by `x I_t+y B+z T`, where `B,T` are independent
generic `t` by `t` scalar matrices. Then `2 rho_t<=dt` for every `t`.
The second alternative holds iff equality occurs for some `t`.

Evidence:
- [`2026-09-05-111349-arbitrary-ringel-zhang-attachments.md`](notes/2026-09-05-111349-arbitrary-ringel-zhang-attachments.md)

Dependencies: 3; Ringel--Zhang arXiv:1912.02081v6, Theorem 1.4(1)

### 8. Zero-product two-way gluing reduces to one combined attachment

Status: proved/agent

Statement: Let `C` be a nonsemisimple finite-dimensional split local
`k`-algebra, `U` a nonzero finite-dimensional left `C`-module, `V` a
nonzero finite-dimensional right `C`-module, and `D=Hom_k(-,k)`.
Put `A=[[C,U],[V,k]]`, with both connecting multiplication maps zero,
and `B=[[k,V direct-sum DU],[0,C]]`. On each side separately, `A` is
weakly Gorenstein iff `B` is, and all semi-Gorenstein-projective
`A`-modules are projective iff the same holds for `B`.
If either bridge is semisimple, this projectivity conclusion holds
on both sides. For `C=Lambda(q)` as in claim 7, `A` is either
semi-Gorenstein-projective-free on both sides or neither left nor
right weakly Gorenstein.

Evidence:
- [`2026-09-25-142337-two-way-gluing-obstructions.md`](notes/2026-09-25-142337-two-way-gluing-obstructions.md) (section 1)
- [`2026-09-25-143234-zero-product-gluing-reduction.md`](notes/2026-09-25-143234-zero-product-gluing-reduction.md)

Dependencies: 3; 7 for the Ringel--Zhang specialization

### 9. An eleven-dimensional two-way Ringel--Zhang construction fails on both sides

Status: proved/agent

Statement: Over any field `k`, let `q` have infinite multiplicative order.
Take loops `x,y` at a vertex `e`, arrows `a:e->f`, `b:f->e`, and
relations `x^2=y^2=0`, `xy+q yx=0`, `ya=0`, `by=bx`,
`xab=abx`, and `ba=0`, with path products in traversal order.
The resulting algebra has dimension eleven and is neither left nor
right weakly Gorenstein.

Evidence:
- [`2026-09-25-142337-two-way-gluing-obstructions.md`](notes/2026-09-25-142337-two-way-gluing-obstructions.md) (section 2)

Dependencies: none

### 10. Unequal semisimple bridges give a weighted one-sided certificate

Status: proved/agent

Statement: Let `C` be finite-dimensional and split basic over `k`, with
radical `J` and primitive idempotents `e_j`. Let `U,V` be semisimple
left and right `C`-modules with `r_j=dim e_j U>=1`, `s_j=dim V e_j>=1`.
Form `A=[[C,U],[V,k]]` with `VU=0` and a `C`-bimodule pairing
`mu:U tensor_k V -> {c in J:Jc=cJ=0}` for `UV`. If `s_j>r_j` for
every `j`, all semi-Gorenstein-projective right `A`-modules, and all
Gorenstein-projective modules on both sides, are projective. The opposite
certificate holds when every `r_j>s_j`.
If `mu` is injective, a nonprojective semi-Gorenstein-projective left
`A`-module requires such a module `W` over `C/im(mu)` with Betti vectors
`r dot beta_(i+2)(W)=s dot beta_i(W)` for every `i>=0`.

For a local core, if `s/r` is not a positive integer all left
semi-Gorenstein-projective modules are projective; the right conclusion
holds if `r/s` is not a positive integer. If `s/r=m>=2` is an integer,
a nonprojective left semi-Gorenstein-projective module forces `mu`
injective and the quotient recurrence `beta_(i+2)=m beta_i`.

Evidence:
- [`2026-09-25-145951-unequal-semisimple-bridges.md`](notes/2026-09-25-145951-unequal-semisimple-bridges.md) (sections 1--4)
- [`2026-09-25-151150-weighted-bridge-certificate.md`](notes/2026-09-25-151150-weighted-bridge-certificate.md)

Dependencies: none

### 11. All semisimple-bridge gluings over Ringel--Zhang cores are semi-Gorenstein-projective-free

Status: proved/agent

Statement: Let `C=Lambda(q)` be the algebra in claim 7, now allowing
every `q!=0`. For every `r,s>=1` and every connecting pairing
`mu:k^r tensor_k k^s -> J(C)^2`, the algebra
`A=[[C,k^r],[k^s,k]]` with semisimple bridge actions, product `UV=mu`,
and product `VU=0` has only projective semi-Gorenstein-projective
modules on both sides.

Evidence:
- [`2026-09-25-145951-unequal-semisimple-bridges.md`](notes/2026-09-25-145951-unequal-semisimple-bridges.md) (section 5)

Dependencies: 10

### 12. A twenty-nine-dimensional rational counterexample to weak Gorenstein symmetry

Status: proved/agent

Statement: Let `R` be the fourteen-dimensional commutative Frobenius
algebra of Jorgensen--Sega, arXiv:math/0510644v1, with parameter 2 over
`Q`, and let `N=coker [[v,2x],[y,z]]` in column convention. Then
`A=[[Q,N],[0,R]]` has dimension 29 and every finite
semi-Gorenstein-projective right `A`-module is projective. All finite
Gorenstein-projective modules on either side are projective. For
`W=R/(t,u,v-x,y-x,z-x)`, the four-dimensional left module
`Ae_old tensor_R W` is semi-Gorenstein-projective and is not
Gorenstein-projective. Thus `A` is right weakly Gorenstein but not
left weakly Gorenstein, refuting `WGSC_all` and answering both
CM-finite/CM-free questions in Ringel--Zhang 9.2 negatively.
Both regular injective dimensions are infinite. The little finitistic
dimensions are 1 on the left and 0 on the right; strong Nakayama and
Wakamatsu tilting hold on both sides.

Evidence:
- [`2026-09-25-154736-jorgensen-sega-twenty-nine-dimensional-counterexample.md`](notes/2026-09-25-154736-jorgensen-sega-twenty-nine-dimensional-counterexample.md)
- [Finite verification and regeneration record](../../results/weak-gorenstein-symmetry-counterexample/js29.md)
- [Further consequences and their scope](notes/2026-09-25-160727-consequences-of-the-rational-counterexample.md)
- [External presentation comparison](../homological-implications/notes/2026-10-23-075749-october-literature-comparisons-and-citation-updates.md#weak-gorenstein-symmetry-and-an-explicit-presentation-match): Tang, [hexagon:2610.00436v1](https://hexagonmath.org/2610.00436v1), gives the opposite algebra at k=Q, α=2. Its broader field scope and gendo-symmetric extension are reported only; this is not a new proof audit.

Dependencies: Jorgensen--Sega's stated core and Frobenius property;
homological-implications:2 for the Wakamatsu-tilting consequence

### 13. Ext-test attachments turn Tor vanishing into weak Gorenstein asymmetry

Status: proved/agent

Statement: Let `R` be a finite-dimensional self-injective `k`-algebra
and `N` a finite right `R`-module such that eventual vanishing of
`Ext_(R^op)^i(Z,N)` forces every finite right `Z` to be projective.
If a nonprojective finite left module `W` satisfies
`Tor_i^R(N,W)=0` for all `i>0`, then `A=[[k,N],[0,R]]` has only
projective semi-Gorenstein-projective right modules, is CM-free on
both sides, and has the nonprojective semi-Gorenstein-projective left
module `Ae_2 tensor_R W`. Thus it refutes weak Gorenstein symmetry.
The hypotheses persist on replacing `N` by `(Omega_R^t N)^r direct-sum P`
for `t>=0`, `r>=1` and finite projective right `P`.

For `R,N,W` from claim 12, `[[Q,N^r],[0,R]]`, `r>=1`, are connected,
pairwise non-Morita-equivalent split basic counterexamples of dimension
`15+14r`, with left witnesses of dimension `2+2r`.

Evidence:
- [Construction theorem, growth criterion and discovery account](notes/2026-09-25-161707-construction-method-and-ext-test-attachments.md)

Dependencies: 12 for the rational family only
