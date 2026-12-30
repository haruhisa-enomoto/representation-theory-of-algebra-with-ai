# A cyclic matrix algebra preserves finitistic dimensions

Date: 2026-09-10T13:17:26+09:00
Agent: /root; proof by /root/fresh_gsc_route, independently
checked by /root and /root/fresh_arc_route
Status: proved/agent
Scope: every finite-dimensional algebra over every field; both finite and arbitrary modules

For every finite-dimensional algebra A over every field, the algebra
Lambda=[[A,DA],[A,A]] with zero off-diagonal products has the same
little and big finitistic dimensions as A, separately on each side.
For every nonzero left Lambda-module M of finite projective dimension,
restriction to the second corner preserves its projective dimension.
There is no finite-generation assumption in this last assertion.

## 1. The fixed algebra and its two full projective blocks

Let A be any finite-dimensional k-algebra and D=Hom_k(-,k). Define

    Lambda = [ A   DA ]
             [ A    A ]

with the usual diagonal bimodule actions and both off-diagonal
products set to zero. Explicitly,

    (a,m;n,b)(a',m';n',b')
       =(aa', a m'+m b'; n a'+b n', bb').

This is an associative algebra of dimension 4 dim A. No projectivity
or finite projective dimension of DA over A is assumed. Write e_0,e_1
for its two block idempotents and Q_i=Lambda e_i. As left modules,

    Q_0=(A,A), with the lower-left action the regular multiplication;
    Q_1=(DA,A), with the upper-right action the canonical multiplication.

The other off-diagonal action in each case is zero. The radical is

    rad Lambda = [ rad A   DA    ]
                 [ A       rad A ].                    (1)

Indeed the indicated ideal has semisimple quotient
(A/rad A) times (A/rad A). It is nilpotent: a surviving product
contains at most one off-diagonal factor, with radical diagonal
factors on its two sides.

There is a canonical left Lambda-module isomorphism

    Q_1 ~= D(e_0 Lambda).                              (2)

To check its actions, pair (f,x) in DA direct_sum A with
(a,m) in the right row e_0 Lambda=A direct_sum DA by
f(a)+m(x). Transposing right multiplication by (a_0,m_0;n_0,b_0)
gives

    (f,x) |-> (a_0 f+m_0 x, b_0 x),

exactly the action on Q_1. Thus Q_1 is projective-injective, and
every indecomposable summand of it is injective. This requires no
self-injectivity of A.

## 2. Restriction detects the terminal projective dimension

**Theorem.** For every nonzero finite left Lambda-module M of finite
projective dimension,

    pd_Lambda M = pd_A(e_1M).                           (3)

In particular e_1M is nonzero. Here e_1 Lambda e_1=A.

The restriction functor M->e_1M is exact and sends both Q_0 and Q_1
to the regular left A-module. It preserves projectives, so it always
gives pd_A(e_1M)<=pd_Lambda M when the right side is finite.

Let d=pd_Lambda M>=1, and take a finite minimal resolution ending in

    0 -> P_d --d_d--> P_(d-1) -> ... -> P_0 -> M -> 0.

No nonzero injective direct summand can occur in P_d. Its monomorphism
into P_(d-1) would split, while minimality places its image inside
rad Lambda P_(d-1). A nonzero finite projective direct summand cannot
be contained in the radical of a projective: projection onto that
summand would contradict Nakayama's lemma. By (2), P_d therefore
belongs to add Q_0 and has no Q_1-projective types.

For a map between sums of these projective blocks one has:

* a map Q_0->Q_0 restricts at vertex 1 to the same regular A map;
  if its image lies in rad Lambda Q_0, its coefficient lies in rad A;
* every map Q_0->Q_1 restricts at vertex 1 to zero, since its top
  image lies in DA and the lower-left action kills that component.

The same statements hold for all indecomposable summands, or follow
by embedding them into finite sums of Q_0 and Q_1. Consequently the
restricted terminal differential satisfies

    im(e_1 d_d) subset (rad A)(e_1 P_(d-1)).            (4)

Also e_1P_d is a nonzero projective A-module: on add Q_0,
restriction is inverse to induction Q_0 tensor_A -.

Apply Hom_A(-,A/rad A) to the restricted exact projective resolution.
Equation (4) makes its last incoming Hom differential zero. Since
the resolution has no further term,

    Ext_A^d(e_1M,A/rad A)
       =Hom_A(e_1P_d,A/rad A) !=0.

This proves the reverse inequality in (3). It avoids claiming that
the entire restricted resolution is minimal; intermediate block
maps can restrict to isomorphisms and cancel.

When d=0, M is projective and its vertex-1 restriction is a nonzero
projective. This proves the remaining case of (3). A nonzero module
supported only at vertex 0 therefore has infinite Lambda-projective
dimension.

## 3. Exact preservation of finitistic dimension

The functor

    F(X)=Q_0 tensor_A X=(X,X,id,0)

from finite left A-modules is exact, preserves projectives, and
satisfies e_1F(X)=X. Hence

    pd_Lambda F(X)=pd_A X                              (5)

for finite projective dimensions, and also for infinite dimensions:
a finite Lambda resolution would restrict to a finite A resolution.

Equations (3)--(5) give the exact equality

    findim_L Lambda = findim_L A.                       (6)

The right-sided equality holds as well. Explicitly, taking the
opposite algebra and swapping the two block idempotents identifies
Lambda^op with the same construction applied to A^op; the dual
bimodule transports to D(A^op). Applying (6) to A^op proves

    findim_R Lambda = findim_R A.

No identification A=A^op or exchange of its two homological sides
is used.

Consequently, if A has little finitistic dimension zero, every
finite Lambda-module of finite projective dimension is projective.
The enlargement cannot turn finite-pd comparison kernels into modules
of greater finite projective dimension than the base permits.

## 4. Arbitrary modules and big finitistic dimension

The same terminal argument proves (3) for every nonzero, possibly
infinitely generated Lambda-module of finite projective dimension.
Here are the details that avoid an injectivity assertion about a
large direct sum.

Over a finite-dimensional algebra, every module has a projective
cover and every projective is a direct sum of finite indecomposable
projectives. These facts can be used here in their elementary
nilpotent-radical form. Choose projective lifts of a simple-summand
basis of the semisimple top of an arbitrary module. The induced
map onto that module is surjective, since its cokernel equals its
own radical and the algebra radical is nilpotent. Its kernel lies
in the radical of the projective source and is small. For an
already projective module this cover splits; the kernel, a direct
summand contained in the radical, is zero. This proves the stated
decomposition as well.

Take a minimal projective resolution of arbitrary M of finite
positive dimension d. It ends in a possibly infinite direct sum
P_d of finite indecomposable projectives. If even ONE summand is
of Q_1 type, that finite summand is injective by (2). Its injection
into P_(d-1) splits. Projecting onto it then puts it in its own
radical, impossible. No claim that the whole infinite sum is
injective is needed. Thus every summand of P_d is of Q_0 type.

Each finite Q_0 source summand has the same block-map restrictions
as in section 2, so (4) holds also for the entire restricted map.
The nonzero projective e_1P_d has a nonzero map to A/rad A: take
one finite indecomposable summand and a simple quotient of it.
The terminal Hom differential is zero by (4), exactly as before.
Therefore Ext_A^d(e_1M,A/rad A) is nonzero, proving the equality
of projective dimensions also for arbitrary M.

Exact induction Q_0 tensor_A - commutes with arbitrary direct sums,
preserves arbitrary projectives and still has e_1F(X)=X. The two
inequalities therefore give

    BigFindim_L Lambda = BigFindim_L A,
    BigFindim_R Lambda = BigFindim_R A.                 (7)

The second equality again follows from the explicit opposite and
block-swap identification. The big dimensions in (7) are not
asserted equal to their little counterparts or finite.

## 5. The initial kernels and the scope of the obstruction

The actual first syzygies explain why the earlier semisimple-cyclic
proof is not being repeated here. Inflate X or Y at one corner and
let P_X->X, P_Y->Y be their minimal A-projective covers. Then

    Omega_Lambda(X,0)
       =(Omega_A X, P_X, inclusion:Omega_A X->P_X, 0),

    Omega_Lambda(0,Y)
       =(DA tensor_A P_Y, Omega_A Y,
          0, DA tensor_A Omega_A Y -> DA tensor_A P_Y).

The last map is the one induced by the actual inclusion Omega_A Y
into P_Y. These kernels need not be inflated corner modules; the
off-diagonal actions can survive. There is no assumption that DA
tensor_A - preserves that inclusion. Thus the earlier argument using
radical-annihilated cross bimodules does not apply.

Instead, (2) and the final radical map (4) force any terminating
resolution to retain its full projective dimension at vertex 1.
This rules out the chosen fixed enlargement as a source of new
unbounded finite dimensions. It does not treat arbitrary cyclic
Morita contexts or prove finite finitistic dimension for A itself.

## Canonical implications

[Claim 92](../CLAIMS.md#92-finite-projective-dimension-under-comparison-maps-and-algebra-extensions)
now includes this cyclic construction in addition to its Frobenius,
triangular and semisimple-cross-term cases. Neither DA-projectivity
nor radical-annihilated off-diagonal actions are needed here.
The equality preserves a possibly infinite finitistic dimension;
it does not prove the Finitistic Dimension Conjecture.

The proof and its arbitrary-module extension were independently
checked by /root and /root/fresh_arc_route. All algebra and module
arguments are explicit above; no computation engine or data output
was used. The campaign's classical resolution count is unchanged.
