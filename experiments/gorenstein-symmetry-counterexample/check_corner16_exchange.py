"""New Hom/approximation discriminator for the existing dense extension.

Uses the cotilting strand's module records as inputs; does not audit its
extension construction or endomorphism-ring computations.
"""
import importlib.metadata
import json
from pathlib import Path
import qpa

ROOT = Path('data/gorenstein-symmetry-counterexample')
source = json.loads((ROOT / 'corner16_F5_modules.json').read_text())
dense = json.loads((ROOT / 'corner16_F5_dense_extension.json').read_text())
field = qpa.Field.prime(5)
record = source['symmetric_corner']
paths = qpa.PathAlgebra(field, qpa.Quiver(record['vertices'], [tuple(a) for a in record['arrows']]))
relations = []
for terms in record['relations']:
    relation = paths.zero()
    for coefficient, word in terms:
        term = paths.generator(word[0])
        for arrow in word[1:]:
            term = term * paths.generator(arrow)
        relation += term.scale_left(field.element(int(coefficient)))
    relations.append(relation)
algebra = paths.quotient(relations)
wrapper = qpa.QuiverAlgebra.from_quotient_algebra(algebra)

def decode(row):
    module = wrapper.right_module_over_path_algebra_with_dimensions(
        row['dimension_vector'],
        [(a[2], [[field.element(int(x)) for x in r] for r in mat])
         for a, mat in zip(record['arrows'], row['arrow_matrices'], strict=True)],
    )
    assert module is not None
    return module

U, V = [decode(row) for row in source['selected'][3:5]]
E = decode(dense['selected_modules'][2])
modules = {'U': U, 'V': V, 'E': E}
hom = {f'{a}->{b}': len(x.hom_basis_to(y))
       for a, x in modules.items() for b, y in modules.items()}

# Exactness of the inherited sequence 0 -> V -> E -> U -> 0 gives these
# composition-map ranks without any choice of inclusion/projection bases.
left_image = hom['E->E'] - hom['U->E']
right_image = hom['E->E'] - hom['E->V']
output = {
    'field': 'F5',
    'backend': 'qpa-rust Python binding '+importlib.metadata.version('qpa-rust'),
    'inherited_extension': '0 -> V -> E -> U -> 0',
    'dimensions': {a: x.dimension for a, x in modules.items()},
    'Hom_dimensions': hom,
    'left_approximation_image_dimension': left_image,
    'left_approximation_cokernel_dimension': hom['V->E'] - left_image,
    'right_approximation_image_dimension': right_image,
    'right_approximation_cokernel_dimension': hom['E->U'] - right_image,
    'S_plus_E_split': left_image == hom['V->E'] and right_image == hom['E->U'],
}
assert output['left_approximation_cokernel_dimension'] >= 0
assert output['right_approximation_cokernel_dimension'] >= 0
target = ROOT / 'corner16_F5_exchange_discriminator.json'
target.write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps(output, indent=2), flush=True)
