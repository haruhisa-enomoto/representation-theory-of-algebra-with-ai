//! Search a bounded rank-three representation-infinite quiver scope through
//! every non-radical-square-zero monomial radical-cube-zero quotient.

use std::{collections::VecDeque, env, error::Error, fs};

use qpa_core::api::{
    coefficients::Z2,
    prelude::{ArrowSpec, PathAlgebra, PathAlgebraElement, Quiver, QuiverAlgebra, VertexIndex},
};
use qpa_core::{PathAlgebraModule, decompose_module, isomorphic_modules};
use qpa_gbnp::api::{
    modules::{ext_over_algebra, first_syzygy, indec_injective_modules, indec_projective_modules},
    quotients::quotient_by_relations,
};

type Module = PathAlgebraModule<Z2>;

const RANK: usize = 3;
const MAXIMUM_QUADRATIC_PATHS: usize = 11;
const TYPE_BOUND: usize = 32;
const DIMENSION_BOUND: usize = 64;

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index).expect("positive one-based vertex index")
}

fn arrows(code: usize) -> Vec<(usize, usize)> {
    (0..RANK * RANK)
        .filter(|&bit| code & (1 << bit) != 0)
        .map(|bit| (bit / RANK, bit % RANK))
        .collect()
}

fn weakly_connected(edges: &[(usize, usize)]) -> bool {
    let mut seen = [false; RANK];
    let mut queue = VecDeque::from([0_usize]);
    seen[0] = true;
    while let Some(at) = queue.pop_front() {
        for &(source, target) in edges {
            if source == at && !seen[target] {
                seen[target] = true;
                queue.push_back(target);
            }
            if target == at && !seen[source] {
                seen[source] = true;
                queue.push_back(source);
            }
        }
    }
    seen.into_iter().all(|value| value)
}

fn dynkin_component(component: &[usize], graph: &[Vec<usize>]) -> bool {
    let edge_count = component
        .iter()
        .map(|&vertex| graph[vertex].len())
        .sum::<usize>()
        / 2;
    if edge_count + 1 != component.len() {
        return false;
    }
    let branches = component
        .iter()
        .copied()
        .filter(|&vertex| graph[vertex].len() >= 3)
        .collect::<Vec<_>>();
    if branches.is_empty() {
        return component.iter().all(|&vertex| graph[vertex].len() <= 2);
    }
    if branches.len() != 1 || graph[branches[0]].len() != 3 {
        return false;
    }
    let branch = branches[0];
    let mut arms = Vec::new();
    for &first in &graph[branch] {
        let mut previous = branch;
        let mut current = first;
        let mut length = 1_usize;
        loop {
            let next = graph[current]
                .iter()
                .copied()
                .filter(|&vertex| vertex != previous)
                .collect::<Vec<_>>();
            if next.is_empty() {
                break;
            }
            if next.len() != 1 {
                return false;
            }
            previous = current;
            current = next[0];
            length += 1;
        }
        arms.push(length);
    }
    arms.sort_unstable();
    matches!(
        arms.as_slice(),
        [1, 1, _] | [1, 2, 2] | [1, 2, 3] | [1, 2, 4]
    )
}

fn separated_quiver_is_dynkin(edges: &[(usize, usize)]) -> bool {
    let mut graph = vec![Vec::<usize>::new(); 2 * RANK];
    for &(source, target) in edges {
        let right = RANK + target;
        graph[source].push(right);
        graph[right].push(source);
    }
    let mut seen = [false; 2 * RANK];
    for start in 0..2 * RANK {
        if seen[start] {
            continue;
        }
        let mut component = Vec::new();
        let mut queue = VecDeque::from([start]);
        seen[start] = true;
        while let Some(at) = queue.pop_front() {
            component.push(at);
            for &next in &graph[at] {
                if !seen[next] {
                    seen[next] = true;
                    queue.push_back(next);
                }
            }
        }
        if !dynkin_component(&component, &graph) {
            return false;
        }
    }
    true
}

fn quadratic_path_count(edges: &[(usize, usize)]) -> usize {
    edges
        .iter()
        .flat_map(|&(_, middle)| edges.iter().filter(move |&&(source, _)| source == middle))
        .count()
}

fn eligible_quiver_codes() -> Vec<usize> {
    (0_usize..1 << (RANK * RANK))
        .filter(|&code| {
            let edges = arrows(code);
            weakly_connected(&edges)
                && !separated_quiver_is_dynkin(&edges)
                && quadratic_path_count(&edges) <= MAXIMUM_QUADRATIC_PATHS
        })
        .collect()
}

fn build_algebra(
    code: usize,
    quadratic_relation_mask: usize,
) -> Result<(QuiverAlgebra<Z2>, Vec<(usize, usize)>, usize), Box<dyn Error>> {
    let metadata = arrows(code);
    let specifications = metadata
        .iter()
        .map(|&(source, target)| {
            ArrowSpec::named(
                vertex(source + 1),
                vertex(target + 1),
                format!("a{}{}", source + 1, target + 1),
            )
        })
        .collect::<Vec<_>>();
    let parent = PathAlgebra::new(Z2, Quiver::from_indexed(RANK, specifications)?)?;
    let arrow_elements = parent.generators()[RANK..].to_vec();
    let mut quadratics = Vec::<PathAlgebraElement<Z2>>::new();
    for (first_index, &(_, middle)) in metadata.iter().enumerate() {
        for (second_index, &(second_source, _)) in metadata.iter().enumerate() {
            if middle == second_source {
                quadratics
                    .push(arrow_elements[first_index].multiply(&arrow_elements[second_index])?);
            }
        }
    }
    let mut relations = quadratics
        .iter()
        .enumerate()
        .filter(|(index, _)| quadratic_relation_mask & (1 << index) != 0)
        .map(|(_, path)| path.clone())
        .collect::<Vec<_>>();
    for (first_index, &(_, first_target)) in metadata.iter().enumerate() {
        for (second_index, &(second_source, second_target)) in metadata.iter().enumerate() {
            if first_target != second_source {
                continue;
            }
            for (third_index, &(third_source, _)) in metadata.iter().enumerate() {
                if second_target == third_source {
                    relations.push(
                        arrow_elements[first_index]
                            .multiply(&arrow_elements[second_index])?
                            .multiply(&arrow_elements[third_index])?,
                    );
                }
            }
        }
    }
    Ok((
        QuiverAlgebra::Quotient(quotient_by_relations(parent, &relations)?),
        metadata,
        quadratics.len(),
    ))
}

fn indecomposable_summands(module: &Module) -> Result<Vec<Module>, Box<dyn Error>> {
    if module.dimension_vector().iter().sum::<usize>() == 0 {
        Ok(Vec::new())
    } else {
        Ok(decompose_module(module)?)
    }
}

fn push_new_type(types: &mut Vec<Module>, candidate: Module) -> Result<bool, Box<dyn Error>> {
    for existing in types.iter() {
        if candidate.dimension_vector() == existing.dimension_vector()
            && isomorphic_modules(&candidate, existing)?
        {
            return Ok(false);
        }
    }
    types.push(candidate);
    Ok(true)
}

fn syzygy_closure(module: &Module) -> Result<Option<Vec<Module>>, Box<dyn Error>> {
    let first = first_syzygy(module)?;
    if first.dimension_vector().iter().sum::<usize>() > DIMENSION_BOUND {
        return Ok(None);
    }
    let mut types = Vec::new();
    for summand in indecomposable_summands(&first)? {
        push_new_type(&mut types, summand)?;
    }
    let mut position = 0_usize;
    while position < types.len() {
        if types.len() > TYPE_BOUND {
            return Ok(None);
        }
        let next = first_syzygy(&types[position])?;
        if next.dimension_vector().iter().sum::<usize>() > DIMENSION_BOUND {
            return Ok(None);
        }
        for summand in indecomposable_summands(&next)? {
            push_new_type(&mut types, summand)?;
        }
        position += 1;
    }
    Ok(Some(types))
}

fn all_positive_ext_zero(
    source: &Module,
    closure: &[Module],
    target: &Module,
) -> Result<bool, Box<dyn Error>> {
    if ext_over_algebra(source, target)?.dimension() != 0 {
        return Ok(false);
    }
    for syzygy in closure {
        if ext_over_algebra(syzygy, target)?.dimension() != 0 {
            return Ok(false);
        }
    }
    Ok(true)
}

fn mask_indices(mask: usize) -> Vec<usize> {
    (0..RANK)
        .filter(|&index| mask & (1 << index) != 0)
        .collect()
}

fn selected_union_count(
    injective_mask: usize,
    projective_mask: usize,
    overlap: &[Vec<bool>],
) -> usize {
    let injectives = mask_indices(injective_mask);
    let projectives = mask_indices(projective_mask);
    let duplicates = injectives
        .iter()
        .flat_map(|&injective| {
            projectives
                .iter()
                .map(move |&projective| (injective, projective))
        })
        .filter(|&(injective, projective)| overlap[injective][projective])
        .count();
    injectives.len() + projectives.len() - duplicates
}

fn rectangle_zero(injective_mask: usize, projective_mask: usize, matrix: &[Vec<bool>]) -> bool {
    mask_indices(injective_mask).iter().all(|&injective| {
        mask_indices(projective_mask)
            .iter()
            .all(|&projective| matrix[injective][projective])
    })
}

fn parse_string_flag(name: &str) -> Option<String> {
    let arguments = env::args().collect::<Vec<_>>();
    arguments
        .windows(2)
        .find_map(|window| (window[0] == name).then(|| window[1].clone()))
}

fn main() -> Result<(), Box<dyn Error>> {
    let output = parse_string_flag("--output");
    let eligible_codes = eligible_quiver_codes();
    let processed_quivers = eligible_codes.len();
    let mut processed = 0_usize;
    let mut ext1_oversized_algebras = 0_usize;
    let mut unresolved_rectangles = 0_usize;
    let mut candidates = 0_usize;
    println!(
        "CONFIG field=GF(2) side=right rank=3 family=connected_simple_quivers \
         representation_infinite_filter=separated_quiver_non_Dynkin \
         maximum_quadratic_paths={MAXIMUM_QUADRATIC_PATHS} radical_cube_zero=true \
         quadratic_relations=all_monomial_non_radical_square_zero \
         processed_quivers={processed_quivers} type_bound={TYPE_BOUND} \
         dimension_bound={DIMENSION_BOUND}"
    );

    for code in eligible_codes {
        let metadata = arrows(code);
        let quadratic_count = quadratic_path_count(&metadata);
        let radical_square_mask = (1_usize << quadratic_count) - 1;
        for relation_mask in 0_usize..radical_square_mask {
            let (algebra, metadata, built_quadratic_count) = build_algebra(code, relation_mask)?;
            assert_eq!(built_quadratic_count, quadratic_count);
            let projectives = indec_projective_modules(&algebra)?;
            let injectives = indec_injective_modules(&algebra)?;
            let mut ext1_zero = vec![vec![false; RANK]; RANK];
            let mut overlap = vec![vec![false; RANK]; RANK];
            for injective in 0..RANK {
                for projective in 0..RANK {
                    ext1_zero[injective][projective] =
                        ext_over_algebra(&injectives[injective], &projectives[projective])?
                            .dimension()
                            == 0;
                    overlap[injective][projective] = injectives[injective].dimension_vector()
                        == projectives[projective].dimension_vector()
                        && isomorphic_modules(&injectives[injective], &projectives[projective])?;
                }
            }
            let plausible = (1_usize..1 << RANK)
                .flat_map(|injective_mask| {
                    (1_usize..1 << RANK)
                        .map(move |projective_mask| (injective_mask, projective_mask))
                })
                .filter(|&(injective_mask, projective_mask)| {
                    selected_union_count(injective_mask, projective_mask, &overlap) > RANK
                        && rectangle_zero(injective_mask, projective_mask, &ext1_zero)
                })
                .collect::<Vec<_>>();
            processed += 1;
            if processed.is_multiple_of(5000) {
                println!(
                    "PROGRESS processed_algebras={processed} \
                     ext1_oversized_algebras={ext1_oversized_algebras} \
                     unresolved_rectangles={unresolved_rectangles} \
                     candidate_rectangles={candidates}"
                );
            }
            if plausible.is_empty() {
                continue;
            }
            ext1_oversized_algebras += 1;
            let closures = injectives
                .iter()
                .map(syzygy_closure)
                .collect::<Result<Vec<_>, _>>()?;
            let mut all_degree_zero = vec![vec![false; RANK]; RANK];
            for injective in 0..RANK {
                let Some(closure) = &closures[injective] else {
                    continue;
                };
                for projective in 0..RANK {
                    all_degree_zero[injective][projective] = all_positive_ext_zero(
                        &injectives[injective],
                        closure,
                        &projectives[projective],
                    )?;
                }
            }
            for (injective_mask, projective_mask) in plausible {
                if mask_indices(injective_mask)
                    .iter()
                    .any(|&injective| closures[injective].is_none())
                {
                    unresolved_rectangles += 1;
                    println!(
                        "UNRESOLVED code={code} quadratic_paths={quadratic_count} arrows={metadata:?} \
                         relation_mask={relation_mask} \
                         injective_mask={injective_mask:03b} projective_mask={projective_mask:03b}"
                    );
                } else if rectangle_zero(injective_mask, projective_mask, &all_degree_zero) {
                    candidates += 1;
                    println!(
                        "CANDIDATE code={code} quadratic_paths={quadratic_count} arrows={metadata:?} \
                         relation_mask={relation_mask} \
                         injective_mask={injective_mask:03b} projective_mask={projective_mask:03b} \
                         distinct_summands={} ext1_zero={ext1_zero:?} all_degree_zero={all_degree_zero:?}",
                        selected_union_count(injective_mask, projective_mask, &overlap)
                    );
                }
            }
        }
    }
    println!(
        "SUMMARY processed_algebras={processed} ext1_oversized_algebras={ext1_oversized_algebras} \
         unresolved_rectangles={unresolved_rectangles} candidate_rectangles={candidates}"
    );
    if let Some(path) = output {
        fs::write(
            path,
            format!(
                concat!(
                    "{{\n",
                    "  \"schema_version\": 1,\n",
                    "  \"field\": \"GF(2)\",\n",
                    "  \"module_side\": \"right\",\n",
                    "  \"rank\": {},\n",
                    "  \"family\": \"connected monomial radical-cube-zero simple quivers\",\n",
                    "  \"representation_infinite_filter\": \"separated quiver is non-Dynkin\",\n",
                    "  \"maximum_quadratic_paths\": {},\n",
                    "  \"quadratic_relation_scope\": \"every subset except the full set\",\n",
                    "  \"syzygy_type_bound\": {},\n",
                    "  \"syzygy_dimension_bound\": {},\n",
                    "  \"processed_quivers\": {},\n",
                    "  \"processed_algebras\": {},\n",
                    "  \"ext1_oversized_algebras\": {},\n",
                    "  \"unresolved_rectangles\": {},\n",
                    "  \"all_degree_candidate_rectangles\": {}\n",
                    "}}\n"
                ),
                RANK,
                MAXIMUM_QUADRATIC_PATHS,
                TYPE_BOUND,
                DIMENSION_BOUND,
                processed_quivers,
                processed,
                ext1_oversized_algebras,
                unresolved_rectangles,
                candidates
            ),
        )?;
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use std::collections::BTreeMap;

    use super::*;

    #[test]
    fn separated_dynkin_filter_distinguishes_a3_and_affine_cycle() {
        assert!(separated_quiver_is_dynkin(&[(0, 0), (0, 1), (2, 1)]));
        assert!(!separated_quiver_is_dynkin(&[
            (0, 0),
            (0, 1),
            (1, 0),
            (1, 1),
        ]));
    }

    #[test]
    fn eligible_quiver_scope_is_pinned() {
        let codes = eligible_quiver_codes();
        assert_eq!(codes.len(), 75);
        let mut distribution = BTreeMap::<usize, usize>::new();
        for code in codes {
            *distribution
                .entry(quadratic_path_count(&arrows(code)))
                .or_default() += 1;
        }
        assert_eq!(
            distribution,
            BTreeMap::from([(4, 6), (7, 18), (8, 18), (10, 18), (11, 15)])
        );
    }
}
