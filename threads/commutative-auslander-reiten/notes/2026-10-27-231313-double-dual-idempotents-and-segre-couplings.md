# Double-dual idempotents and a positive-dimensional coefficient coupling

Date: 2026-10-27 23:13:13 JST
Agent: /root
Status: proved/agent for the general arguments and their consequences; verified-computationally for the explicitly identified rational polynomial calculations. Not independently audited or owner-checked.

## 1. Every action is an idempotent on the double dual

Let S be commutative Noetherian local, let I be a proper ideal containing an
S-regular sequence of length two, and set

    R = S ×_{S/I} S = S + Iu,     u²=u.

We regard S as the diagonal subring. Let N be a finite torsionless S-module,
identify N with its evaluation image in H=N**, and assume IH⊂N. Then compatible
R-actions on N are in bijection with idempotents D∈End_S(H). The action is

    (s+iu)n = sn+iD(n).

This assertion includes every ungraded action. Two idempotents give isomorphic
R-modules precisely when they are conjugate by an S-automorphism of H carrying
N onto N. The resulting R-module is a direct sum of modules supported on the
two individual branches if and only if D(N)⊂N.

Here and below the zero module causes no difficulty. For a nonzero N, choose
an S-regular pair f,g in I. If L is finite, the exact sequence obtained by
applying Hom_S(L,-) to multiplication by f embeds

    Hom_S(L,S)/f Hom_S(L,S) ↪ Hom_S(L,S/fS).

It follows that f,g is regular on every S-dual. Thus it is regular on H.
The same argument with H in place of S shows it is regular on
E=End_S(H). Consequently Hom_S(S/I,E)=Ext_S¹(S/I,E)=0, and restriction gives

    E ≅ Hom_S(I,E),     D ↦ (i ↦ iD).

Any R-action on N extends functorially to H by taking double duals. Its
restriction to Iu therefore has the form i↦iD for a unique D. The ring
relation gives ij(D²−D)=0 for all i,j∈I. Since f² is regular on H, D²=D.

Conversely, IH⊂N ensures that every idempotent D gives the displayed action
on N. Its extension to H is the original action: the two extensions agree
on N, and their difference factors through H/N. That quotient is annihilated
by I, while f is regular on H, so Hom_S(H/N,H)=0. The same uniqueness proves
the assertion about isomorphisms. Finally D restricts to an idempotent on N
exactly when its two summands are branch modules.

The statement applies to N^r for every r, since (N^r)**=H^r and
IH^r⊂N^r. In particular it does not impose an upper bound on matrix size.

If E is local, a single copy permits only D=0 or 1. For several copies,
M_r(E) has many idempotents. Although they are conjugate to standard diagonal
idempotents by GL_r(E), the conjugator need not preserve N^r. Thus localness
of E does not dispose of the several-copy problem.

## 2. An explicit coefficient input

Let S₀ be the standard graded Q-algebra Q[a,b,c,d,e,f]/J, where

    J = (ae−bd, af−cd, bf−ce,
         a³+b³+c³, a²d+b²e+c²f,
         ad²+be²+cf², d³+e³+f³).

Set I₀=(a,e), z=cf and

    N₀ = coker(S₀(−2) --(−e,a,z)ᵗ--> S₀(−1)² ⊕ S₀).

The construction is motivated by the Segre model of a plane cubic times P¹;
the argument uses the displayed presentation and the following exact
computations, not a geometric normality assertion. The
[computation record](../../../results/commutative-auslander-reiten/segre-gluing-coefficients.md)
gives the program and reproducible certificate.

Computed over Q:

- dim S₀=3, depth S₀=2, and a,e is regular;
- dim(S₀/I₀)=1, depth(S₀/I₀)=0, and z is a nonzero socle element there;
- I₀ is non-Burch: m(I₀:m)=mI₀, where m is the homogeneous maximal ideal;
- N₀ has depth one, and H₀=N₀** has depth two;
- N₀→H₀ is injective, and ann(H₀/N₀)=I₀+(z);
- H₀ has minimal generator degrees 0,1,1,1,1,1,1;
- E₀=End_{S₀}(H₀) has two minimal generators of degree zero and twelve of
  degree one. Its degree-zero algebra is Q[ε]/(ε²).

These are full finitely presented module calculations over a
positive-dimensional ring, not truncations of a resolution or a search over
small module dimensions. In particular the complete generator calculation
proves that E₀ has no negative graded part.

Let S be either (S₀)_m or its completion, and transport I,N,H accordingly.
The preceding Hom, kernel, cokernel and Ext computations commute with these
flat base changes. Nonzero finite graded modules remain nonzero at m, and
completion is faithfully flat. Hence all these assertions transport, including
IH⊂N. The endomorphism ring E=End_S(H) is local: E₀/mE₀ is finite-dimensional
and nonnegatively graded, its positive part is nilpotent, and its degree-zero
quotient is Q[ε]/(ε²). Thus it is local. Since E is finite over the local
central subring S, mE lies in its Jacobson radical. The same residue algebra
argument applies after completion. This establishes localness for the full
ungraded endomorphism ring.

Torsionlessness also has an elementary explanation valid more generally.
For a regular pair f,g and any h∈S, the kernel of

    S³ → S²,     (x,y,w) ↦ (fx+gy, hy−fw)

is S(−g,f,h). Indeed the first equation implies y=ft and x=−gt, and the
second gives w=ht. Thus coker(−g,f,h) embeds in S².

## 3. Every single-copy action fails first regular-target Ext

Section 1 and localness of E imply that every compatible action on N factors
through one of the projections R→S. Write A for that branch module. As in
the [general branch calculation](2026-10-27-224123-all-couplings-of-free-and-conductor-coefficients.md),

    Hom_R(A,R) ≅ I,     Ext_R¹(A,R)=0.

For completeness, use 0→I_B→R→A→0. Maps from I_B to R land in the other
branch conductor I_B, and End_S(I)=S because I contains a regular pair.
Restriction from Hom_R(R,R) onto this S is surjective. This proves the
Ext¹ vanishing and identifies the annihilator Hom_R(A,R) with I_A.

The branch action makes the S-presentation of N into an exact R-sequence

    0 → A --(−e,a,z)ᵗ--> A³ → N → 0.

Applying Hom_R(-,R) gives

    Ext_R¹(N,R) ≅ I/(a,e,z)I ≠ 0.

Nonvanishing follows from Nakayama's lemma. Thus a single copy of this
changed coefficient input fails the ARC hypothesis under every action,
including nongraded actions. This does not exclude arbitrary multiplicities.

## 4. A genuine two-copy action

The same certificate supplies an endomorphism F of H₀ of degree one such
that F(N₀) is not contained in N₀, although I₀F(N₀)⊂N₀. In the displayed
three-generator presentation of N₀, aF and eF restrict to

    A = [ 0   −d²  −f  ]        B = [ 0    0      0 ]
        [ ab   0    0  ]            [ be  −d²    −f ]
        [ 0    0   −be ],           [ 0   −df²    d²].

The matrices act on columns modulo the relation (−e,a,z)ᵗ. The native
certificate checks both restrictions against the evaluation map, verifies
eA=aB, and checks F(N₀)⊄N₀.

On H₀⊕H₀(−1), put

    D = [1 F]
        [0 0].

This is an idempotent. Section 1 gives an R₀-action on
M₀=N₀⊕N₀(−1). Explicitly, for X=au and Y=eu,

    X acts by [a·1 A],       Y acts by [e·1 B].
              [ 0  0]                 [ 0  0]

Here

    R₀ = S₀[X,Y]/(eX−aY, X²−aX, XY−eX, Y²−eY).

This presentation is exactly S₀+I₀u: its relations reduce every element
to s+pX+qY, and the sole linear relation among a,e is generated by (−e,a).
The action has the stated S₀-restriction, since the action relations merely
replace X and Y by the compatible displayed endomorphisms.

Because D does not preserve N₀⊕N₀(−1), this module cannot decompose into a
sum of branch modules. The failure to preserve is a nonzero homogeneous
map, so it remains nonzero after localization and completion as well. This
is a genuine coupling outside the single-copy branch obstruction.

Nevertheless the exact calculation gives

    μ_{R₀} Ext_{R₀}¹(M₀,R₀) = 6,
    generator degrees = −2,−2,0,0,1,1,
    ann Ext_{R₀}¹(M₀,R₀) = (X,Y,a,e,cf).

Thus the action fails the regular-target condition already in degree one,
also over either local version. No higher-Ext vanishing or all-action
assertion for multiple copies follows from this single computed action.

## Canonical implications

The double-dual idempotent description is an unrestricted action-classification
tool under its stated conductor hypothesis. The concrete nilpotent coefficient
input exists over a three-dimensional depth-two ring with a non-Burch ideal.
Every single-copy action is excluded; several copies really can couple, and
one explicit coupling still fails first Ext. Arbitrary idempotents in larger
matrix rings, different coefficient modules, and different ring operations
remain outside this exclusion. No ARC counterexample or universal proof has
been obtained, and no publication-level novelty is asserted.
