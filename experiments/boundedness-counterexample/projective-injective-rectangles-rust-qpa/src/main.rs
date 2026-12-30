//! Search rank-three and rank-four radical-square-zero algebras for large direct sums of
//! indecomposable projectives and injectives.
//!
//! For projectives P and injectives I, the only potentially nonzero positive
//! Ext groups among their direct sum are Ext^d(I,P).  A zero rectangle in this
//! matrix whose distinct modules outnumber the simples is therefore a
//! boundedness-conjecture witness.  Syzygy-type closure certifies every degree.

use std::{collections::VecDeque, env, error::Error, fs};

use qpa_core::api::{
    coefficients::{FiniteFieldCore, Z2},
    prelude::{ArrowSpec, PathAlgebra, PathAlgebraElement, Quiver, QuiverAlgebra, VertexIndex},
};
use qpa_core::{PathAlgebraModule, decompose_module, isomorphic_modules};
use qpa_gbnp::api::{
    modules::{ext_over_algebra, first_syzygy, indec_injective_modules, indec_projective_modules},
    quotients::quotient_by_relations,
};

type Module = PathAlgebraModule<Z2>;

#[derive(Clone, Debug)]
struct SyzygyClosure {
    types: Vec<Module>,
}

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index).expect("positive one-based vertex index")
}

fn arrows(code: usize, rank: usize) -> Vec<(usize, usize)> {
    (0..rank * rank)
        .filter(|&bit| code & (1 << bit) != 0)
        .map(|bit| (bit / rank, bit % rank))
        .collect()
}

fn weakly_connected(edges: &[(usize, usize)], rank: usize) -> bool {
    let mut seen = vec![false; rank];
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
    let branch_vertices = component
        .iter()
        .copied()
        .filter(|&vertex| graph[vertex].len() >= 3)
        .collect::<Vec<_>>();
    if branch_vertices.is_empty() {
        return component.iter().all(|&vertex| graph[vertex].len() <= 2);
    }
    if branch_vertices.len() != 1 || graph[branch_vertices[0]].len() != 3 {
        return false;
    }

    let branch = branch_vertices[0];
    let mut arms = Vec::new();
    for &first in &graph[branch] {
        let mut length = 1_usize;
        let mut previous = branch;
        let mut current = first;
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

/// The radical-square-zero criterion: representation-finite exactly when
/// every component of the separated quiver is Dynkin.
fn separated_quiver_is_dynkin(edges: &[(usize, usize)], rank: usize) -> bool {
    let mut graph = vec![Vec::<usize>::new(); 2 * rank];
    for &(source, target) in edges {
        let left = source;
        let right = rank + target;
        graph[left].push(right);
        graph[right].push(left);
    }
    let mut seen = vec![false; 2 * rank];
    for start in 0..2 * rank {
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

fn build_algebra(
    code: usize,
    rank: usize,
) -> Result<(QuiverAlgebra<Z2>, Vec<(usize, usize)>), Box<dyn Error>> {
    let metadata = arrows(code, rank);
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
    let quiver = Quiver::from_indexed(rank, specifications)?;
    let parent = PathAlgebra::new(Z2, quiver)?;
    let generators = parent.generators();
    let arrow_elements = generators[rank..].to_vec();
    let mut relations = Vec::<PathAlgebraElement<Z2>>::new();
    for (first_index, &(_, middle)) in metadata.iter().enumerate() {
        for (second_index, &(second_source, _)) in metadata.iter().enumerate() {
            if middle == second_source {
                relations
                    .push(arrow_elements[first_index].multiply(&arrow_elements[second_index])?);
            }
        }
    }
    let algebra = if relations.is_empty() {
        QuiverAlgebra::Path(parent)
    } else {
        QuiverAlgebra::Quotient(quotient_by_relations(parent, &relations)?)
    };
    Ok((algebra, metadata))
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

fn syzygy_closure(module: &Module) -> Result<SyzygyClosure, Box<dyn Error>> {
    let mut types = Vec::new();
    for summand in indecomposable_summands(&first_syzygy(module)?)? {
        push_new_type(&mut types, summand)?;
    }
    let mut position = 0_usize;
    while position < types.len() {
        if types.len() > 16 {
            return Err("radical-square-zero syzygy closure exceeded 16 types".into());
        }
        for summand in indecomposable_summands(&first_syzygy(&types[position])?)? {
            push_new_type(&mut types, summand)?;
        }
        position += 1;
    }
    Ok(SyzygyClosure { types })
}

fn all_positive_ext_zero(
    source: &Module,
    closure: &SyzygyClosure,
    target: &Module,
) -> Result<bool, Box<dyn Error>> {
    if ext_over_algebra(source, target)?.dimension() != 0 {
        return Ok(false);
    }
    for syzygy in &closure.types {
        if ext_over_algebra(syzygy, target)?.dimension() != 0 {
            return Ok(false);
        }
    }
    Ok(true)
}

fn module_signature(module: &Module) -> String {
    let actions = module
        .arrow_matrices()
        .iter()
        .map(|matrix| {
            let rows = (0..matrix.nrows())
                .map(|row| {
                    matrix
                        .row(row)
                        .iter()
                        .map(|entry| Z2.to_integer(entry).to_string())
                        .collect::<Vec<_>>()
                        .join("")
                })
                .collect::<Vec<_>>()
                .join(",");
            format!("{}x{}:[{}]", matrix.nrows(), matrix.ncols(), rows)
        })
        .collect::<Vec<_>>()
        .join(";");
    format!("dim={:?};actions={actions}", module.dimension_vector())
}

fn mask_indices(mask: usize, rank: usize) -> Vec<usize> {
    (0..rank)
        .filter(|&index| mask & (1 << index) != 0)
        .collect()
}

fn parse_usize_flag(name: &str, default: usize) -> usize {
    let arguments = env::args().collect::<Vec<_>>();
    arguments
        .windows(2)
        .find_map(|window| {
            (window[0] == name)
                .then(|| window[1].parse::<usize>().ok())
                .flatten()
        })
        .unwrap_or(default)
}

fn parse_string_flag(name: &str) -> Option<String> {
    let arguments = env::args().collect::<Vec<_>>();
    arguments
        .windows(2)
        .find_map(|window| (window[0] == name).then(|| window[1].clone()))
}

fn main() -> Result<(), Box<dyn Error>> {
    let rank = parse_usize_flag("--rank", 3);
    let minimum_arrows = parse_usize_flag("--minimum-arrows", 0);
    let maximum_arrows = parse_usize_flag("--maximum-arrows", rank * rank);
    let output = parse_string_flag("--output");
    if !(1..=4).contains(&rank) {
        return Err("this scratch scanner supports ranks one through four".into());
    }
    let mut processed = 0_usize;
    let mut ext1_oversized_algebras = 0_usize;
    let mut candidates = 0_usize;
    let mut maximum_zero_rectangle_union = rank;
    println!(
        "CONFIG field=GF(2) side=right rank={rank} family=connected_radical_square_zero \
         arrow_count={minimum_arrows}..={maximum_arrows} prefilter=separated_quiver_non_Dynkin \
         certificate=finite_indec_syzygy_type_closure"
    );

    for code in 0_usize..(1_usize << (rank * rank)) {
        let edge_list = arrows(code, rank);
        if edge_list.len() < minimum_arrows
            || edge_list.len() > maximum_arrows
            || !weakly_connected(&edge_list, rank)
            || separated_quiver_is_dynkin(&edge_list, rank)
        {
            continue;
        }
        let (algebra, metadata) = build_algebra(code, rank)?;
        let projectives = indec_projective_modules(&algebra)?;
        let injectives = indec_injective_modules(&algebra)?;
        if projectives.len() != rank || injectives.len() != rank {
            return Err(format!("unexpected standard-module count for code {code}").into());
        }
        let mut ext1_zero = vec![vec![false; rank]; rank];
        let mut overlap = vec![vec![false; rank]; rank];
        for injective in 0..rank {
            for projective in 0..rank {
                ext1_zero[injective][projective] =
                    ext_over_algebra(&injectives[injective], &projectives[projective])?.dimension()
                        == 0;
                overlap[injective][projective] = injectives[injective].dimension_vector()
                    == projectives[projective].dimension_vector()
                    && isomorphic_modules(&injectives[injective], &projectives[projective])?;
            }
        }
        processed += 1;
        if processed.is_multiple_of(1000) {
            println!(
                "PROGRESS processed={processed} ext1_oversized_algebras={ext1_oversized_algebras} \
                 certified_candidates={candidates}"
            );
        }

        let mut plausible = Vec::new();
        for injective_mask in 1_usize..(1_usize << rank) {
            for projective_mask in 1_usize..(1_usize << rank) {
                let selected_injectives = mask_indices(injective_mask, rank);
                let selected_projectives = mask_indices(projective_mask, rank);
                if selected_injectives.iter().any(|&injective| {
                    selected_projectives
                        .iter()
                        .any(|&projective| !ext1_zero[injective][projective])
                }) {
                    continue;
                }
                let duplicate_count = selected_injectives
                    .iter()
                    .flat_map(|&injective| {
                        selected_projectives
                            .iter()
                            .map(move |&projective| (injective, projective))
                    })
                    .filter(|&(injective, projective)| overlap[injective][projective])
                    .count();
                let union_count =
                    selected_injectives.len() + selected_projectives.len() - duplicate_count;
                if union_count > rank {
                    plausible.push((injective_mask, projective_mask));
                }
            }
        }
        if plausible.is_empty() {
            continue;
        }
        ext1_oversized_algebras += 1;

        let closures = injectives
            .iter()
            .map(syzygy_closure)
            .collect::<Result<Vec<_>, _>>()?;
        let mut zero = vec![vec![false; rank]; rank];
        for injective in 0..rank {
            for projective in 0..rank {
                zero[injective][projective] = all_positive_ext_zero(
                    &injectives[injective],
                    &closures[injective],
                    &projectives[projective],
                )?;
            }
        }

        for (injective_mask, projective_mask) in plausible {
            let selected_injectives = mask_indices(injective_mask, rank);
            let selected_projectives = mask_indices(projective_mask, rank);
            if selected_injectives.iter().any(|&injective| {
                selected_projectives
                    .iter()
                    .any(|&projective| !zero[injective][projective])
            }) {
                continue;
            }
            let duplicate_count = selected_injectives
                .iter()
                .flat_map(|&injective| {
                    selected_projectives
                        .iter()
                        .map(move |&projective| (injective, projective))
                })
                .filter(|&(injective, projective)| overlap[injective][projective])
                .count();
            let union_count =
                selected_injectives.len() + selected_projectives.len() - duplicate_count;
            maximum_zero_rectangle_union = maximum_zero_rectangle_union.max(union_count);
            if union_count <= rank {
                continue;
            }
            candidates += 1;
            println!(
                "CANDIDATE code={code} arrows={metadata:?} injectives={selected_injectives:?} \
                     projectives={selected_projectives:?} distinct_summands={union_count} \
                     zero_matrix={zero:?} overlap_matrix={overlap:?} syzygy_type_counts={:?}",
                closures
                    .iter()
                    .map(|closure| closure.types.len())
                    .collect::<Vec<_>>()
            );
            for &index in &selected_injectives {
                println!("  I{} {}", index + 1, module_signature(&injectives[index]));
            }
            for &index in &selected_projectives {
                println!("  P{} {}", index + 1, module_signature(&projectives[index]));
            }
        }
    }

    println!(
        "SUMMARY processed_representation_infinite_connected_algebras={processed} \
         ext1_oversized_algebras={ext1_oversized_algebras} candidate_rectangles={candidates} \
         maximum_zero_rectangle_union={maximum_zero_rectangle_union}"
    );
    if let Some(output_path) = output {
        let summary = format!(
            "{{\n  \"schema_version\": 1,\n  \"field\": \"GF(2)\",\n  \"module_side\": \"right\",\n  \
             \"rank\": {rank},\n  \"family\": \"connected radical-square-zero quivers with at most one arrow per ordered vertex pair\",\n  \
             \"minimum_arrows\": {minimum_arrows},\n  \"maximum_arrows\": {maximum_arrows},\n  \
             \"representation_infinite_filter\": \"separated quiver is non-Dynkin\",\n  \
             \"processed_representation_infinite_connected_algebras\": {processed},\n  \
             \"ext1_oversized_algebras\": {ext1_oversized_algebras},\n  \
             \"all_degree_candidate_rectangles\": {candidates},\n  \
             \"maximum_all_degree_zero_rectangle_union\": {maximum_zero_rectangle_union},\n  \
             \"all_degree_certificate\": \"finite closure of indecomposable syzygy types with exact QPA Ext^1 tests\"\n}}\n"
        );
        fs::write(&output_path, summary)?;
        println!("OUTPUT path={output_path}");
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn separated_dynkin_filter_distinguishes_a3_and_affine_cycle() {
        assert!(separated_quiver_is_dynkin(&[(0, 0), (0, 1), (2, 1)], 3));
        assert!(!separated_quiver_is_dynkin(
            &[(0, 0), (0, 1), (1, 0), (1, 1),],
            3
        ));
    }

    #[test]
    fn arrow_code_order_is_stable() {
        assert_eq!(
            arrows((1 << 0) | (1 << 5) | (1 << 7), 3),
            vec![(0, 0), (1, 2), (2, 1)]
        );
    }
}
