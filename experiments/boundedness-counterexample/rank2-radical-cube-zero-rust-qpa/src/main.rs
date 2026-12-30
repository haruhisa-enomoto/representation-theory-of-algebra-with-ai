//! Search a representation-infinite rank-two radical-cube-zero quadratic family.
//!
//! The fixed quiver has loops `u`, `v` and arrows `a:1->2`, `b:2->1`.
//! Candidate algebras kill every cubic path and use arbitrary uniform
//! quadratic relation subspaces. QPA performs quotient, module,
//! decomposition, syzygy, isomorphism, and Ext computations. All-degree
//! vanishing is certified by a finite closure of indecomposable syzygy types.

use std::{
    env,
    error::Error,
    fs,
    io::{self, Write},
};

use qpa_core::api::{
    coefficients::{FiniteFieldCore, Integer, Z2},
    prelude::{
        AlgebraDimension, ArrowSpec, PathAlgebra, PathAlgebraElement, Quiver, QuiverAlgebra,
        VertexIndex,
    },
};
use qpa_core::{PathAlgebraModule, decompose_module, isomorphic_modules};
use qpa_gbnp::{
    all_indec_modules_of_length_at_most,
    api::{
        modules::{ext_over_algebra, first_syzygy},
        quotients::{quotient_by_relations, quotient_dimension},
    },
};

type Module = PathAlgebraModule<Z2>;

#[derive(Clone, Debug)]
struct ArrowData {
    label: &'static str,
    source: usize,
    target: usize,
    element: PathAlgebraElement<Z2>,
}

#[derive(Clone, Debug)]
struct QuadraticPath {
    label: String,
    first: usize,
    second: usize,
    element: PathAlgebraElement<Z2>,
}

#[derive(Clone, Debug)]
struct SyzygyClosure {
    types: Vec<Module>,
}

#[derive(Clone, Debug)]
enum SelfCheck {
    Rejected,
    Unresolved { types: usize },
    Certified(SyzygyClosure),
}

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index).expect("positive one-based vertex index")
}

fn fixed_parent() -> Result<(PathAlgebra<Z2>, Vec<ArrowData>), Box<dyn Error>> {
    let quiver = Quiver::from_indexed(
        2,
        vec![
            ArrowSpec::named(vertex(1), vertex(1), "u"),
            ArrowSpec::named(vertex(2), vertex(2), "v"),
            ArrowSpec::named(vertex(1), vertex(2), "a"),
            ArrowSpec::named(vertex(2), vertex(1), "b"),
        ],
    )?;
    let parent = PathAlgebra::new(Z2, quiver)?;
    let generators = parent.generators();
    let metadata = [("u", 1, 1), ("v", 2, 2), ("a", 1, 2), ("b", 2, 1)];
    let arrows = metadata
        .into_iter()
        .enumerate()
        .map(|(index, (label, source, target))| ArrowData {
            label,
            source,
            target,
            element: generators[index + 2].clone(),
        })
        .collect();
    Ok((parent, arrows))
}

fn quadratic_paths(arrows: &[ArrowData]) -> Result<Vec<QuadraticPath>, Box<dyn Error>> {
    let mut paths = Vec::new();
    for (first_index, first) in arrows.iter().enumerate() {
        for (second_index, second) in arrows.iter().enumerate() {
            if first.target == second.source {
                paths.push(QuadraticPath {
                    label: format!("{}{}", first.label, second.label),
                    first: first_index,
                    second: second_index,
                    element: first.element.multiply(&second.element)?,
                });
            }
        }
    }
    Ok(paths)
}

fn cubic_relations(arrows: &[ArrowData]) -> Result<Vec<PathAlgebraElement<Z2>>, Box<dyn Error>> {
    let mut relations = Vec::new();
    for first in arrows {
        for second in arrows {
            if first.target != second.source {
                continue;
            }
            for third in arrows {
                if second.target == third.source {
                    relations.push(
                        first
                            .element
                            .multiply(&second.element)?
                            .multiply(&third.element)?,
                    );
                }
            }
        }
    }
    Ok(relations)
}

fn relation_subspace_choices(minimum: usize, maximum: usize) -> Vec<[u8; 4]> {
    let quotient_dimension = |choice: u8| match choice {
        0 => 0,
        1..=3 => 1,
        4 => 2,
        _ => unreachable!("base-five relation choice"),
    };
    let mut results = Vec::new();
    for code in 0_usize..625 {
        let mut remaining = code;
        let mut choices = [0_u8; 4];
        for choice in &mut choices {
            *choice = (remaining % 5) as u8;
            remaining /= 5;
        }
        let dimension = choices
            .iter()
            .map(|&choice| quotient_dimension(choice))
            .sum::<usize>();
        if minimum <= dimension && dimension <= maximum {
            results.push(choices);
        }
    }
    results
}

fn build_algebra(
    choices: [u8; 4],
) -> Result<(QuiverAlgebra<Z2>, Vec<String>, usize), Box<dyn Error>> {
    let (parent, arrows) = fixed_parent()?;
    let quadratics = quadratic_paths(&arrows)?;
    let groups = [[0_usize, 5_usize], [1, 4], [3, 6], [2, 7]];
    let mut relations = Vec::new();
    let mut descriptions = Vec::new();
    let mut quotient_quadratic_dimension = 0_usize;
    for (group, &choice) in groups.iter().zip(&choices) {
        let first = &quadratics[group[0]];
        let second = &quadratics[group[1]];
        match choice {
            0 => {
                relations.push(first.element.clone());
                relations.push(second.element.clone());
                descriptions.push(format!("{}=0,{}=0", first.label, second.label));
            }
            1 => {
                relations.push(first.element.clone());
                quotient_quadratic_dimension += 1;
                descriptions.push(format!("{}=0", first.label));
            }
            2 => {
                relations.push(second.element.clone());
                quotient_quadratic_dimension += 1;
                descriptions.push(format!("{}=0", second.label));
            }
            3 => {
                relations.push(first.element.add(&second.element)?);
                quotient_quadratic_dimension += 1;
                descriptions.push(format!("{}+{}=0", first.label, second.label));
            }
            4 => {
                quotient_quadratic_dimension += 2;
                descriptions.push(format!("{},{} free", first.label, second.label));
            }
            _ => unreachable!("base-five relation choice"),
        }
    }
    relations.extend(cubic_relations(&arrows)?);
    Ok((
        QuiverAlgebra::Quotient(quotient_by_relations(parent, &relations)?),
        descriptions,
        quotient_quadratic_dimension,
    ))
}

fn push_new_type(
    types: &mut Vec<Module>,
    candidate: Module,
    type_bound: usize,
) -> Result<bool, Box<dyn Error>> {
    for existing in types.iter() {
        if candidate.dimension_vector() == existing.dimension_vector()
            && isomorphic_modules(&candidate, existing)?
        {
            return Ok(true);
        }
    }
    if types.len() >= type_bound {
        return Ok(false);
    }
    types.push(candidate);
    Ok(true)
}

fn indecomposable_summands(module: &Module) -> Result<Vec<Module>, Box<dyn Error>> {
    if module.dimension_vector().iter().sum::<usize>() == 0 {
        Ok(Vec::new())
    } else {
        Ok(decompose_module(module)?)
    }
}

fn self_orthogonal_closure(
    module: &Module,
    type_bound: usize,
) -> Result<SelfCheck, Box<dyn Error>> {
    if ext_over_algebra(module, module)?.dimension() != 0 {
        return Ok(SelfCheck::Rejected);
    }
    let first = first_syzygy(module)?;
    let mut types = Vec::new();
    for summand in indecomposable_summands(&first)? {
        if !push_new_type(&mut types, summand, type_bound)? {
            return Ok(SelfCheck::Unresolved { types: types.len() });
        }
    }
    let mut position = 0_usize;
    while position < types.len() {
        if ext_over_algebra(&types[position], module)?.dimension() != 0 {
            return Ok(SelfCheck::Rejected);
        }
        let next = first_syzygy(&types[position])?;
        for summand in indecomposable_summands(&next)? {
            if !push_new_type(&mut types, summand, type_bound)? {
                return Ok(SelfCheck::Unresolved { types: types.len() });
            }
        }
        position += 1;
    }
    Ok(SelfCheck::Certified(SyzygyClosure { types }))
}

fn orthogonal_using_closure(
    source: &Module,
    closure: &SyzygyClosure,
    target: &Module,
) -> Result<bool, Box<dyn Error>> {
    if ext_over_algebra(source, target)?.dimension() != 0 {
        return Ok(false);
    }
    for syzygy_type in &closure.types {
        if ext_over_algebra(syzygy_type, target)?.dimension() != 0 {
            return Ok(false);
        }
    }
    Ok(true)
}

fn module_signature(module: &Module) -> String {
    let matrices = module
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
    format!("dim={:?};actions={matrices}", module.dimension_vector())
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

fn has_flag(name: &str) -> bool {
    env::args().any(|argument| argument == name)
}

fn decode_relation_choices(encoded: &str) -> Result<[u8; 4], String> {
    let digits = encoded
        .bytes()
        .map(|byte| byte.checked_sub(b'0').filter(|&digit| digit <= 4))
        .collect::<Option<Vec<_>>>()
        .ok_or_else(|| "relation choices must contain four base-five digits".to_owned())?;
    digits
        .try_into()
        .map_err(|_| "relation choices must contain four base-five digits".to_owned())
}

fn parse_relation_choices_flag(name: &str) -> Result<Option<[u8; 4]>, Box<dyn Error>> {
    parse_string_flag(name)
        .map(|encoded| decode_relation_choices(&encoded).map_err(Into::into))
        .transpose()
}

fn parse_hex_u16_flag(name: &str) -> Result<Option<u16>, Box<dyn Error>> {
    parse_string_flag(name)
        .map(|encoded| {
            u16::from_str_radix(encoded.trim_start_matches("0x"), 16)
                .map_err(|_| format!("{name} must be a hexadecimal integer").into())
        })
        .transpose()
}

fn parse_hex_u16_list_flag(name: &str) -> Result<Option<Vec<u16>>, Box<dyn Error>> {
    parse_string_flag(name)
        .map(|encoded| {
            encoded
                .split(',')
                .map(|item| {
                    u16::from_str_radix(item.trim().trim_start_matches("0x"), 16)
                        .map_err(|_| format!("{name} must be a comma-separated hexadecimal list"))
                })
                .collect::<Result<Vec<_>, _>>()
                .map_err(Into::into)
        })
        .transpose()
}

fn kronecker_return_parent(
    forward_arrow_count: usize,
) -> Result<(PathAlgebra<Z2>, Vec<ArrowData>), Box<dyn Error>> {
    let forward_labels = match forward_arrow_count {
        2 => vec!["a", "b"],
        3 => vec!["a", "b", "d"],
        _ => return Err("the supported forward-arrow count is two or three".into()),
    };
    let mut specifications = forward_labels
        .iter()
        .map(|label| ArrowSpec::named(vertex(1), vertex(2), *label))
        .collect::<Vec<_>>();
    specifications.push(ArrowSpec::named(vertex(2), vertex(1), "c"));
    let quiver = Quiver::from_indexed(2, specifications)?;
    let parent = PathAlgebra::new(Z2, quiver)?;
    let generators = parent.generators();
    let mut metadata = forward_labels
        .into_iter()
        .map(|label| (label, 1_usize, 2_usize))
        .collect::<Vec<_>>();
    metadata.push(("c", 2, 1));
    let arrows = metadata
        .into_iter()
        .enumerate()
        .map(|(index, (label, source, target))| ArrowData {
            label,
            source,
            target,
            element: generators[index + 2].clone(),
        })
        .collect();
    Ok((parent, arrows))
}

fn build_kronecker_return_algebra(
    forward_arrow_count: usize,
    relation_mask: u16,
) -> Result<(QuiverAlgebra<Z2>, Vec<String>, usize), Box<dyn Error>> {
    let (parent, arrows) = kronecker_return_parent(forward_arrow_count)?;
    let quadratics = quadratic_paths(&arrows)?;
    if relation_mask >= (1_u16 << quadratics.len()) {
        return Err("the Kronecker-return relation mask has too many bits".into());
    }
    let mut relations = Vec::new();
    let mut descriptions = Vec::new();
    for (index, path) in quadratics.iter().enumerate() {
        if relation_mask & (1 << index) != 0 {
            relations.push(path.element.clone());
            descriptions.push(format!("{}=0", path.label));
        }
    }
    relations.extend(cubic_relations(&arrows)?);
    let quotient_quadratic_dimension =
        quadratics.len() - usize::try_from(relation_mask.count_ones())?;
    Ok((
        QuiverAlgebra::Quotient(quotient_by_relations(parent, &relations)?),
        descriptions,
        quotient_quadratic_dimension,
    ))
}

fn kronecker_return_orbit_key(forward_arrow_count: usize, relation_mask: u16) -> (u32, u32, u32) {
    let coordinate_mask = (1_u16 << forward_arrow_count) - 1;
    let first = relation_mask & coordinate_mask;
    let second = (relation_mask >> forward_arrow_count) & coordinate_mask;
    (
        first.count_ones(),
        second.count_ones(),
        (first & second).count_ones(),
    )
}

fn kronecker_return_orbit_representatives(forward_arrow_count: usize) -> Vec<u16> {
    let relation_count = 2 * forward_arrow_count;
    let mut keys = Vec::new();
    (0_u16..(1_u16 << relation_count))
        .filter(|mask| {
            let key = kronecker_return_orbit_key(forward_arrow_count, *mask);
            if keys.contains(&key) {
                false
            } else {
                keys.push(key);
                true
            }
        })
        .collect()
}

fn run_kronecker_return_search(
    max_module_dimension: usize,
    type_bound: usize,
    candidate_limit: usize,
    verbose: usize,
    output: Option<String>,
    forward_arrow_count: usize,
    selected_masks: Option<Vec<u16>>,
    orbit_representatives: bool,
) -> Result<(), Box<dyn Error>> {
    let (_, arrows) = kronecker_return_parent(forward_arrow_count)?;
    let quadratics = quadratic_paths(&arrows)?;
    let mut masks = (0_u16..(1_u16 << quadratics.len())).collect::<Vec<_>>();
    if let Some(selected) = selected_masks {
        masks.retain(|mask| selected.contains(mask));
        if masks.is_empty() {
            return Err("the mask filter lies outside the selected forward-arrow family".into());
        }
    }
    if orbit_representatives {
        let representatives = kronecker_return_orbit_representatives(forward_arrow_count);
        masks.retain(|mask| representatives.contains(mask));
    }
    masks.truncate(candidate_limit);
    let mut certified_triples = 0_usize;
    let mut unresolved_modules = 0_usize;
    let mut processed_algebras = 0_usize;
    let mut maximum_indec_modules = 0_usize;
    let mut maximum_self_orthogonal = 0_usize;
    let mut records = vec![
        "mask\tquadratic_dimension\talgebra_dimension\tindecomposables\tself_orthogonal\tunresolved\tcompatible_pairs\tcompatible_triples".to_owned(),
    ];
    println!(
        "CONFIG field=GF(2) side=right algebra_family=rank2_kronecker_return_monomial_radical_cube_zero \
         forward_arrows={} quadratic_paths={} orbit_representatives={} algebras={} max_module_dimension={} syzygy_type_bound={} \
         certificate=finite_indec_syzygy_type_closure",
        forward_arrow_count,
        quadratics.len(),
        orbit_representatives,
        masks.len(),
        max_module_dimension,
        type_bound,
    );
    println!(
        "QUADRATIC_ORDER {}",
        quadratics
            .iter()
            .enumerate()
            .map(|(index, path)| format!("{index}:{}", path.label))
            .collect::<Vec<_>>()
            .join(",")
    );
    io::stdout().flush()?;

    for (algebra_index, relation_mask) in masks.into_iter().enumerate() {
        let (algebra, relations, quadratic_dimension) =
            build_kronecker_return_algebra(forward_arrow_count, relation_mask)?;
        let dimension = quotient_dimension(match &algebra {
            QuiverAlgebra::Quotient(quotient) => quotient,
            QuiverAlgebra::Path(_) => unreachable!("relations produce a quotient"),
        })?;
        let expected_dimension = Integer::from(3 + forward_arrow_count + quadratic_dimension);
        if dimension != AlgebraDimension::Finite(expected_dimension.clone()) {
            return Err(format!(
                "mask {relation_mask:x} has dimension {dimension:?}, expected {expected_dimension}"
            )
            .into());
        }
        let modules =
            all_indec_modules_of_length_at_most(&algebra, &Integer::from(max_module_dimension))?;
        processed_algebras += 1;
        maximum_indec_modules = maximum_indec_modules.max(modules.len());
        let mut closures = vec![None; modules.len()];
        let mut self_orthogonal = Vec::new();
        let mut algebra_unresolved = 0_usize;
        for (module_index, module) in modules.iter().enumerate() {
            match self_orthogonal_closure(module, type_bound)? {
                SelfCheck::Rejected => {}
                SelfCheck::Unresolved { types } => {
                    algebra_unresolved += 1;
                    unresolved_modules += 1;
                    println!(
                        "UNRESOLVED algebra={} mask={relation_mask:x} module={} syzygy_types={} signature={}",
                        algebra_index + 1,
                        module_index,
                        types,
                        module_signature(module)
                    );
                }
                SelfCheck::Certified(closure) => {
                    self_orthogonal.push(module_index);
                    closures[module_index] = Some(closure);
                }
            }
        }
        maximum_self_orthogonal = maximum_self_orthogonal.max(self_orthogonal.len());
        if verbose > 0 {
            println!(
                "ALGEBRA index={} mask={relation_mask:x} relations={relations:?} dimension={} \
                 indecomposables={} certified_self_orthogonal={} unresolved={}",
                algebra_index + 1,
                3 + forward_arrow_count + quadratic_dimension,
                modules.len(),
                self_orthogonal.len(),
                algebra_unresolved
            );
            io::stdout().flush()?;
        }
        if verbose > 1 {
            for &module_index in &self_orthogonal {
                println!(
                    "SELF_ORTHOGONAL algebra={} mask={relation_mask:x} module={} syzygy_types={} signature={}",
                    algebra_index + 1,
                    module_index,
                    closures[module_index]
                        .as_ref()
                        .expect("certified closure")
                        .types
                        .len(),
                    module_signature(&modules[module_index])
                );
            }
        }
        let mut compatible = vec![vec![false; modules.len()]; modules.len()];
        let mut compatible_pairs = 0_usize;
        for (position, &left) in self_orthogonal.iter().enumerate() {
            for &right in &self_orthogonal[position + 1..] {
                if orthogonal_using_closure(
                    &modules[left],
                    closures[left].as_ref().expect("certified closure"),
                    &modules[right],
                )? && orthogonal_using_closure(
                    &modules[right],
                    closures[right].as_ref().expect("certified closure"),
                    &modules[left],
                )? {
                    compatible[left][right] = true;
                    compatible[right][left] = true;
                    compatible_pairs += 1;
                    if verbose > 1 {
                        println!(
                            "COMPATIBLE algebra={} mask={relation_mask:x} modules=[{left},{right}] signatures=[{}|{}]",
                            algebra_index + 1,
                            module_signature(&modules[left]),
                            module_signature(&modules[right]),
                        );
                    }
                }
            }
        }
        let mut algebra_triples = 0_usize;
        for (left_position, &left) in self_orthogonal.iter().enumerate() {
            for (middle_offset, &middle) in self_orthogonal[left_position + 1..].iter().enumerate()
            {
                if !compatible[left][middle] {
                    continue;
                }
                for &right in &self_orthogonal[left_position + middle_offset + 2..] {
                    if compatible[left][right] && compatible[middle][right] {
                        certified_triples += 1;
                        algebra_triples += 1;
                        println!(
                            "CANDIDATE algebra={} mask={relation_mask:x} relations={relations:?} modules=[{left},{middle},{right}] \
                             syzygy_types=[{},{},{}] signatures=[{}|{}|{}]",
                            algebra_index + 1,
                            closures[left].as_ref().expect("certified").types.len(),
                            closures[middle].as_ref().expect("certified").types.len(),
                            closures[right].as_ref().expect("certified").types.len(),
                            module_signature(&modules[left]),
                            module_signature(&modules[middle]),
                            module_signature(&modules[right]),
                        );
                        io::stdout().flush()?;
                    }
                }
            }
        }
        records.push(format!(
            "{relation_mask:x}\t{quadratic_dimension}\t{}\t{}\t{}\t{algebra_unresolved}\t{compatible_pairs}\t{algebra_triples}",
            3 + forward_arrow_count + quadratic_dimension,
            modules.len(),
            self_orthogonal.len(),
        ));
    }
    if let Some(output_path) = output {
        fs::write(&output_path, format!("{}\n", records.join("\n")))?;
        println!("OUTPUT path={output_path} rows={}", records.len() - 1);
    }
    println!(
        "SUMMARY processed_algebras={} certified_triples={} unresolved_modules={} \
         maximum_indec_modules={} maximum_self_orthogonal={}",
        processed_algebras,
        certified_triples,
        unresolved_modules,
        maximum_indec_modules,
        maximum_self_orthogonal,
    );
    Ok(())
}

fn main() -> Result<(), Box<dyn Error>> {
    let minimum_quadratic_dimension = parse_usize_flag("--minimum-quadratic-dimension", 1);
    let maximum_quadratic_dimension = parse_usize_flag("--maximum-quadratic-dimension", 4);
    let max_module_dimension = parse_usize_flag("--max-module-dimension", 3);
    let type_bound = parse_usize_flag("--syzygy-type-bound", 32);
    let candidate_limit = parse_usize_flag("--candidate-limit", usize::MAX);
    let verbose = parse_usize_flag("--verbose", 1);
    let output = parse_string_flag("--output");
    let forward_arrow_count = parse_usize_flag("--forward-arrows", 2);
    let only_mask = parse_hex_u16_flag("--only-mask")?;
    let only_masks = parse_hex_u16_list_flag("--only-masks")?;
    let orbit_representatives = has_flag("--orbit-representatives");
    if only_mask.is_some() && only_masks.is_some() {
        return Err("use only one of --only-mask and --only-masks".into());
    }
    let selected_masks = only_masks.or_else(|| only_mask.map(|mask| vec![mask]));
    let family = parse_string_flag("--family").unwrap_or_else(|| "uniform-quadratic".to_owned());
    if family == "kronecker-return-monomial" {
        return run_kronecker_return_search(
            max_module_dimension,
            type_bound,
            candidate_limit,
            verbose,
            output,
            forward_arrow_count,
            selected_masks,
            orbit_representatives,
        );
    }
    if family != "uniform-quadratic" {
        return Err("--family must be uniform-quadratic or kronecker-return-monomial".into());
    }
    let only_choices = parse_relation_choices_flag("--only-choices")?;
    let (_, arrows) = fixed_parent()?;
    let quadratics = quadratic_paths(&arrows)?;
    let mut choices =
        relation_subspace_choices(minimum_quadratic_dimension, maximum_quadratic_dimension);
    if let Some(selected) = only_choices {
        choices.retain(|choices| choices == &selected);
        if choices.is_empty() {
            return Err(
                "--only-choices lies outside the requested quadratic-dimension stratum".into(),
            );
        }
    }
    let mut certified_triples = 0_usize;
    let mut unresolved_modules = 0_usize;
    let mut processed_algebras = 0_usize;
    let mut maximum_indec_modules = 0_usize;
    let mut maximum_self_orthogonal = 0_usize;
    let mut records = vec![
        "index\tchoices\tquadratic_dimension\talgebra_dimension\tindecomposables\tself_orthogonal\tunresolved\tcompatible_pairs\tcompatible_triples".to_owned(),
    ];

    println!(
        "CONFIG field=GF(2) side=right algebra_family=rank2_radical_cube_zero_uniform_quadratic \
         quadratic_paths={} algebras={} quotient_quadratic_dimension={}..={} max_module_dimension={} \
         syzygy_type_bound={} certificate=finite_indec_syzygy_type_closure",
        quadratics.len(),
        choices.len(),
        minimum_quadratic_dimension,
        maximum_quadratic_dimension,
        max_module_dimension,
        type_bound
    );
    println!(
        "QUADRATIC_ORDER {}",
        quadratics
            .iter()
            .enumerate()
            .map(|(index, path)| format!(
                "{index}:{}({}->{})",
                path.label, arrows[path.first].source, arrows[path.second].target
            ))
            .collect::<Vec<_>>()
            .join(",")
    );
    io::stdout().flush()?;

    for (algebra_index, relation_choices) in choices.into_iter().take(candidate_limit).enumerate() {
        let (algebra, relations, quadratic_dimension) = build_algebra(relation_choices)?;
        let dimension = quotient_dimension(match &algebra {
            QuiverAlgebra::Quotient(quotient) => quotient,
            QuiverAlgebra::Path(_) => unreachable!("relations produce a quotient"),
        })?;
        let expected_dimension = Integer::from(6 + quadratic_dimension);
        if dimension != AlgebraDimension::Finite(expected_dimension) {
            println!(
                "SKIP algebra={} relations={relations:?} dimension={dimension:?}",
                algebra_index + 1
            );
            continue;
        }
        let modules =
            all_indec_modules_of_length_at_most(&algebra, &Integer::from(max_module_dimension))?;
        processed_algebras += 1;
        maximum_indec_modules = maximum_indec_modules.max(modules.len());
        let mut closures = vec![None; modules.len()];
        let mut self_orthogonal = Vec::new();
        let mut algebra_unresolved = 0_usize;
        for (module_index, module) in modules.iter().enumerate() {
            match self_orthogonal_closure(module, type_bound)? {
                SelfCheck::Rejected => {}
                SelfCheck::Unresolved { types } => {
                    algebra_unresolved += 1;
                    unresolved_modules += 1;
                    println!(
                        "UNRESOLVED algebra={} module={} syzygy_types={} signature={}",
                        algebra_index + 1,
                        module_index,
                        types,
                        module_signature(module)
                    );
                }
                SelfCheck::Certified(closure) => {
                    self_orthogonal.push(module_index);
                    closures[module_index] = Some(closure);
                }
            }
        }
        maximum_self_orthogonal = maximum_self_orthogonal.max(self_orthogonal.len());

        if verbose > 0 {
            println!(
                "ALGEBRA index={} relations={relations:?} dimension={} indecomposables={} \
                 certified_self_orthogonal={} unresolved={}",
                algebra_index + 1,
                6 + quadratic_dimension,
                modules.len(),
                self_orthogonal.len(),
                algebra_unresolved
            );
            io::stdout().flush()?;
        }
        if verbose > 1 {
            for &module_index in &self_orthogonal {
                println!(
                    "SELF_ORTHOGONAL algebra={} module={} syzygy_types={} signature={}",
                    algebra_index + 1,
                    module_index,
                    closures[module_index]
                        .as_ref()
                        .expect("certified closure")
                        .types
                        .len(),
                    module_signature(&modules[module_index])
                );
            }
        }

        let mut compatible = vec![vec![false; modules.len()]; modules.len()];
        let mut compatible_pairs = 0_usize;
        for (position, &left) in self_orthogonal.iter().enumerate() {
            for &right in &self_orthogonal[position + 1..] {
                let left_closure = closures[left].as_ref().expect("certified closure");
                let right_closure = closures[right].as_ref().expect("certified closure");
                if orthogonal_using_closure(&modules[left], left_closure, &modules[right])?
                    && orthogonal_using_closure(&modules[right], right_closure, &modules[left])?
                {
                    compatible[left][right] = true;
                    compatible[right][left] = true;
                    compatible_pairs += 1;
                    if verbose > 1 {
                        println!(
                            "COMPATIBLE algebra={} modules=[{left},{right}] signatures=[{}|{}]",
                            algebra_index + 1,
                            module_signature(&modules[left]),
                            module_signature(&modules[right]),
                        );
                    }
                }
            }
        }
        let mut algebra_triples = 0_usize;
        for (left_position, &left) in self_orthogonal.iter().enumerate() {
            for (middle_offset, &middle) in self_orthogonal[left_position + 1..].iter().enumerate()
            {
                if !compatible[left][middle] {
                    continue;
                }
                for &right in &self_orthogonal[left_position + middle_offset + 2..] {
                    if compatible[left][right] && compatible[middle][right] {
                        certified_triples += 1;
                        algebra_triples += 1;
                        println!(
                            "CANDIDATE algebra={} relations={relations:?} modules=[{left},{middle},{right}] \
                             syzygy_types=[{},{},{}] signatures=[{}|{}|{}]",
                            algebra_index + 1,
                            closures[left].as_ref().expect("certified").types.len(),
                            closures[middle].as_ref().expect("certified").types.len(),
                            closures[right].as_ref().expect("certified").types.len(),
                            module_signature(&modules[left]),
                            module_signature(&modules[middle]),
                            module_signature(&modules[right]),
                        );
                        io::stdout().flush()?;
                    }
                }
            }
        }
        records.push(format!(
            "{}\t{}{}{}{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}",
            algebra_index + 1,
            relation_choices[0],
            relation_choices[1],
            relation_choices[2],
            relation_choices[3],
            quadratic_dimension,
            6 + quadratic_dimension,
            modules.len(),
            self_orthogonal.len(),
            algebra_unresolved,
            compatible_pairs,
            algebra_triples,
        ));
    }

    if let Some(output_path) = output {
        fs::write(&output_path, format!("{}\n", records.join("\n")))?;
        println!("OUTPUT path={output_path} rows={}", records.len() - 1);
    }

    println!(
        "SUMMARY processed_algebras={} certified_triples={} unresolved_modules={} \
         maximum_indec_modules={} maximum_self_orthogonal={}",
        processed_algebras,
        certified_triples,
        unresolved_modules,
        maximum_indec_modules,
        maximum_self_orthogonal
    );
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn relation_subspace_strata_have_expected_sizes() {
        let expected = [1_usize, 12, 58, 144, 195, 144, 58, 12, 1];
        for (dimension, expected_count) in expected.into_iter().enumerate() {
            assert_eq!(
                relation_subspace_choices(dimension, dimension).len(),
                expected_count
            );
        }
        assert_eq!(relation_subspace_choices(0, 8).len(), 625);
        assert_eq!(relation_subspace_choices(1, 8).len(), 624);
    }

    #[test]
    fn quadratic_path_order_and_binomial_dimension_are_stable() {
        let (_, arrows) = fixed_parent().expect("fixed quiver");
        let paths = quadratic_paths(&arrows).expect("quadratic paths");
        assert_eq!(
            paths
                .iter()
                .map(|path| path.label.as_str())
                .collect::<Vec<_>>(),
            ["uu", "ua", "vv", "vb", "av", "ab", "bu", "ba"]
        );

        let (algebra, descriptions, quadratic_dimension) =
            build_algebra([3, 3, 3, 3]).expect("binomial quotient");
        assert_eq!(quadratic_dimension, 4);
        assert!(descriptions.iter().all(|relation| relation.contains('+')));
        let QuiverAlgebra::Quotient(quotient) = algebra else {
            panic!("relations must produce a quotient");
        };
        assert_eq!(
            quotient_dimension(&quotient).expect("finite dimension"),
            AlgebraDimension::Finite(Integer::from(10))
        );
    }

    #[test]
    fn relation_choice_flag_requires_four_base_five_digits() {
        assert_eq!(decode_relation_choices("0300"), Ok([0, 3, 0, 0]));
        for malformed in ["300", "03000", "0500", "abcd"] {
            assert!(decode_relation_choices(malformed).is_err());
        }
        assert_eq!(
            parse_hex_u16_flag("--not-present").expect("absent flag"),
            None
        );
    }

    #[test]
    fn kronecker_return_paths_and_dimensions_are_pinned() {
        for (forward_arrows, labels, masks_and_dimensions) in [
            (
                2_usize,
                vec!["ac", "bc", "ca", "cb"],
                vec![(0_u16, 9_i64), (15, 5)],
            ),
            (
                3,
                vec!["ac", "bc", "dc", "ca", "cb", "cd"],
                vec![(0_u16, 12_i64), (63, 6)],
            ),
        ] {
            let (_, arrows) =
                kronecker_return_parent(forward_arrows).expect("Kronecker-return quiver");
            let paths = quadratic_paths(&arrows).expect("quadratic paths");
            assert_eq!(
                paths
                    .iter()
                    .map(|path| path.label.as_str())
                    .collect::<Vec<_>>(),
                labels
            );
            for (mask, expected_dimension) in masks_and_dimensions {
                let (algebra, _, _) = build_kronecker_return_algebra(forward_arrows, mask)
                    .expect("Kronecker-return quotient");
                let QuiverAlgebra::Quotient(quotient) = algebra else {
                    panic!("relations produce a quotient");
                };
                assert_eq!(
                    quotient_dimension(&quotient).expect("finite quotient"),
                    AlgebraDimension::Finite(Integer::from(expected_dimension))
                );
            }
        }
    }

    #[test]
    fn kronecker_return_relation_pair_orbits_are_pinned() {
        assert_eq!(kronecker_return_orbit_representatives(2).len(), 10);
        assert_eq!(kronecker_return_orbit_representatives(3).len(), 20);
        assert_eq!(kronecker_return_orbit_key(3, 0x0f), (3, 1, 1));
        assert_eq!(
            kronecker_return_orbit_key(3, 0x0f),
            kronecker_return_orbit_key(3, 0x17)
        );
        assert_eq!(kronecker_return_orbit_key(3, 0x1f), (3, 2, 2));
        assert_eq!(kronecker_return_orbit_key(3, 0x39), (1, 3, 1));
        assert_eq!(kronecker_return_orbit_key(3, 0x3b), (2, 3, 2));
        assert_eq!(kronecker_return_orbit_key(3, 0x3f), (3, 3, 3));
    }
}
