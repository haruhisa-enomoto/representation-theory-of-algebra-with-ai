"""Check the graded Cartan conditions for twists of the dual regular bimodule."""

import argparse
import hashlib
import json
import platform
import re
from itertools import batched, product
from pathlib import Path

import numpy as np
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/openai-homological-counterexample-audit/gamma336-verification.json"
TANG = ROOT / "references/items/hexagon/2611.01451v1/source/extension_counterexample.tex"
OUTPUT = ROOT / "data/gorenstein-symmetry-counterexample/endomorphism-twist-euler-tests.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def matrix_rows(matrix):
    return [[int(entry) for entry in row] for row in matrix.tolist()]


def vertex_matrix(vertex_map):
    matrix = sp.zeros(len(vertex_map))
    for row, column in enumerate(vertex_map):
        matrix[row, column] = 1
    return matrix


def polynomial_conditions(cartan, inverse, vertex):
    size = cartan.rows
    tensor = inverse * vertex.T * cartan.T
    stable_image = tensor**size
    left_tail = (cartan.T - cartan * vertex * tensor) * stable_image
    right_tail = stable_image * (inverse * cartan.T - tensor * vertex)
    return left_tail.is_zero_matrix, right_tail.is_zero_matrix


def five_vertex_case(source):
    assert source["field"] == "Q" and source["vertices"] == list(range(5))
    assert source["convention"] == "right modules over A_left^op; QPA traversal products"
    cartan = sp.Matrix(source["cartan_matrix"]).T
    assert sum(cartan) == source["dimension"] == 336 and cartan.det() == 1
    inverse = cartan.inv()
    counts = {rank: {"tested": 0, "left": 0, "right": 0} for rank in range(1, 6)}
    passing_maps = []
    for vertex_map in product(range(5), repeat=5):
        left, right = polynomial_conditions(cartan, inverse, vertex_matrix(vertex_map))
        group = counts[len(set(vertex_map))]
        group["tested"] += 1
        group["left"] += int(left)
        group["right"] += int(right)
        if left or right:
            passing_maps.append({"map": list(vertex_map), "left": left, "right": right})
    assert passing_maps == [{"map": list(range(5)), "left": True, "right": True}]
    return {"cartan": matrix_rows(cartan), "by_image_size": counts, "passing_maps": passing_maps}


def tang_fibre_cartan(tex):
    labels = [1, 3, 5, 6, 8, 9, 11]
    cartan = sp.zeros(len(labels))
    hilbert = [0] * 5
    simples = tex.split(r"\subsubsection*{The simple $T_{")[1:]
    assert len(simples) == len(labels)
    for part in simples:
        label = int(part.split("}", 1)[0])
        table = part.split(r"\bottomrule\end{longtable}", 1)[0]
        terms = re.findall(r"^(\d+)&\$\(([\d,]+)\)\$", table, re.M)
        assert terms[0] == ("0", str(label))
        for degree, endpoints in terms:
            for endpoint in map(int, endpoints.split(",")):
                cartan[labels.index(label), labels.index(endpoint)] += 1
                hilbert[int(degree)] += 1
    assert hilbert == [7, 24, 42, 40, 16] and cartan.det() == 1
    return labels, cartan


def tang_case(tex):
    labels, cartan = tang_fibre_cartan(tex)
    inverse = cartan.inv()
    # Scaling the Cartan matrix by 3 leaves both vanishing conditions invariant.
    # A nonzero residue certifies integer nonvanishing. Recheck all survivors
    # with unbounded integers. Each modular dot product has seven terms.
    modulus = 1009
    c = np.array(cartan.tolist(), dtype=np.int64) % modulus
    ci = np.array(inverse.tolist(), dtype=np.int64) % modulus
    ident = np.eye(7, dtype=np.int64)
    counts = {rank: {"tested": 0, "left": 0, "right": 0} for rank in range(1, 8)}
    passing_maps = []
    for batch in batched(product(range(7), repeat=7), 2048):
        vertex = ident[np.array(batch)]
        tensor = (ci @ vertex.transpose(0, 2, 1) @ c.T) % modulus
        square = (tensor @ tensor) % modulus
        fourth = (square @ square) % modulus
        seventh = ((fourth @ square) % modulus @ tensor) % modulus
        left_tail = ((c.T - (c @ vertex @ tensor) % modulus) @ seventh) % modulus
        right_tail = (seventh @ ((ci @ c.T - tensor @ vertex) % modulus)) % modulus
        possible = ~(np.any(left_tail, axis=(1, 2)) & np.any(right_tail, axis=(1, 2)))
        for vertex_map, check in zip(batch, possible, strict=True):
            group = counts[len(set(vertex_map))]
            group["tested"] += 1
            if check:
                left, right = polynomial_conditions(cartan, inverse, vertex_matrix(vertex_map))
                group["left"] += int(left)
                group["right"] += int(right)
                if left or right:
                    passing_maps.append({"map": vertex_map, "left": left, "right": right})
    assert sum(g["tested"] for g in counts.values()) == 7**7
    return {
        "vertex_labels": labels,
        "cartan": matrix_rows(3 * cartan),
        "by_image_size": counts,
        "passing_maps_zero_based": passing_maps,
    }


def hereditary_case():
    adjacency = sp.Matrix([[0, 1, 2], [0, 0, 2], [0, 0, 0]])
    cartan = sp.eye(3) + adjacency + adjacency**2
    vertex_map = (0, 0, 1)
    vertex = vertex_matrix(vertex_map)
    tensor = vertex.T * cartan.T * cartan.inv()
    ranks = [(tensor**power).rank() for power in range(1, 4)]
    left, right = polynomial_conditions(cartan, cartan.inv(), vertex)
    assert sum(cartan) == 10 and ranks == [2, 1, 0] and left and right
    return {
        "arrows": matrix_rows(adjacency),
        "cartan": matrix_rows(cartan),
        "vertex_map": vertex_map,
        "left_polynomial": left,
        "right_polynomial": right,
        "left_tensor_on_simple_classes": matrix_rows(tensor),
        "ranks_of_first_three_powers": ranks,
    }


def coupled_phantom_case():
    arrows = sp.Symbol("r")
    old = sp.Matrix([[1, 0, 0], [4, 1, 0], [13, 5, 1]])
    new = sp.Matrix([[1, arrows], [0, 1]])
    first, second, third = (sp.Matrix(v) for v in ([3, 2, 1], [1, 1, 1], [1, 2, 4]))
    restriction = sp.Matrix.vstack(first.T, second.T)
    rows = sp.Matrix.vstack((first + second).T, (second + third).T)
    correction = (rows.T + restriction.T * new.T) * new.inv() * rows
    tensor = (old.T - correction) * old.inv()
    determinant = sp.expand(tensor.det())
    assert determinant == arrows**2 + 5 * arrows + 13
    return {
        "base_cartan": matrix_rows(old),
        "restricted_new_simples": matrix_rows(restriction),
        "off_diagonal_primitive_rows": matrix_rows(rows),
        "number_of_new_arrows": "r >= 1",
        "determinant": str(determinant),
        "tensor_matrix_at_one_arrow": matrix_rows(tensor.subs(arrows, 1)),
    }


def nonsplit_section_case():
    old = sp.Matrix([[1, 0, 0], [4, 1, 0], [13, 5, 1]])
    first, second, third = (sp.Matrix(v) for v in ([3, 2, 1], [1, 1, 1], [1, 2, 4]))
    simple = sp.Matrix([1, 0, 0])
    rows = [
        (1, third + 2 * first, third),
        (3, first, sp.Matrix([3, 2, 0])),
        (1, first, simple),
        (20, second, simple),
    ]
    correction = sp.zeros(3)
    new_dimension = 0
    coefficient_dimension = 0
    for count, source, quotient in rows:
        kernel_dimension = sum(source - quotient)
        new_dimension += count * kernel_dimension**2
        coefficient_dimension += count * kernel_dimension * sum(quotient)
        correction += count * source * quotient.T
    tensor = (old.T - correction) * old.inv()
    dimension = 2 * (sum(old) + new_dimension + coefficient_dimension)
    ranks = [(tensor**i).rank() for i in range(1, 4)]
    assert (new_dimension, coefficient_dimension, dimension) == (252, 144, 842)
    assert tensor**2 == 187 * sp.Matrix([1, 2, 3]) * sp.Matrix([[1, -2, 1]])
    assert ranks == [2, 1, 0]
    return {
        "new_diagonal_dimension": int(new_dimension),
        "off_diagonal_dimension": int(coefficient_dimension),
        "algebra_dimension": int(dimension),
        "tensor_matrix": matrix_rows(tensor),
        "tensor_square": matrix_rows(tensor**2),
        "ranks_of_first_three_powers": ranks,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=INPUT)
    parser.add_argument("--tang", type=Path, default=TANG)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    source = json.loads(args.source.read_text())
    certificate = {
        "field": "Q",
        "source_sha256": digest(args.source),
        "tang_tex_sha256": digest(args.tang),
        "verifier_sha256": digest(Path(__file__)),
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "numpy": np.__version__,
        "five_vertex_base": five_vertex_case(source),
        "tang_base": tang_case(args.tang.read_text()),
        "hereditary_base": hereditary_case(),
        "coupled_liu_shen_base": coupled_phantom_case(),
        "nonsplit_liu_shen_section": nonsplit_section_case(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(args.output)


if __name__ == "__main__":
    main()
