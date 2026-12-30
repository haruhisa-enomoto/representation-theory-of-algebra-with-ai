"""Read and transport the numerical rank-three data in AHIKM Paper III."""

from itertools import permutations
from pathlib import Path
import re

PAIRS = tuple((i, j) for i in range(3) for j in range(3) if i != j)
PAIR_INDEX = {p: i for i, p in enumerate(PAIRS)}
CODES = frozenset(("000", "110", "120", "210", "111", "121", "211"))


def parse_numerical_matrix(text):
    text = "\n".join(line.split("%", 1)[0] for line in text.splitlines())
    matrices = re.findall(r"\\begin\{bmatrix\}(.*?)\\end\{bmatrix\}", text, re.S)
    matches = [tuple(re.findall(r"\b[012]{3}\b", m)) for m in matrices]
    matches = [m for m in matches if len(m) == 6 and set(m) <= CODES]
    if len(matches) != 1:
        raise ValueError("Expected exactly one six-entry rank-three numerical matrix")
    return matches[0]


def read_numerical_table(source):
    """Keep the source's coordinate labels; do not canonicalize the data."""
    result = {}
    for path in (Path(source) / "Tables/Figures_61alg_poly").glob("poly*.tex"):
        number = int(re.search(r"poly(\d+)v", path.name).group(1))
        if number in result:
            raise ValueError("Duplicate source table number")
        result[number] = parse_numerical_matrix(path.read_text())
    if set(result) != set(range(1, 62)):
        raise ValueError("Source table does not contain exactly entries 1 through 61")
    return result


def transform_numerical_data(data, permutation, sign=1):
    """Old coordinates in new order; opposite transposes and exchanges l,r."""
    if sorted(permutation) != [0, 1, 2] or sign not in (-1, 1):
        raise ValueError("Invalid rank-three coordinate symmetry")
    if len(data) != 6 or not set(data) <= CODES:
        raise ValueError("Invalid rank-three numerical datum")
    if sign == 1:
        return tuple(data[PAIR_INDEX[permutation[i], permutation[j]]] for i, j in PAIRS)
    return tuple((lambda d: d[1]+d[0]+d[2])(data[PAIR_INDEX[permutation[j], permutation[i]]]) for i, j in PAIRS)


def labelled_data_from_fans(source_rows, table):
    """Certify that the table's equivariant fan-to-datum map is a bijection."""
    from lib.g_fan_geometry import transform

    result = {}
    for row in source_rows:
        fan = tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))
        datum = table[row["source_table_number"]]
        for p in permutations(range(3)):
            for sign in (-1, 1):
                image = transform(fan, p, sign)
                data_image = transform_numerical_data(datum, p, sign)
                if image in result and result[image] != data_image:
                    raise ValueError("A labelled fan has two different source numerical data")
                result[image] = data_image
    if len(set(result.values())) != len(result):
        raise ValueError("A numerical datum has two different source fans")
    return result
