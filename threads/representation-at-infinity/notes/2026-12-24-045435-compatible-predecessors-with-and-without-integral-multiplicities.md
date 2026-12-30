# Compatible predecessors with and without integral multiplicities

Date: 2026-12-24T04:54:35+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

In the [realization](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md) let B have a character
χ:B→k with χ(e)=0, where e=σ(1). Set

    T(V)=eV with action via σ,           L(V)=eV with action via χ.

Then TL=LL=0 and |LV|=|TV|. Let p≥1 be an integer, used for
multiplicities in modules irrespective of the field characteristic.
Assume a sequence of nonzero finite left B-modules V(m) with

    T V(0)=0,         T V(m+1)≅V(m)         (m≥0).                      (1)

Write c_m and ρ for the original suprema and radius of T on finite
terminating modules.

**Theorem.** There is a variant A_p of the ordinary split basic
realization, with d≥2, having the following properties on the left.

1. The little finitistic dimension is infinite and r_f(A_p)^d=pρ.
2. There are finite modules Q_m of finite pd, nonzero for all
   sufficiently large m, with a fixed constant K such that

       Ω^d Q_{m+1} ≅ Q_m^{⊕p},           |Q_m| ≤ K |V(m)|.               (2)

   The profile cone of finite-pd modules admits a backwards sequence
   from a nonzero projective profile. More precisely there are
   rational multiples f_j of profiles of actual finite modules of
   pd j with f₀ a nonzero projective profile and Φ f_{j+1}=f_j,
   where Φ is induced by minimal syzygy. For p=1 the sequence can
   be made of modules with ΩX_{j+1}≅X_j.
3. For p>1 **no** such infinite sequence of actual finite modules
   from a nonzero projective exists.

The proofs of the radius formula and the termination tests for the
two finitistic dimensions do not require (1). In particular the
test for arbitrary terminating modules still gives the big version.

## 1. Changing one action

Use the realization notation, in homological degrees. On the
object Y of Section 3 there use the diagonal action

    b ↦ i σ(b) a + b' χ(b) e[1] j.

It is unital and multiplicative by exactly the displayed splitting
identities there. The lifted bimodule complex M now has on N(V)

    H_l=N(T V),            H_{l+1}=N(L V),

and no other homology. Use U^{⊕p} instead of U in the square-zero
ideal, with the mark test U' unchanged. The component argument and
two-column filtration are the same. With d=l+2, the high local
homologies W_n of a finite-pd input have filtrations with factors

    (T W_{n−d})^{⊕p},            (L W_{n−d−1})^{⊕p}.                   (3)

In particular each sufficiently late W_n terminates under T.
Every composition of length m≥1 in (3) vanishes except T^m and
LT^{m−1}. The latter two have the same dimension. Thus any
nonzero path of length m uses a total shift dm or dm+1, with
only one possible order for each. Iterating to the fixed initial
strip in Section 6 there and using the cover estimate gives, for
constants K₁,h and n large,

    b_n ≤ K₁ p^{⌊n/d⌋} c_{⌊n/d⌋−h}.

Here b_n is the supremum of |Ωⁿ X|/|X| for finite nonzero X of
finite pd. The boundedness implication for arbitrary modules uses
only the restriction on path lengths.

Conversely on the inflated X=N(V) for a terminating V, step 2m
of the split expansion in that section, m≥1, contributes in the
Γ-component in total degrees dm and dm+1 respectively

    N(T^m V)^{⊕p^m},            N(LT^{m−1} V)^{⊕p^m}.

This follows by induction from the same filtration throughout,
since only one surviving factor contributes to each degree.
The odd step applies V₀ and shifts by one. Thus X has finite pd,
and T^m V≠0 forces pd X≥dm. In finite dimensions b_{dm}≥K₂ p^m c_m
for a fixed K₂>0 by the same projection and cover bounds as in
the realization. This gives the radius formula and the remaining
assertions on termination.

## 2. From (1) to actual isomorphisms

The two adjacent homology modules of M⊗_Γ N(V) need not be
assumed to split as a complex. Put

    Y_m=(M⊗_Γ N(V(m+1)))[−l]

as a complex on component Γ of G. It has homology N(V(m)) in
degree zero and N(LV(m+1)) in degree one, by (1). Its canonical
map to N(V(m)) becomes an isomorphism after applying M⊗ᴸ_Γ−,
since M kills N(LV(m+1)). The mark test D kills Y_m. Consequently
for F=J⊗ᴸ_G− with the new multiplicities,

    F² Y₀≅0,               F² Y_{m+1}≅(Y_m[l])^{⊕p}.                   (4)

All Y_m and FY_m have homology supported in degrees 0,1 with
total dimension bounded by K₃ |V(m)|. Here FY_m uses right
freeness of V₀. Write I for inflation from G to A_p. There is
a triangle of A_p-complexes, natural in a perfect G-complex Y,

    I F Y → A_p⊗ᴸ_G Y → I Y → I F Y[1].

Use a projective representative and the short exact sequence
of the square-zero ideal. Applying the triangle successively to
Y and FY shows first from (4) that every I Y_m is perfect.
It also gives maps

    I Y_{m+1} → I F Y_{m+1}[1] → (I Y_m[d])^{⊕p}.

The cones of both arrows are perfect with projective representatives
uniformly bounded above in homological degrees by g+3. Indeed they
are induced from Y_{m+1} and FY_{m+1}, shifted by one and two,
and g bounds the global dimension of G.

In minimal projective representatives both arrows are therefore
termwise isomorphisms in all sufficiently high degrees with one
common cutoff. To see this, tensor in the derived sense with the
semisimple right quotient. The maps induce isomorphisms on homology
there above the cutoff. Minimality identifies these with maps on
tops, so the projective terms are isomorphic by the given maps.
For a fixed k₀>g+4 take Q_m to be the cokernel in degree k₀
of the differential from degree k₀+1 in a minimal representative
of I Y_m. Take k₀ also large enough for Q₀=0. Above degree one
the complexes are exact. Taking cokernels in degree k₀+d now
gives (2). The size bound follows from the uniform bound in a
fixed degree on minimal projective terms, by tensoring with the
semisimple quotient and using the two homology modules.

For nonvanishing, reduce I Y_m back to G in the derived sense.
The split expansion of Section 6 of the realization works for
complexes as well. The augmentation to I Y_m factors through
termwise reduction, giving the same retraction, or one can use
the splitting G→A_p of the quotient. In particular F^{2m}Y_m[2m]
is a summand. By (4) it has nonzero homology in degree dm.
Thus for dm≥k₀ the projective resolution reaches degree k₀
and Q_m≠0.

Let m₀ be the first nonzero index and r=pd Q_{m₀}, so 0≤r<d.
For q≥0 and 0≤i<d use

    f_{r+dq−i}=p^{−q} d_{Ωⁱ Q_{m₀+q}}

at indices ≥0. Equation (2) gives the asserted relations, including
pd equal to the index. For p=1 it gives actual isomorphisms. Setting
h_{−j}=f_j and h_t=0 for t>0 gives a nonzero two-sided orbit.

## 3. Divisibility prevents a compatible sequence

Splice a proposed infinite sequence of finite predecessors of a
nonzero projective to make a nonzero minimal acyclic complex P
of finite left projectives, bounded above in homological degrees.
Now C=G⊗_{A_p}P satisfies C≅FC[1] by the termwise reduction sequence.
Derived tensor with J is computed by the ordinary tensor here.
Indeed J has finite right projective dimension over G and C is
termwise projective, so a bounded right projective resolution of
J gives this comparison even for an unbounded C.

The loop on component 2 forces H_n C₂ and the extra contributions
there all to vanish by boundedness above, as in Section 5 of the
realization but now in **every** degree. Thus D⊗_Γ C₀ is acyclic
and H_n C₀=N(W_n) in all degrees. The tensor filtration has bounded
width, so (3) holds everywhere. Apply T^m for m≥1. Then

    |T^m W_n|=p |T^{m+1} W_{n−d}|.

Every integer on the left is divisible by arbitrarily high powers
of p. For p>1 this forces all these dimensions to be zero. Since
|LW_n|=|TW_n|, (3) gives W_n=0. Component 1 now vanishes on
homology too. A minimal acyclic complex of G-projectives is zero
since G has finite global dimension. Indeed every cycle is a
g-th syzygy and hence projective, so the complex splits. Thus
C=0 and P=0 by reduction of tops, a contradiction.
