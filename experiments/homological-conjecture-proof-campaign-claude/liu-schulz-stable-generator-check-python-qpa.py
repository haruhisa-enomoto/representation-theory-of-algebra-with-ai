"""Verify the stable generator of Hom(Omega M, M) over Liu-Schulz R.

Builds M = R/(x+y)R, its syzygy, the 2-dim hom space and the 1-dim
projective-factoring subspace; evaluates all maps on generators and
reports image dimensions and generator images to identify the stable
class."""
import importlib.util, os, sys
from fractions import Fraction

base = ".research-scratch/homological-conjecture-proof-campaign-claude/2026-08-07-gbc"
spec = importlib.util.spec_from_file_location("lsp", os.path.join(base, "liu_schulz_probe.py"))
m = importlib.util.module_from_spec(spec)
src = open(spec.origin).read().split('if __name__')[0]
exec(src, m.__dict__)

R, field, xs = m.build_R(Fraction(2))
P = R.indecomposable_projectives()[0]
unit = m.unit_element(P, xs)[0]
x_el = unit.act_by_quotient_element(xs[0])
y_el = unit.act_by_quotient_element(xs[1])
u = x_el.add(y_el)                     # u = x + y  (lambda = 1)
phi = u.hom_from_projective()
M = phi.cokernel()
OM = M.first_syzygy()
print("dim M =", m.dim_of(M), " dim OM =", m.dim_of(OM))

homs = OM.hom_basis_to(M)
projf = OM.hom_factoring_through_projectives_to(M)
print("dim Hom =", len(homs), " dim projfact =", len(projf))

gens = OM.minimal_generating_set() if callable(getattr(OM, "minimal_generating_set", None)) else OM.basis_elements()[:1]
print("number of minimal generators of OM:", len(gens))

def describe(f, tag):
    img = f.image_module() if callable(getattr(f, "image_module", None)) else None
    d = m.dim_of(img) if img is not None else "?"
    vals = []
    for g in gens:
        v = f.image_of(g) if callable(getattr(f, "image_of", None)) else None
        vals.append("zero" if (v is None or v.is_zero) else "nonzero")
    print(f"{tag}: image dim = {d}, generator images: {vals}")

for i, f in enumerate(homs):
    describe(f, f"hom[{i}]")
for i, f in enumerate(projf):
    describe(f, f"projfact[{i}]")
