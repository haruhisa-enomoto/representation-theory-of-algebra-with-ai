# Rational ordinary extensions for the delayed return

Date: 2026-12-01T13:19:25+09:00
Agent: Codex
Status: verified-computationally for the rational modules with one and two sinks specified below.

The [verifier](../../experiments/gorenstein-symmetry-counterexample/check_delayed_kernel_transfer.py) uses the [Liu–Shen relations and module G](liu-shen-phantom-seed-maps.md), the arrows u,v:h→2 and the arrows tⱼ:2→sⱼ. The additional path relations in traversal order are u b₁+v b₃, a₁ tⱼ−3a₂ tⱼ and a₃ tⱼ. QPA works over ℚ in right-row convention over the opposite of the indicated left algebra. Write L=G, H=Sₕ, Uⱼ=Sₛⱼ and Iⱼ=νUⱼ. The verifier computes P as the sole nonzero cohomology module of νH, in degree −2, and checks that all simple resolutions end by degree two. It builds the nonsplit extensions as pushouts of generators of the one-dimensional Ext¹ spaces.

| Number of sinks | Old dimension | P on the old vertices | Ext¹(P,U₁) | Ext¹(I₁,U₂) | Open chain dimension | Closed chain dimension |
|---:|---:|---|---:|---:|---:|---:|
| 1 | 43 | (5,3,1,6) | 1 | — | 134 | 148 |
| 2 | 49 | (5,3,1,6) | 1 | 1 | 160 | 174 |

For both bases P vanishes at every sink. Against L, P and every Iⱼ have only Ext², of dimensions 55 and 24 respectively. All pairs among H,Uⱼ with distinct indices, and their pairs with L in either order, have zero derived Hom. For each nonsplit middle module Z the program checks RHom(L,Z)=0. The [proof for arbitrary chain length](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-131925-ordinary-extensions-can-delay-the-first-return-for-arbitrarily-many-steps.md) gives the regular dimensions.

Run from the repository root after generating the linked Liu–Shen seed data.

    uv run python experiments/gorenstein-symmetry-counterexample/check_delayed_kernel_transfer.py

The JSON certificate records the dimension vectors, all tested Ext dimensions, and the verifier and input hashes. This run used Python 3.12.11 and qpa-rust 0.2.1.
