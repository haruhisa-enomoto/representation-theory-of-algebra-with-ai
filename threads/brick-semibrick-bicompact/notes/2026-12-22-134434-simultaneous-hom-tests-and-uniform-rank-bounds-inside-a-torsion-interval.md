# Simultaneous Hom tests and uniform rank bounds inside a torsion interval

Date: 2026-12-22T13:44:34+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Keep A E-finite, J=[a,b] arbitrary, H=b∩a^⊥ and F(x)
as in [the two relative lists](2026-12-22-134159-the-two-canonical-semibrick-complexes-of-a-torsion-interval.md). Recall
F₀=F(a)∩F(b). For every maximal interval I=[u,s] avoiding
functorially finite classes put W_I=s∩u^⊥ and write
D(I) for its common core. Define

    V=⋂_{I∈F₀} W_I,    with empty intersection mod A,
    Ĥ={M∈Ind V : Hom(a,M)=Hom(M,b^⊥)=0}.

The a and b^⊥ tests use finite modules. The finite members
of Ĥ are H since H⊆V. This category is definable by
[the wide support tests](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md).
It contains the closure of H under filtered colimits and
need not be identified with it in the argument.

## Relative Brauer–Thrall test

Prescribe arbitrary sets 𝒳,𝒴 of finite modules as tests,

    Hom(𝒳,M)=0=Hom(M,𝒴).

The following are equivalent.

1. Every two finite sublists admit arbitrarily large finite
   bricks of H passing the indicated tests.
2. There are finite bricks of H of strictly increasing
   dimensions passing each test eventually.
3. Some nonzero M∈Ĥ passing the tests has no nonzero
   finite-rank endomorphism.
4. Some infinite brick in Ĥ passes the tests.
5. A maximal I=[u,s] as above satisfies

       I∩J≠∅,    J⊈I,     𝒳⊆s,     𝒴⊆u^⊥.                     (1)

Every such I has its entire common core D(I) in Ĥ with
the prescribed tests. One may in particular choose all the
simultaneous infinite bricks of [Claim 183](2026-12-22-030824-finite-hom-conditions-on-bricks-and-completion-of-semibricks.md).
For symmetric tests 𝒳=𝒴, even infinite lists, in (2) the
whole list can be imposed at every step.

If the conditions fail, some **finite sublists** and integer
m suffice so that every nonzero object of Ĥ passing those
sublists has a nonzero endomorphism with brick image of
dimension ≤m. In particular the brick types of H passing
them are finite in number.

The difference between (1) and the
[direct-limit version](2026-12-22-134258-a-directional-brauer-thrall-theorem-for-every-torsion-interval.md) is that either
endpoint may lie outside I. The use of V matters. For
example at J=[x,x] the category H is zero, yet a core at a
non-functorially finite x would pass the two endpoint tests
without the restriction to V.

## Proof

Choose once a wide interval [c,d] of category V with both
endpoints functorially finite, possible by the wide support
tests. Then Ind V is given by two finite Hom tests, from a
finite generator for c and to a finite cogenerator for d^⊥.
Write their modules as P and N.

Either condition 1 or condition 3 implies the corresponding
unrestricted condition of Claim 183 with additional tests
a,P on input and b^⊥,N on output. In case 1 the extra
tests already vanish on all the given bricks. Obtain a
maximal I=[u,s] with

    a⊆s,     u⊆b,     𝒳⊆s,     𝒴⊆u^⊥,     D(I)⊆Ind V.

The first two inclusions give I∩J≠∅. It cannot contain J:
otherwise V⊆W_I, while Ind W_I has zero intersection with
D(I) by the wide support tests. This proves (1).

Conversely take I satisfying (1). For each I₀∈F₀, the
intervals I₀,I meet and are distinct. Thus D(I)⊆Ind W_{I₀}
by [Claim 182](2026-12-22-030253-common-cores-as-canonical-subquotients-of-ordinary-modules.md#orthogonality-in-all-pure-extension-degrees).
The intersection of these Ind categories is Ind V by
[Claim 181](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md#two-facts-on-finite-wide-categories).
The two endpoint tests and the prescribed ones hold
throughout D(I), so interpolation gives 4 and hence 3.

For 2, if b∉I use the simultaneous negatives of the
[directional theorem](2026-12-22-134258-a-directional-brauer-thrall-theorem-for-every-torsion-interval.md#one-sequence-of-finite-bricks-inside-h).
They lie in H and pass the input tests outright and the
output tests individually on tails. If a∉I use simultaneous
positives by the opposite result. This gives 2 and hence 1.
For symmetric tests all the tests lie in W_I, and these
sequences are orthogonal to W_I on both sides.

Finally if 1 fails take sublists and a bound m witnessing
its failure. For the chosen sublists 1 still fails, hence
so does 3. For every nonzero M in question take an
endomorphism of least positive finite rank. Its image
is both quotient and submodule, so all the tests persist.
As Ind V is wide, the image belongs to V and hence H.
It is a brick by minimality of rank, and the bound applies.
