# The new S and W simple covers in the coupled source

Date: 2026-10-24T16:40:46+09:00
Agent: /root/field_reductions
Status: `proved/agent`, every field; not independently audited or
owner-checked. No computation is used.

The actual joint source and thirteen-object reduction are constructing
inputs of `/root/geometric_orientation`. The Y-complement cover is the
constructing input of `/root/graded_realization` in
[`2026-10-24-160758-the-retained-nonsimple-complements-force-a-four-step-recurrence.md`](2026-10-24-160758-the-retained-nonsimple-complements-force-a-four-step-recurrence.md). This note
records the new simple covers and their exact kernels. It does not
reuse the earlier recurrences after their objects become projective.

## 1. Notation and the first new simple

Write P_X=H_old(X), S=H_old(S2), W=H_old(Yc), and
Yc=a'P2+uP0, u=z_10(1). The reduced generator is

```text
M13=(nine retained Lambda-projectives) direct_sum D1 direct_sum D2
      direct_sum W direct_sum S,
Gamma13=End_Lambda(M13),       J=Hom_Lambda(M13,-).
```

The same arguments apply before reduction to M17, which additionally
contains Delta_u,Delta_c,Delta_d,Q. The old simple object S is now
a generator summand, so J(S) is projective. Let s_S and s_W denote
the new Gamma simples at the S and W labels.

The actual maps sigma2:D2->S and eta:W->S give

```text
(sigma2,eta):D2 direct_sum W -> S.                   (1)
```

This is a radical right approximation. All old source maps into S
already factor through D2, while Hom(W,S)=k eta. End(S)=k has
zero radical, so no additional self-map must be supplied. The two
maps cannot replace each other. A map W->D2 lifting eta is ruled
out by the relation u a=a'z_21(1): its vertex-0 image in D2 is
epsilon-divisible and cannot produce the required unit at vertex 1.
A map D2->W followed by eta is also zero: a projective lift with
nonzero a' coefficient would not kill i2.

Its actual Lambda-kernel is

```text
ZJ=(H_old(J1) direct_sum P_(P2))/im(h_J,i2),
h_J=a'i2,
[j,p] |-> (pi2p,j-a'p).                             (2)
```

The formula proves the kernel identification directly. Consequently

```text
0 -> J(ZJ) -> J(D2 direct_sum W) -> J(S) -> s_S -> 0 (3)
```

is an ordinary projective prefix, with J(ZJ) its second kernel.

## 2. The W simple cover

The actual old cover is

```text
(a',u):P_(P2) direct_sum P_(P0) -> W,                (4)
```

with kernel H_old(rad_R P0). Its kernel map sends x to
(-(a')^(-1)(ux),x). The supplied Y-complement proof establishes
the right approximation property for all fifteen previous sources.

Adding S causes no new defect. The three maps S->W are the
three coefficient-socle vectors of J12. All factor through the
monomorphism a':P2->Yc, using the corresponding J22 vectors of
P2. The radical endomorphisms of W have the form psi eta, where
eta is its a'-top quotient and psi is one of these three socle
maps. They also factor through P_(P2). Thus (4) covers every
incoming radical map at W, including the newly added S and W
sources. It is a radical right approximation, and

```text
0 -> J(H_old(rad P0)) -> J(P_(P2) direct_sum P_(P0))
  -> J(W) -> s_W -> 0                              (5)
```

is the corresponding ordinary projective prefix.

## 3. The radical-P0 cover remains valid

The completed map calculation in
[`2026-10-24-160758-the-radical-projective-approximation-retains-two-simple-summands.md`](2026-10-24-160758-the-radical-projective-approximation-retains-two-simple-summands.md) gives

```text
P_(P1)^2 direct_sum D2 -> H_old(rad P0)              (6)
```

with actual Lambda-kernel ZJ direct_sum S^2. All W-source maps
factor through P_(P1)^2, as proved in
[`2026-10-24-164046-the-complement-source-changes-the-first-simple-kernel.md`](2026-10-24-164046-the-complement-source-changes-the-first-simple-kernel.md).

The added S-source maps lift as well. The S2-socle of rad P0 is
spanned by ac,ad and the three J02 coefficients. The monomorphism
a:P1->P0 maps the c,d and J12 socle vectors onto exactly those
five vectors. These are actual Lambda-maps under H_old. Hence
(6) remains a right approximation after adjoining S and W.

Applying J gives

```text
0 -> J(ZJ) direct_sum J(S)^2
  -> J(P_(P1)^2 direct_sum D2) -> J(H_old(rad P0)) -> 0. (7)
```

Since J(S) is now projective, (3),(5),(7) yield the stable ordinary
syzygy relations

```text
Omega^2 s_S = J(ZJ) modulo projective summands,
Omega^2 s_W = J(H_old(rad P0)) modulo projective summands,
Omega^3 s_W = J(ZJ) modulo projective summands.       (8)
```

These are reductions to the actual coefficient pullback ZJ. They do
not treat the earlier N or W recurrence as surviving unchanged.
The full right approximation of ZJ, including its omitted-old-vertex
defect, is constructed separately in
[`2026-10-24-164046-the-coefficient-pullback-has-one-new-defect-and-an-exact-kernel.md`](2026-10-24-164046-the-coefficient-pullback-has-one-new-defect-and-an-exact-kernel.md).
