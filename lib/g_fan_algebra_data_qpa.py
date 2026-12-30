"""QPA computations of the pairwise generator numbers used in corner data."""


def peirce_generator_numbers(algebra):
    """Return (left, right) generator numbers of e_i A e_j for i != j.

    The algebra is elementary and its vertices order the projectives P_i.
    Hom(P_j,P_i) identifies with e_i A e_j. A minimal left add(P_i)
    approximation of P_j has target P_i to the left generator number;
    a minimal right add(P_j) approximation of P_i has the corresponding
    right generator number of copies of P_j in its source. QPA performs
    these approximations and reads multiplicities from projective tops.
    """
    projectives = algebra.indecomposable_projectives()
    result = {}
    for i, pi in enumerate(projectives):
        for j, pj in enumerate(projectives):
            if i == j:
                continue
            if not pi.dimension_vector[j]:
                result[i, j] = (0, 0)
                continue
            left = pj.minimal_left_add_approximation(pi).range.top().dimension_vector[i]
            right = pj.minimal_right_add_approximation(pi).source.top().dimension_vector[j]
            result[i, j] = (left, right)
    return result
