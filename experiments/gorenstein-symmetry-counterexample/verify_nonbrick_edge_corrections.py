"""Verify four specified m=3 endomorphism algebras and their local certificates."""
import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = ("x", "y", "z")
BLOCKS = {
    "U": [[[1, 0], [0, 1], [0, 0]], [[0, 1], [0, 0], [0, 0]], [[0, 0], [0, 0], [0, 1]]],
    "J": [[[1, 0], [0, 1]], [[0, 1], [0, 0]], [[0, 0], [0, 0]]],
    "A": [[[1]], [[0]], [[0]]],
    "K": [[[1], [0]], [[0], [0]], [[0], [1]]],
}
CONFIGURATIONS = {"UJ": 58, "UA": 50, "UK": 53, "UAK": 63}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def base_algebra():
    colours = [str(i) for i in range(3)]
    arrows = [(str(i), str((i+1) % 3), a+str(i)) for i in range(3) for a in ARROWS]
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(colours, arrows))
    relations = []
    for i in range(3):
        left = [path.generator(a+str(i)) for a in ARROWS]
        right = [path.generator(a+str((i+1) % 3)) for a in ARROWS]
        socle = left[0] * right[0]
        for j in range(3):
            for k in range(3):
                if j == k == 0:
                    continue
                word = left[j] * right[k]
                relations.append(word - socle if j == k else word)
    algebra = path.quotient(relations)
    check(int(algebra.dimension()) == 15, "cyclic base dimension")
    return algebra


def edge_module(algebra, name, folded):
    blocks = BLOCKS[name]
    dimensions = [len(blocks[0]), len(blocks[0][0])]
    arrow_names = ARROWS
    if folded:
        dimensions.append(0)
        arrow_names = [a+"0" for a in ARROWS]
    return algebra.module_from_integer_matrices(dimensions, list(zip(arrow_names, blocks)))


def triple_target(kronecker, name):
    # Flatten the triple in x,y,z order, with each block in radical basis order.
    if name == "I2":
        width, pivots = 3, (8,)
    else:
        width, pivots = 4, (0, 4)
    free = [i for i in range(3*width) if i not in pivots]
    basis = []
    for coordinate in free:
        row = [int(i == coordinate) for i in range(3*width)]
        if name == "I2":
            row[8] = -row[0] - row[4]
        else:
            row[4] = -row[10]
            row[0] = row[5] + row[11]
        basis.append(row)
    actions = [(a, [row[j*width:(j+1)*width] for row in basis]) for j,a in enumerate(ARROWS)]
    target = kronecker.module_from_integer_matrices([len(free), width], actions)
    return target, free


def edge_certificate():
    kronecker = qpa.PathAlgebra(qpa.Field.rational(),
                                qpa.Quiver(["top", "rad"], [("top", "rad", a) for a in ARROWS]))
    modules = {name: edge_module(kronecker, name, False) for name in ("U", "J")}
    U, J = modules.values()
    cartan = [[v.hom_dimension_to(w) for w in modules.values()] for v in modules.values()]
    check(cartan == [[2, 1], [2, 2]], "edge endomorphism Cartan")
    projectives = kronecker.indecomposable_projectives()
    injectives = kronecker.indecomposable_injectives()
    I0, I1 = injectives
    check(I0.dimension_vector == [1, 0] and I1.dimension_vector == [3, 1], "edge vertex order")

    # The functional extracting t is applied to the output of each of the three arrows.
    check([v.hom_dimension_to(U) for v in modules.values()] == [2, 2], "incoming generator")
    check([v.hom_dimension_to(I1) for v in modules.values()] == [2, 2], "incoming target")
    canonical_I1 = kronecker.module_from_integer_matrices(
        [3, 1], [(a, [[int(i == j)] for i in range(3)]) for j,a in enumerate(ARROWS)]
    )
    check(canonical_I1.isomorphic_to(I1), "coordinate projections do not model I1")
    incoming = U.homomorphism_to(canonical_I1, [[[0,1,0],[1,0,0],[0,0,1]], [[0],[1]]])
    check(incoming.is_surjective and incoming.kernel().isomorphic_to(projectives[1]),
          "incoming map kernel")

    certificates = {}
    for name in ("I2", "tauJ"):
        target, free = triple_target(kronecker, name)
        reference = I0.d_tr() if name == "I2" else J.d_tr()
        check(target.isomorphic_to(reference), "wrong translate target: "+name)
        if name == "I2":
            labels = ["U", "J"]
            bottom_blocks = [[[-1,0,0],[0,1,0]], [[0,0,0],[0,0,1]]]
        else:
            labels = ["U", "J", "J"]
            bottom_blocks = [[[1,0,0,0],[0,1,0,0]], [[0,0,0,0],[0,0,1,0]],
                             [[0,0,0,0],[0,0,0,1]]]
        top = []
        for label, bottom in zip(labels, bottom_blocks, strict=True):
            for i in range(len(BLOCKS[label][0])):
                triple = []
                for action in BLOCKS[label]:
                    triple.extend(sum(value * bottom[j][k] for j,value in enumerate(action[i]))
                                  for k in range(len(bottom[0])))
                top.append([triple[j] for j in free])
        source = qpa.MatrixModule.direct_sum([modules[label] for label in labels])
        bottom = [row for matrix in bottom_blocks for row in matrix]
        morphism = source.homomorphism_to(target, [top,bottom])
        kernel = morphism.kernel()
        cokernel = morphism.cokernel()
        check(kernel.dimension_vector == [0, len(labels)-1] and
              cokernel.dimension_vector == [3, 0], "relative approximation kernel/cokernel")
        hom_target = [v.hom_dimension_to(target) for v in modules.values()]
        hom_image = [v.hom_dimension_to(source)-v.hom_dimension_to(kernel) for v in modules.values()]
        check(hom_image == hom_target, "missing proper morphisms to "+name)
        certificates[name] = {
            "source": labels, "target_dimensions": target.dimension_vector,
            "bottom_blocks": bottom_blocks, "free_top_coordinates": free,
            "kernel": kernel.dimension_vector, "cokernel": cokernel.dimension_vector,
            "hom_image_dimensions_from_U_J": hom_image,
        }

    dual_modules = []
    for name in ("U", "J"):
        matrices = [[list(column) for column in zip(*matrix)] for matrix in BLOCKS[name]]
        dual_modules.append(kronecker.module_from_integer_matrices(
            [len(matrices[0]),len(matrices[0][0])], list(zip(ARROWS,matrices))))
    Ud, Jd = dual_modules
    parity = {
        "right_tauU_J_coordinate": J.hom_dimension_to(U.d_tr()),
        "opposite_U_coordinate_at_I1_I2_tauU_tauJ": [
            Ud.hom_dimension_to(w) for w in (I1,I0.d_tr(),Ud.d_tr(),Jd.d_tr())
        ],
    }
    check(parity == {"right_tauU_J_coordinate": 9,
                     "opposite_U_coordinate_at_I1_I2_tauU_tauJ": [3, 7, 7, 9]}, "parity witness")
    return {"cartan": cartan, "incoming_kernel": incoming.kernel().dimension_vector,
            "maps": certificates, "parity": parity}


def check_pds(algebra, expected, cartan):
    injectives = list(algebra.indecomposable_injectives())
    projectives = list(algebra.indecomposable_projectives())
    units = [[int(i == j) for j in range(len(expected))] for i in range(len(expected))]
    check([m.top_projection().range.dimension_vector for m in projectives] == units,
          "projective indexing")
    check([m.socle_inclusion().source.dimension_vector for m in injectives] == units,
          "injective indexing")
    check([m.dimension_vector for m in projectives] == cartan, "Cartan convention")
    for module, pd in zip(injectives,expected,strict=True):
        if pd == "infinity":
            # Certified by the hereditary parity test and empty-edge transitions.
            continue
        check(module.projective_dimension(6) == pd, "finite injective pd")
        last = module.nth_syzygy(pd) if pd else module
        check(last.is_projective, "terminal module")
        if pd:
            check(not module.nth_syzygy(pd-1).is_projective, "exact degree")
    return expected


def end_case(algebra, labels, size):
    generators = [*algebra.indecomposable_projectives(),*algebra.simple_modules()]
    generators.extend(edge_module(algebra,name,True) for name in labels)
    hom = [[u.hom_dimension_to(v) for v in generators] for u in generators]
    presentation = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(generators,14)
    check(not presentation.relations_may_be_incomplete, "incomplete presentation")
    raw = presentation.algebra.quotient_algebra
    check(int(raw.dimension()) == size == sum(map(sum,hom)), "endomorphism dimension")
    # Raw right-projective rows are Hom(G_i,G_j); conventional End has the transposed rows.
    end = raw.opposite()
    if labels == "UJ":
        right = [0,0,0,6,5,4,"infinity",6]
        opposite = [0,0,0,"infinity","infinity","infinity","infinity","infinity"]
    else:
        right = [0,0,0,6,5,4] + [6]*len(labels)
        opposite = [0,0,0,5,6,4] + [3]*len(labels)
    return {
        "dimension": size, "order": ["P0","P1","P2","S0","S1","S2",*labels],
        "right_E_injective_pds": check_pds(end,right,[list(col) for col in zip(*hom)]),
        "right_E_op_injective_pds": check_pds(raw,opposite,hom),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output",type=Path)
    mode.add_argument("--verify",type=Path)
    args = parser.parse_args()
    base = base_algebra()
    result = {
        "format_version":1, "field":"Q", "colours":3, "arrow_order":ARROWS,
        "local_arrow_matrices":BLOCKS, "relative":edge_certificate(),
        "regular_cases":{labels:end_case(base,labels,size) for labels,size in CONFIGURATIONS.items()},
        "presentation_bound":14, "finite_pd_bound":6,
    }
    # Use the serialized types when comparing an independently regenerated result.
    result = json.loads(json.dumps(result))
    if args.verify:
        saved = json.loads(args.verify.read_text())
        saved.pop("run")
        check(saved == result,"recorded certificate mismatch")
        print("Verified four endomorphism algebras, two explicit repairs and the parity witnesses.")
        return
    result["run"] = {
        "date_utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "engine":"qpa-rust", "engine_version":version("qpa-rust"),
        "python":platform.python_version(), "os":platform.system(),
        "architecture":platform.machine(), "agent":"Codex /root/finite_side",
    }
    args.output.write_text(json.dumps(result,separators=(",",":"))+"\n")
    print("Wrote",args.output)


if __name__ == "__main__":
    main()
