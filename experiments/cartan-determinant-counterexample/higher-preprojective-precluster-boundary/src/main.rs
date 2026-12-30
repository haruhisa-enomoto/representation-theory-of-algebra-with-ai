//! Exact GF(2) certificate for the smallest tensor higher-preprojective
//! precluster compiler.  The default audit avoids constructing the final
//! 21-vertex endomorphism presentation; pass `--full` to construct it and
//! compute its global dimension.

use std::{collections::BTreeMap, env, fs};

use numerica::domains::{Ring, RingOps, finite_field::Z2, integer::Integer};
use qpa_core::{
    ArrowSpec, DenseMatrix, NamedArrowMatrix, PathAlgebra, PathAlgebraElement, Quiver,
    QuiverAlgebra, StructureConstantsAlgebra, VertexIndex, cokernel_of_module_homomorphism,
    decompose_module_with_multiplicities, hom_over_algebra, isomorphic_modules,
    right_module_over_path_algebra,
};
use qpa_gbnp::{
    algebra_as_quiver_algebra, cartan_matrix, d_tr, end_of_basic_module_as_quiver_algebra,
    ext_over_algebra, first_syzygy, global_dimension_of_algebra, indec_injective_modules,
    indec_projective_modules, injective_envelope, is_projective_module, nth_syzygy,
    quotient_by_relations, simple_modules, tr_d,
};
use serde_json::json;

type Module = qpa_core::PathAlgebraModule<Z2>;

fn a2_two_preprojective(reverse: bool) -> StructureConstantsAlgebra<Z2> {
    // Basis e0,e1,e2,a0,a1,c.  Degree zero is
    // A_2^2 = k(0->1->2)/(a0 a1), while c:2->0 has degree one.
    let dimension = 6;
    let mut products = vec![Z2.zero(); dimension * dimension * dimension];
    let mut set_product = |left: usize, right: usize, output: usize| {
        products[(left * dimension + right) * dimension + output] = Z2.one();
    };
    for vertex in 0..3 {
        set_product(vertex, vertex, vertex);
    }
    let arrows = if reverse {
        [(1, 0), (2, 1), (0, 2)]
    } else {
        [(0, 1), (1, 2), (2, 0)]
    };
    for (local, (source, target)) in arrows.into_iter().enumerate() {
        let arrow = 3 + local;
        set_product(source, arrow, arrow);
        set_product(arrow, target, arrow);
    }
    StructureConstantsAlgebra::new(Z2, dimension, products).unwrap()
}

fn append_new(modules: &mut Vec<Module>, candidate: Module) -> bool {
    if candidate.dimension() == 0
        || modules
            .iter()
            .any(|module| isomorphic_modules(module, &candidate).unwrap())
    {
        return false;
    }
    modules.push(candidate);
    true
}

fn append_new_summands(modules: &mut Vec<Module>, candidate: Module) {
    if candidate.dimension() == 0 {
        return;
    }
    let decomposition = decompose_module_with_multiplicities(&candidate)
        .unwrap()
        .unwrap();
    for summand in decomposition.basic_summands() {
        append_new(modules, summand.clone());
    }
}

fn tau_two(module: &Module) -> Module {
    d_tr(&first_syzygy(module).unwrap()).unwrap()
}

fn tau_two_inverse(module: &Module) -> Module {
    let envelope = injective_envelope(module).unwrap();
    let cosyzygy = cokernel_of_module_homomorphism(&envelope).unwrap();
    tr_d(&cosyzygy).unwrap()
}

fn directional_closure(seeds: Vec<Module>, translate: fn(&Module) -> Module) -> Vec<Module> {
    let mut modules = seeds;
    let mut cursor = 0;
    while cursor < modules.len() {
        let current = modules[cursor].clone();
        append_new_summands(&mut modules, translate(&current));
        cursor += 1;
        assert!(
            modules.len() <= 100,
            "translation closure did not terminate"
        );
    }
    modules
}

fn hom_matrix(modules: &[Module]) -> Vec<Vec<usize>> {
    modules
        .iter()
        .map(|source| {
            modules
                .iter()
                .map(|target| hom_over_algebra(source, target).unwrap().unwrap().len())
                .collect()
        })
        .collect()
}

fn bareiss_determinant(mut matrix: Vec<Vec<i128>>) -> i128 {
    let n = matrix.len();
    if n == 0 {
        return 1;
    }
    let mut sign = 1;
    let mut previous = 1;
    for pivot_index in 0..n - 1 {
        if matrix[pivot_index][pivot_index] == 0 {
            let Some(swap) = (pivot_index + 1..n).find(|&row| matrix[row][pivot_index] != 0) else {
                return 0;
            };
            matrix.swap(pivot_index, swap);
            sign = -sign;
        }
        let pivot = matrix[pivot_index][pivot_index];
        for row in pivot_index + 1..n {
            for column in pivot_index + 1..n {
                matrix[row][column] = (matrix[row][column] * pivot
                    - matrix[row][pivot_index] * matrix[pivot_index][column])
                    / previous;
            }
        }
        previous = pivot;
    }
    sign * matrix[n - 1][n - 1]
}

fn determinant(matrix: &[Vec<usize>]) -> i128 {
    bareiss_determinant(
        matrix
            .iter()
            .map(|row| row.iter().map(|&entry| entry as i128).collect())
            .collect(),
    )
}

fn stable_hom_dimension(source: &Module, target: &Module, projectives: &[Module]) -> usize {
    let homomorphisms = hom_over_algebra(source, target).unwrap().unwrap();
    if homomorphisms.is_empty() {
        return 0;
    }
    let mut factoring_rows = Vec::new();
    for middle in projectives {
        for left in hom_over_algebra(source, middle).unwrap().unwrap() {
            for right in hom_over_algebra(middle, target).unwrap().unwrap() {
                factoring_rows.push(left.compose(&right).unwrap().flat_vertex_matrix_entries());
            }
        }
    }
    let factoring_dimension = if factoring_rows.is_empty() {
        0
    } else {
        DenseMatrix::from_rows(factoring_rows, Z2).unwrap().rank()
    };
    homomorphisms.len() - factoring_dimension
}

struct VertexIdempotentQuotient {
    algebra: QuiverAlgebra<Z2>,
    retained_vertices: Vec<usize>,
    retained_arrows: Vec<usize>,
}

fn vertex_idempotent_quotient(
    algebra: &QuiverAlgebra<Z2>,
    retained_mask: u16,
) -> VertexIdempotentQuotient {
    let retained_vertices = (0..algebra.quiver().number_of_vertices())
        .filter(|&vertex| retained_mask & (1 << vertex) != 0)
        .collect::<Vec<_>>();
    let mut old_to_new_vertex = vec![None; algebra.quiver().number_of_vertices()];
    for (new, &old) in retained_vertices.iter().enumerate() {
        old_to_new_vertex[old] = Some(new);
    }

    let original_arrows = algebra.quiver().arrows().collect::<Vec<_>>();
    let mut retained_arrows = Vec::new();
    let mut old_to_new_arrow = vec![None; original_arrows.len()];
    let mut arrow_specs = Vec::new();
    for (old_arrow, arrow) in original_arrows.iter().enumerate() {
        let old_source = arrow.source().index().get() - 1;
        let old_target = arrow.target().index().get() - 1;
        let (Some(new_source), Some(new_target)) =
            (old_to_new_vertex[old_source], old_to_new_vertex[old_target])
        else {
            continue;
        };
        old_to_new_arrow[old_arrow] = Some(arrow_specs.len());
        retained_arrows.push(old_arrow);
        arrow_specs.push(ArrowSpec::named(
            VertexIndex::new(new_source + 1).unwrap(),
            VertexIndex::new(new_target + 1).unwrap(),
            arrow.name(),
        ));
    }

    let quiver = Quiver::from_indexed(retained_vertices.len(), arrow_specs).unwrap();
    let parent = PathAlgebra::new(Z2, quiver).unwrap();
    let generators = parent.generators().to_vec();
    let mut projected_relations = Vec::<PathAlgebraElement<Z2>>::new();
    for relation in algebra.relations() {
        let mut projected = None::<PathAlgebraElement<Z2>>;
        for relation_term in relation.terms() {
            let walk = relation_term.path().walk().unwrap();
            let Some(mapped_walk) = walk
                .iter()
                .map(|arrow| old_to_new_arrow[arrow.get() - 1])
                .collect::<Option<Vec<_>>>()
            else {
                continue;
            };
            let Some((&first, rest)) = mapped_walk.split_first() else {
                panic!("unexpected length-zero admissible relation");
            };
            let mut term = generators[retained_vertices.len() + first].clone();
            for &arrow in rest {
                term = term
                    .multiply(&generators[retained_vertices.len() + arrow])
                    .unwrap();
            }
            term = term.scale_right(relation_term.coefficient()).unwrap();
            projected = Some(match projected {
                None => term,
                Some(sum) => sum.add(&term).unwrap(),
            });
        }
        if let Some(projected) = projected.filter(|relation| !relation.is_zero()) {
            projected_relations.push(projected);
        }
    }
    let quotient = quotient_by_relations(parent, &projected_relations).unwrap();
    VertexIdempotentQuotient {
        algebra: QuiverAlgebra::Quotient(quotient),
        retained_vertices,
        retained_arrows,
    }
}

fn restrict_supported_module(module: &Module, quotient: &VertexIdempotentQuotient) -> Module {
    let dimensions = quotient
        .retained_vertices
        .iter()
        .map(|&vertex| module.dimension_vector()[vertex])
        .collect::<Vec<_>>();
    let original_arrows = module
        .right_acting_algebra()
        .quiver()
        .arrows()
        .collect::<Vec<_>>();
    let specification = quotient
        .retained_arrows
        .iter()
        .filter_map(|&old_arrow| {
            let arrow = &original_arrows[old_arrow];
            let source = arrow.source().index().get() - 1;
            let target = arrow.target().index().get() - 1;
            (module.dimension_vector()[source] != 0 && module.dimension_vector()[target] != 0).then(
                || NamedArrowMatrix::new(arrow.name(), module.arrow_matrices()[old_arrow].clone()),
            )
        })
        .collect::<Vec<_>>();
    right_module_over_path_algebra(quotient.algebra.clone(), dimensions, &specification)
        .unwrap()
        .unwrap()
}

fn is_two_precluster(modules: &[Module]) -> bool {
    let algebra = modules[0].right_acting_algebra();
    let contains = |module: &Module| {
        modules
            .iter()
            .any(|candidate| isomorphic_modules(candidate, module).unwrap())
    };
    if !indec_projective_modules(algebra)
        .unwrap()
        .iter()
        .all(contains)
        || !indec_injective_modules(algebra)
            .unwrap()
            .iter()
            .all(contains)
    {
        return false;
    }
    if modules.iter().any(|source| {
        modules
            .iter()
            .any(|target| ext_over_algebra(source, target).unwrap().dimension() != 0)
    }) {
        return false;
    }
    modules.iter().all(|module| {
        [tau_two(module), tau_two_inverse(module)]
            .into_iter()
            .all(|translated| {
                translated.dimension() == 0
                    || decompose_module_with_multiplicities(&translated)
                        .unwrap()
                        .unwrap()
                        .basic_summands()
                        .iter()
                        .all(contains)
            })
    })
}

fn boundary_idempotent_scan(
    algebra: &QuiverAlgebra<Z2>,
    precluster: &[Module],
) -> Vec<serde_json::Value> {
    let vertex_count = algebra.quiver().number_of_vertices();
    (1_u16..(1_u16 << vertex_count))
        .filter_map(|retained_mask| {
            let quotient = vertex_idempotent_quotient(algebra, retained_mask);
            let mut candidate = Vec::new();
            for module in precluster.iter().filter(|module| {
                module
                    .dimension_vector()
                    .iter()
                    .enumerate()
                    .all(|(vertex, &dimension)| {
                        retained_mask & (1 << vertex) != 0 || dimension == 0
                    })
            }) {
                append_new(&mut candidate, restrict_supported_module(module, &quotient));
            }
            if candidate.is_empty() || !is_two_precluster(&candidate) {
                return None;
            }
            let quotient_dimension = quotient
                .algebra
                .as_quotient()
                .unwrap()
                .canonical_basis()
                .unwrap()
                .unwrap()
                .len();
            let candidate_hom_matrix = hom_matrix(&candidate);
            Some(json!({
                "retained_mask": retained_mask,
                "retained_vertices": quotient.retained_vertices.iter().map(|vertex| vertex + 1).collect::<Vec<_>>(),
                "deleted_vertices": (0..vertex_count).filter(|vertex| retained_mask & (1 << vertex) == 0).map(|vertex| vertex + 1).collect::<Vec<_>>(),
                "quotient_dimension": quotient_dimension,
                "precluster_count": candidate.len(),
                "precluster_dimensions": candidate.iter().map(Module::dimension).collect::<Vec<_>>(),
                "hom_matrix": candidate_hom_matrix,
                "hom_determinant": determinant(&hom_matrix(&candidate)).to_string(),
            }))
        })
        .collect()
}

fn main() {
    let arguments = env::args().skip(1).collect::<Vec<_>>();
    let full = arguments.iter().any(|argument| argument == "--full");
    let boundary = arguments.iter().any(|argument| argument == "--boundary");
    let output_path = arguments
        .windows(2)
        .find(|pair| pair[0] == "--output")
        .map(|pair| pair[1].clone());
    let opposite_factor = a2_two_preprojective(true);
    let plain_factor = a2_two_preprojective(false);
    let degree_ranges = [0..5, 5..6];

    // Gamma is the diagonal/Segre product direct_sum_i R_i^op tensor R_i.
    let mut basis = Vec::new();
    let mut basis_index = BTreeMap::new();
    for (degree, range) in degree_ranges.iter().enumerate() {
        for left in range.clone() {
            for right in range.clone() {
                basis_index.insert((degree, left, right), basis.len());
                basis.push((degree, left, right));
            }
        }
    }
    let dimension = basis.len();
    let mut products = vec![Z2.zero(); dimension * dimension * dimension];
    for (left_index, &(left_degree, left_op, left_plain)) in basis.iter().enumerate() {
        for (right_index, &(right_degree, right_op, right_plain)) in basis.iter().enumerate() {
            let output_degree = left_degree + right_degree;
            let Some(output_range) = degree_ranges.get(output_degree) else {
                continue;
            };
            let opposite_product = opposite_factor.basis_product(left_op, right_op);
            let plain_product = plain_factor.basis_product(left_plain, right_plain);
            for output_op in output_range.clone() {
                if Z2.is_zero(&opposite_product[output_op]) {
                    continue;
                }
                for output_plain in output_range.clone() {
                    if Z2.is_zero(&plain_product[output_plain]) {
                        continue;
                    }
                    let output_index = basis_index[&(output_degree, output_op, output_plain)];
                    let scalar = Z2.mul(&opposite_product[output_op], &plain_product[output_plain]);
                    let index = (left_index * dimension + right_index) * dimension + output_index;
                    Z2.add_assign(&mut products[index], &scalar);
                }
            }
        }
    }

    let diagonal = StructureConstantsAlgebra::new(Z2, dimension, products).unwrap();
    let ambient_conversion = algebra_as_quiver_algebra(&diagonal).unwrap();
    let ambient = ambient_conversion.algebra();
    let ambient_dimension = ambient
        .as_quotient()
        .unwrap()
        .canonical_basis()
        .unwrap()
        .unwrap()
        .len();
    assert_eq!(ambient_dimension, 26);
    assert_eq!(ambient.quiver().number_of_vertices(), 9);
    assert_eq!(ambient.quiver().number_of_arrows(), 13);
    assert_eq!(ambient_conversion.loewy_length(), 3);

    // The minimal 2-precluster closure C = P_2 join I_2.
    let mut precluster =
        directional_closure(indec_projective_modules(ambient).unwrap(), tau_two_inverse);
    for injective in directional_closure(indec_injective_modules(ambient).unwrap(), tau_two) {
        append_new(&mut precluster, injective);
    }
    assert_eq!(precluster.len(), 15);
    for source in &precluster {
        for target in &precluster {
            assert_eq!(ext_over_algebra(source, target).unwrap().dimension(), 0);
        }
        for translated in [tau_two(source), tau_two_inverse(source)] {
            if translated.dimension() == 0 {
                continue;
            }
            let decomposition = decompose_module_with_multiplicities(&translated)
                .unwrap()
                .unwrap();
            for summand in decomposition.basic_summands() {
                assert!(
                    precluster
                        .iter()
                        .any(|candidate| isomorphic_modules(candidate, summand).unwrap())
                );
            }
        }
    }
    let precluster_hom_determinant = determinant(&hom_matrix(&precluster));
    assert_eq!(precluster_hom_determinant, 0);

    if boundary {
        let valid_quotients = boundary_idempotent_scan(ambient, &precluster);
        assert_eq!(valid_quotients.len(), 4);
        assert_eq!(
            valid_quotients
                .iter()
                .map(|entry| entry["retained_mask"].as_u64().unwrap())
                .collect::<Vec<_>>(),
            [1, 256, 257, 511]
        );
        let output = json!({
            "field": "GF(2)",
            "module_side": "right",
            "ambient_vertices": ambient.quiver().number_of_vertices(),
            "tested_nonempty_vertex_quotients": (1 << ambient.quiver().number_of_vertices()) - 1,
            "inherited_precluster_count": precluster.len(),
            "valid_inherited_precluster_quotient_count": valid_quotients.len(),
            "valid_inherited_precluster_quotients": valid_quotients,
        });
        let serialized = serde_json::to_string_pretty(&output).unwrap();
        if let Some(path) = output_path.as_ref() {
            fs::write(path, format!("{serialized}\n")).unwrap();
        }
        println!("{serialized}");
        return;
    }

    let end_conversion = end_of_basic_module_as_quiver_algebra(&precluster).unwrap();
    assert!(!end_conversion.relations_may_be_incomplete());
    let end = end_conversion.algebra();
    let end_dimension = end
        .as_quotient()
        .unwrap()
        .canonical_basis()
        .unwrap()
        .unwrap()
        .len();
    assert_eq!(end_dimension, 48);
    assert_eq!(end.quiver().number_of_vertices(), 15);
    assert_eq!(end.quiver().number_of_arrows(), 24);
    assert_eq!(end_conversion.search_bound(), 3);

    // For an algebra of self-injective dimension <=3, third syzygies of the
    // simples generate the singularity category.  Collect their nonprojective
    // indecomposable summands and close under Omega.
    let simples = simple_modules(end).unwrap();
    assert_eq!(simples.len(), 15);
    let mut cm_atoms = Vec::new();
    let mut simple_third_syzygy_atom_positions = Vec::new();
    for simple in &simples {
        let third = nth_syzygy(simple, &Integer::from(3)).unwrap();
        let decomposition = decompose_module_with_multiplicities(&third)
            .unwrap()
            .unwrap();
        let mut positions = Vec::new();
        for (summand, &multiplicity) in decomposition
            .basic_summands()
            .iter()
            .zip(decomposition.multiplicities())
        {
            assert_eq!(multiplicity, 1);
            assert!(!is_projective_module(summand).unwrap());
            append_new(&mut cm_atoms, summand.clone());
            positions.push(
                cm_atoms
                    .iter()
                    .position(|candidate| isomorphic_modules(candidate, summand).unwrap())
                    .unwrap(),
            );
        }
        assert_eq!(positions.len(), 1);
        simple_third_syzygy_atom_positions.push(positions[0]);
    }
    let mut cursor = 0;
    while cursor < cm_atoms.len() {
        let syzygy = first_syzygy(&cm_atoms[cursor]).unwrap();
        let decomposition = decompose_module_with_multiplicities(&syzygy)
            .unwrap()
            .unwrap();
        for summand in decomposition.basic_summands() {
            if !is_projective_module(summand).unwrap() {
                append_new(&mut cm_atoms, summand.clone());
            }
        }
        cursor += 1;
        assert!(cm_atoms.len() <= 100, "CM syzygy closure did not terminate");
    }
    assert_eq!(cm_atoms.len(), 6);

    let projectives = indec_projective_modules(end).unwrap();
    assert_eq!(projectives.len(), 15);
    let stable_hom = cm_atoms
        .iter()
        .map(|source| {
            cm_atoms
                .iter()
                .map(|target| stable_hom_dimension(source, target, &projectives))
                .collect::<Vec<_>>()
        })
        .collect::<Vec<_>>();
    let identity_six = (0..6)
        .map(|row| (0..6).map(|column| usize::from(row == column)).collect())
        .collect::<Vec<Vec<_>>>();
    assert_eq!(stable_hom, identity_six);

    let syzygy_positions = cm_atoms
        .iter()
        .map(|module| {
            let syzygy = first_syzygy(module).unwrap();
            let decomposition = decompose_module_with_multiplicities(&syzygy)
                .unwrap()
                .unwrap();
            assert_eq!(decomposition.basic_summands().len(), 1);
            assert_eq!(decomposition.multiplicities(), &[1]);
            let summand = &decomposition.basic_summands()[0];
            assert!(!is_projective_module(summand).unwrap());
            cm_atoms
                .iter()
                .position(|candidate| isomorphic_modules(candidate, summand).unwrap())
                .unwrap()
        })
        .collect::<Vec<_>>();
    assert_eq!(syzygy_positions, [1, 2, 5, 0, 3, 4]);

    let mut cm_generator = projectives.clone();
    cm_generator.extend(cm_atoms.iter().cloned());
    let cm_hom_determinant = determinant(&hom_matrix(&cm_generator));
    assert_eq!(cm_hom_determinant, 1);

    let mut output = json!({
        "field": "GF(2)",
        "module_side": "right",
        "ambient": {
            "description": "diagonal product of Pi_3(A_2^2)^op and Pi_3(A_2^2)",
            "dimension": ambient_dimension,
            "vertices": ambient.quiver().number_of_vertices(),
            "arrows": ambient.quiver().number_of_arrows(),
            "loewy_length": ambient_conversion.loewy_length(),
        },
        "precluster": {
            "count": precluster.len(),
            "hom_determinant": precluster_hom_determinant.to_string(),
            "endomorphism_dimension": end_dimension,
            "endomorphism_vertices": end.quiver().number_of_vertices(),
            "endomorphism_arrows": end.quiver().number_of_arrows(),
            "relation_search_bound": end_conversion.search_bound(),
        },
        "cm_boundary": {
            "projective_count": projectives.len(),
            "nonprojective_count": cm_atoms.len(),
            "nonprojective_dimension_vectors": cm_atoms.iter().map(Module::dimension_vector).collect::<Vec<_>>(),
            "simple_third_syzygy_atom_positions": simple_third_syzygy_atom_positions,
            "stable_hom_matrix": stable_hom,
            "syzygy_positions": syzygy_positions,
            "generator_hom_determinant": cm_hom_determinant.to_string(),
        },
        "full_audit_requested": full,
    });

    if full {
        let cm_auslander_conversion = end_of_basic_module_as_quiver_algebra(&cm_generator).unwrap();
        assert!(!cm_auslander_conversion.relations_may_be_incomplete());
        let cm_auslander = cm_auslander_conversion.algebra();
        let cm_auslander_dimension = cm_auslander
            .as_quotient()
            .unwrap()
            .canonical_basis()
            .unwrap()
            .unwrap()
            .len();
        let cm_auslander_cartan = cartan_matrix(cm_auslander).unwrap().unwrap();
        let cm_auslander_cartan_determinant = determinant(&cm_auslander_cartan);
        let cm_auslander_global_dimension = global_dimension_of_algebra(cm_auslander, 6)
            .unwrap()
            .unwrap();
        assert_eq!(cm_auslander_dimension, 111);
        assert_eq!(cm_auslander.quiver().number_of_vertices(), 21);
        assert_eq!(cm_auslander.quiver().number_of_arrows(), 30);
        assert_eq!(cm_auslander_cartan_determinant, 1);
        assert_eq!(format!("{cm_auslander_global_dimension:?}"), "Finite(3)");
        output["cm_auslander"] = json!({
            "dimension": cm_auslander_dimension,
            "vertices": cm_auslander.quiver().number_of_vertices(),
            "arrows": cm_auslander.quiver().number_of_arrows(),
            "cartan_matrix": cm_auslander_cartan,
            "cartan_determinant": cm_auslander_cartan_determinant.to_string(),
            "global_dimension_through_6": format!("{cm_auslander_global_dimension:?}"),
            "relation_search_bound": cm_auslander_conversion.search_bound(),
        });
    }

    let serialized = serde_json::to_string_pretty(&output).unwrap();
    if let Some(path) = output_path {
        fs::write(path, format!("{serialized}\n")).unwrap();
    }
    println!("{serialized}");
}
