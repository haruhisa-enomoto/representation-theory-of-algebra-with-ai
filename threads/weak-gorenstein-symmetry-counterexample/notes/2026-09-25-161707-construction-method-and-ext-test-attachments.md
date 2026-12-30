# Construction method: Ext-test attachments and Tor witnesses

Date: 2026-09-25T16:17:07+09:00
Agent: /root (Codex)
Status: proved/agent; not independently audited or owner-checked

All modules are finite-dimensional over the ground field. This note extracts
the general construction from the
[29-dimensional example](2026-09-25-154736-jorgensen-sega-twenty-nine-dimensional-counterexample.md),
proves operations that produce further examples, and explains the documented
discovery route. No new finite computation is needed.

## 1. A general construction theorem

Let `R` be a finite-dimensional self-injective algebra over a field `k`,
and let `N` be a finite right `R`-module. Assume:

1. For every finite right module `Z`, eventual vanishing of
   `Ext_(R^op)^i(Z,N)` forces `Z` to be projective.
2. There is a nonprojective finite left module `W` with
   `Tor_i^R(N,W)=0` for every `i>0`.

Form `A=[[k,N],[0,R]]`, with diagonal idempotents `e_1,e_2` in that order.
Then every semi-Gorenstein-projective right `A`-module is projective,
all Gorenstein-projective modules on either side are projective, and

```text
X=Ae_2 tensor_R W=(N tensor_R W,W,id)
```

is a nonprojective semi-Gorenstein-projective left module. Consequently
`A` is right weakly Gorenstein and not left weakly Gorenstein. It is
also a CM-free counterexample to both versions of Ringel--Zhang 9.2.

**Proof.** A projective cover of a right module `Y` is an isomorphism
at the new vertex, so its kernel is `(0,Z)` for some right `R`-module.
For `i>0`, resolutions by sums of `(0,R)=e_2A` give

```text
Ext_(A^op)^i((0,Z),e_1A) = Ext_(R^op)^i(Z,N).
```

If `Y` is semi-Gorenstein-projective, dimension shifting and hypothesis 1
make `Z` projective. Thus the projective-cover kernel is projective,
and its sequence splits because `Ext_(A^op)^1(Y,A)=0`. Hence `Y` is
projective. Regular duality and reflexivity of finite Gorenstein-projective
modules then give projectivity of left Gorenstein-projective modules too.

For the left witness, hypothesis 2 makes induction of an `R`-projective
resolution of `W` an `A`-projective resolution of `X`. Adjunction gives
positive regular Ext into `Ae_2` equal to `Ext_R^{>0}(W,R)=0`, since
`R` is self-injective. Hom into `Ae_1` is zero termwise. Therefore
`Ext_A^{>0}(X,A)=0`. Restriction to the old vertex takes left projectives
to `R`-projectives, whereas it takes `X` to the nonprojective module `W`.
So `X` is nonprojective, and hence not Gorenstein-projective. This proves
the theorem.

For a commutative core, let `D=Hom_k(-,k)`. Hypothesis 2 is equivalent
to `Ext_R^{>0}(W,DN)=0`. Thus the construction uses different vanishing
behavior for the second arguments `N` and `DN`: `N` detects all
nonprojective modules eventually, while `DN` misses the chosen `W` in
every positive degree. Non-self-duality alone does not guarantee this.

## 2. Operations preserving the construction

If `N,W` satisfy the two hypotheses, then so do

```text
N'=(Omega_R^t N)^r direct-sum P,    W,
```

for `t>=0`, `r>=1`, and any finite projective right `R`-module `P`.
Here `Omega_R` is the right-module syzygy, taken using a projective cover.

Indeed finite projectives are injective over self-injective `R`, so
dimension shifting in the second Ext argument gives

```text
Ext_(R^op)^(i+t)(Z,Omega_R^t N) = Ext_(R^op)^i(Z,N),   i>=1.
```

Thus every positive syzygy of `N` has the same eventual Ext-test property.
Dimension shifting in Tor gives
`Tor_i^R(Omega_R^t N,W)=Tor_(i+t)^R(N,W)=0` for `i>0`.
Finite direct sums and projective summands preserve both conditions.

In particular, for the rational pair `R,N` in claim 12, the algebras

```text
A_r = [[Q,N^r],[0,R]],     r>=1,
```

are counterexamples with

```text
dim_Q A_r = 15+14r,
dim_Q(A_r e_2 tensor_R W) = 2+2r.
```

They are connected: the two local diagonal corners are joined by the
nonzero bimodule `N^r`. They are split basic, with semisimple quotient
`Q x Q`. Their different dimensions therefore make them pairwise
non-Morita-equivalent over `Q`. Thus this gives an actual infinite family,
beginning in dimensions 29, 43, and 57, without adjoining disconnected
factors or merely taking matrix algebras.

Positive syzygies give a further explicit family over the same core.
With `B(c)=[[v,y],[cx,z]]`, the resolution in the counterexample proof
identifies

```text
Omega_R^t N = coker B(2^(t+1))^T,    t>=0.
```

Each has dimension 14 and tensor product with `W` of dimension two.
Thus every corresponding triangular algebra again has dimension 29
and a four-dimensional left witness. No pairwise isomorphism or Morita
classification of these syzygy-shifted examples is asserted here.

## 3. A growth criterion supplying the universal Ext test

The difficult hypothesis in section 1 concerns all modules `Z`. The
successful example verifies it by incompatible bounds on Betti numbers.
The following form of that argument can be reused.

Let `R` be commutative, local, and Frobenius over `k`, with residue field
`k` and maximal ideal `m`. Suppose `m^3N=0` and the radical-layer
dimensions of `N` are `(a,b,a)`, with `a>0` and `b>2a`. Suppose there
are exact sequences

```text
0 -> L -> DN -> k -> 0,
0 -> K -> R^s -> L -> 0,
0 -> U -> K -> k -> 0,
```

where `U` has a free resolution whose ranks are bounded by a constant `c`.
Then `N` has the eventual Ext-test property of section 1.

**Proof.** If `Ext_R^i(Z,N)=0` eventually, duality gives eventual
vanishing of `Tor_i^R(Z,DN)`. Write `beta_i` for the ranks in a minimal
free resolution of `Z`. The first two exact sequences identify, in
sufficiently large degrees, `Tor_i(Z,K)` with `Tor_(i+2)(Z,k)`.
The third sequence then gives

```text
beta_(i+2) <= beta_i + dim_k Tor_i(Z,U)
           <= beta_i + c dim_k Z.
```

Both parity subsequences are therefore bounded above by linear functions.

On the other hand, a differential
`delta_i:N^(beta_(i-1)) -> N^(beta_i)` in `Hom_R(P_Z,N)` has entries in
`m`. Its restriction to the radical has image in `(m^2N)^(beta_i)`.
It follows that `rank delta_i <= a beta_(i-1)+a beta_i`.
Eventual exactness of this Hom complex yields

```text
b beta_i <= a beta_(i-1) + a beta_(i+1).
```

If `Z` had infinite projective dimension, every `beta_i` would be at
least one. Consequently

```text
beta_(i+1)-2 beta_i+beta_(i-1) >= (b/a-2) beta_i >= b/a-2 > 0.
```

Summing twice gives a quadratic lower bound, contradicting the linear
upper bound. Thus `Z` has finite projective dimension and is projective
over self-injective `R`.

In the rational example the layers are `(2,10,2)`, `s=c=2`, and

```text
DN=ker B(2),  L=im B(1),  K=ker B(1),  U=im B(1/2).
```

The single rank drop from 14 to 13 at parameter 1 gives the two simple
quotients in the displayed exact sequences. The matrices at parameters
`1/2,1/4,1/8,...` give the bounded resolution of `U`. This explains why
both the rank defect and the radical layers matter to the construction.

## 4. The documented route to the example

The early objective was to certify weak Gorensteinness for all modules
on one side and retain one explicit witness on the other. The
[two-way gluing calculations](2026-09-25-142337-two-way-gluing-obstructions.md)
and [unequal-bridge criteria](2026-09-25-145951-unequal-semisimple-bridges.md)
often either killed the witnesses on both sides or preserved defects on
both sides. They also made Betti-number recurrences a useful diagnostic.

Jorgensen--Sega's [asymmetric-complete-resolution construction](https://arxiv.org/abs/math/0510644v1)
provided a self-injective core and modules with different homological
behavior in the two resolution directions. Their source uses `M` for
our fourteen-dimensional `N`, and `N` for our two-dimensional `W`.
The core and this pair are literature ingredients, not newly invented
algebras or modules in the campaign.

An [earlier attachment](2026-09-05-103434-self-dual-attachments-and-ext-asymmetry.md)
used the small module `W`. Because `DW` is isomorphic to `W`, the left
and right weak Gorenstein conditions coincide in that construction;
both sides fail. The successful change was to attach the larger module
`N` and use `W` as the induced witness. The remaining task was to prove
the universal Ext-test property, which section 3 accomplishes.

For the witness, tensoring the resolution of `N` with
`W=k[epsilon]/(epsilon^2)` turns its maps into
`epsilon [[1,2^j],[1,1]]`, for `j>=1`. The scalar matrices are invertible,
so the image and kernel of each map are both `epsilon W^2`.
This proves every positive Tor vanishing required by section 1.

QPA probes were used to examine dimensions, layers, ranks and possible
attachments. The durable verification checks finite invariants of the
chosen algebra and witness. The universal Ext test and infinite Tor
vanishing are separate mathematical proofs. The general recipe therefore
asks for a structural certificate for each infinite condition; observing
several zero Ext or Tor groups is insufficient.

## Canonical implications

- Add the general Ext-test attachment theorem and its closure operations
  as claim 13, with the rational infinite family as a consequence of
  claim 12. These are `proved/agent` deductions.
- Preserve the specific counterexample and its classical-conjecture
  consequences in claim 12; the general recipe has different hypotheses.
- The method gives further counterexamples to the same weak-Gorenstein
  questions. It gives no automatic refutation of the classical conjectures.
