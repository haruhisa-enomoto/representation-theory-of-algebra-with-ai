//! Exhaustively search small local algebras over GF(2) for a pair of all-degree
//! Ext-orthogonal indecomposable right modules.

use std::{collections::BTreeSet, env, error::Error, fs, path::PathBuf};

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
type Word = Vec<usize>;

#[derive(Clone, Debug)]
struct SyzygyClosure {
    types: Vec<Module>,
}

#[derive(Clone, Debug)]
enum SelfCheck {
    Rejected,
    Unresolved { types: usize, dimension: usize },
    Certified(SyzygyClosure),
}

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index).expect("positive one-based vertex index")
}

fn words_of_length(loop_count: usize, length: usize) -> Vec<Word> {
    let count = loop_count.pow(u32::try_from(length).expect("small word length"));
    (0..count)
        .map(|mut code| {
            let mut word = vec![0_usize; length];
            for position in (0..length).rev() {
                word[position] = code % loop_count;
                code /= loop_count;
            }
            word
        })
        .collect()
}

fn word_element(
    word: &[usize],
    loops: &[PathAlgebraElement<Z2>],
) -> Result<PathAlgebraElement<Z2>, Box<dyn Error>> {
    let mut element = loops[word[0]].clone();
    for &letter in &word[1..] {
        element = element.multiply(&loops[letter])?;
    }
    Ok(element)
}

fn row_reduce_binary(mut rows: Vec<u16>, width: usize) -> Vec<u16> {
    let mut pivot_row = 0_usize;
    for column in 0..width {
        let bit = 1_u16 << column;
        let Some(found) = (pivot_row..rows.len()).find(|&row| rows[row] & bit != 0) else {
            continue;
        };
        rows.swap(pivot_row, found);
        for row in 0..rows.len() {
            if row != pivot_row && rows[row] & bit != 0 {
                rows[row] ^= rows[pivot_row];
            }
        }
        pivot_row += 1;
    }
    rows.truncate(pivot_row);
    rows
}

fn two_dimensional_subspaces_of_binary_four_space() -> Vec<Vec<u16>> {
    let mut subspaces = BTreeSet::new();
    for first in 1_u16..16 {
        for second in first + 1..16 {
            subspaces.insert(row_reduce_binary(vec![first, second], 4));
        }
    }
    subspaces.into_iter().collect()
}

fn binary_three_matrix_rank(matrix: u16) -> usize {
    row_reduce_binary((0..3).map(|row| (matrix >> (3 * row)) & 0b111).collect(), 3).len()
}

fn transpose_binary_three_matrix(matrix: u16) -> u16 {
    let mut transpose = 0_u16;
    for row in 0..3 {
        for column in 0..3 {
            let entry = (matrix >> (3 * row + column)) & 1;
            transpose |= entry << (3 * column + row);
        }
    }
    transpose
}

fn multiply_binary_three_matrices(left: u16, right: u16) -> u16 {
    let mut product = 0_u16;
    for row in 0..3 {
        for column in 0..3 {
            let entry = (0..3).fold(0_u16, |sum, inner| {
                sum ^ (((left >> (3 * row + inner)) & 1) & ((right >> (3 * inner + column)) & 1))
            });
            product |= entry << (3 * row + column);
        }
    }
    product
}

fn congruence_orbits_of_nonzero_binary_three_matrices() -> Vec<BTreeSet<u16>> {
    let general_linear_group = (0_u16..512)
        .filter(|&matrix| binary_three_matrix_rank(matrix) == 3)
        .collect::<Vec<_>>();
    let mut seen = BTreeSet::<u16>::new();
    let mut orbits = Vec::new();
    for form in 1_u16..512 {
        if seen.contains(&form) {
            continue;
        }
        let orbit = general_linear_group
            .iter()
            .map(|&change| {
                multiply_binary_three_matrices(
                    transpose_binary_three_matrix(change),
                    multiply_binary_three_matrices(form, change),
                )
            })
            .collect::<BTreeSet<_>>();
        seen.extend(orbit.iter().copied());
        orbits.push(orbit);
    }
    orbits
}

fn sum_selected_paths(
    mask: u16,
    paths: &[PathAlgebraElement<Z2>],
) -> Result<PathAlgebraElement<Z2>, Box<dyn Error>> {
    let mut selected = paths
        .iter()
        .enumerate()
        .filter(|(index, _)| mask & (1 << index) != 0)
        .map(|(_, path)| path.clone());
    let mut sum = selected
        .next()
        .ok_or("a relation-basis row cannot be zero")?;
    for path in selected {
        sum = sum.add(&path)?;
    }
    Ok(sum)
}

fn build_two_loop_quadratic_subspace_algebra(
    relation_basis: &[u16],
) -> Result<QuiverAlgebra<Z2>, Box<dyn Error>> {
    let parent = PathAlgebra::new(
        Z2,
        Quiver::from_indexed(
            1,
            vec![
                ArrowSpec::named(vertex(1), vertex(1), "x0"),
                ArrowSpec::named(vertex(1), vertex(1), "x1"),
            ],
        )?,
    )?;
    let loops = parent.generators()[1..].to_vec();
    let quadratics = words_of_length(2, 2)
        .iter()
        .map(|word| word_element(word, &loops))
        .collect::<Result<Vec<_>, _>>()?;
    let mut relations = relation_basis
        .iter()
        .map(|&mask| sum_selected_paths(mask, &quadratics))
        .collect::<Result<Vec<_>, _>>()?;
    relations.extend(
        words_of_length(2, 3)
            .iter()
            .map(|word| word_element(word, &loops))
            .collect::<Result<Vec<_>, _>>()?,
    );
    Ok(QuiverAlgebra::Quotient(quotient_by_relations(
        parent, &relations,
    )?))
}

fn build_three_loop_form_algebra(form: u16) -> Result<QuiverAlgebra<Z2>, Box<dyn Error>> {
    if form == 0 || form >= 512 {
        return Err("a three-loop multiplication form is a nonzero nine-bit mask".into());
    }
    let parent = PathAlgebra::new(
        Z2,
        Quiver::from_indexed(
            1,
            (0..3)
                .map(|index| ArrowSpec::named(vertex(1), vertex(1), format!("x{index}")))
                .collect(),
        )?,
    )?;
    let loops = parent.generators()[1..].to_vec();
    let quadratics = words_of_length(3, 2)
        .iter()
        .map(|word| word_element(word, &loops))
        .collect::<Result<Vec<_>, _>>()?;
    let pivot = usize::try_from(form.trailing_zeros()).expect("small bit index");
    let mut relations = Vec::new();
    for index in 0..9 {
        if index == pivot {
            continue;
        }
        if form & (1 << index) == 0 {
            relations.push(quadratics[index].clone());
        } else {
            relations.push(quadratics[pivot].add(&quadratics[index])?);
        }
    }
    relations.extend(
        words_of_length(3, 3)
            .iter()
            .map(|word| word_element(word, &loops))
            .collect::<Result<Vec<_>, _>>()?,
    );
    Ok(QuiverAlgebra::Quotient(quotient_by_relations(
        parent, &relations,
    )?))
}

fn build_two_loop_loewy_four_algebra(
    deformation: u16,
) -> Result<QuiverAlgebra<Z2>, Box<dyn Error>> {
    if deformation >= 16 || deformation & 1 != 0 {
        return Err(
            "a normalized Loewy-four deformation is a four-bit mask with bit zero clear".into(),
        );
    }
    let parent = PathAlgebra::new(
        Z2,
        Quiver::from_indexed(
            1,
            vec![
                ArrowSpec::named(vertex(1), vertex(1), "x0"),
                ArrowSpec::named(vertex(1), vertex(1), "x1"),
            ],
        )?,
    )?;
    let loops = parent.generators()[1..].to_vec();
    let quadratics = words_of_length(2, 2)
        .iter()
        .map(|word| word_element(word, &loops))
        .collect::<Result<Vec<_>, _>>()?;
    let socle = word_element(&[0, 0, 0], &loops)?;
    let mut relations = Vec::new();
    for index in 1..4 {
        let relation = if deformation & (1 << index) == 0 {
            quadratics[index].clone()
        } else {
            quadratics[index].add(&socle)?
        };
        relations.push(relation);
    }
    relations.extend(
        words_of_length(2, 3)
            .iter()
            .filter(|word| word.as_slice() != [0, 0, 0])
            .map(|word| word_element(word, &loops))
            .collect::<Result<Vec<_>, _>>()?,
    );
    relations.extend(
        words_of_length(2, 4)
            .iter()
            .map(|word| word_element(word, &loops))
            .collect::<Result<Vec<_>, _>>()?,
    );
    Ok(QuiverAlgebra::Quotient(quotient_by_relations(
        parent, &relations,
    )?))
}

#[cfg(test)]
fn associative_loewy_four_triples() -> Vec<(u16, u8, u8)> {
    let mut triples = Vec::new();
    for bilinear_form in 1_u16..16 {
        for left_action in 0_u8..4 {
            for right_action in 0_u8..4 {
                if left_action == 0 && right_action == 0 {
                    continue;
                }
                let associative = (0..2).all(|left| {
                    (0..2).all(|middle| {
                        (0..2).all(|right| {
                            let left_value = ((bilinear_form >> (2 * left + middle)) & 1)
                                * u16::from((right_action >> right) & 1);
                            let right_value = ((bilinear_form >> (2 * middle + right)) & 1)
                                * u16::from((left_action >> left) & 1);
                            left_value == right_value
                        })
                    })
                });
                if associative {
                    triples.push((bilinear_form, left_action, right_action));
                }
            }
        }
    }
    triples
}

fn indecomposable_summands(module: &Module) -> Result<Vec<Module>, Box<dyn Error>> {
    if module.dimension() == 0 {
        Ok(Vec::new())
    } else {
        Ok(decompose_module(module)?)
    }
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

fn self_orthogonal_closure(
    module: &Module,
    type_bound: usize,
    dimension_bound: usize,
) -> Result<SelfCheck, Box<dyn Error>> {
    if ext_over_algebra(module, module)?.dimension() != 0 {
        return Ok(SelfCheck::Rejected);
    }
    let first = first_syzygy(module)?;
    if first.dimension() > dimension_bound {
        return Ok(SelfCheck::Unresolved {
            types: 0,
            dimension: first.dimension(),
        });
    }
    let mut types = Vec::new();
    for summand in indecomposable_summands(&first)? {
        if !push_new_type(&mut types, summand, type_bound)? {
            return Ok(SelfCheck::Unresolved {
                types: types.len(),
                dimension: first.dimension(),
            });
        }
    }
    let mut position = 0_usize;
    while position < types.len() {
        if ext_over_algebra(&types[position], module)?.dimension() != 0 {
            return Ok(SelfCheck::Rejected);
        }
        let next = first_syzygy(&types[position])?;
        if next.dimension() > dimension_bound {
            return Ok(SelfCheck::Unresolved {
                types: types.len(),
                dimension: next.dimension(),
            });
        }
        for summand in indecomposable_summands(&next)? {
            if !push_new_type(&mut types, summand, type_bound)? {
                return Ok(SelfCheck::Unresolved {
                    types: types.len(),
                    dimension: next.dimension(),
                });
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
            (0..matrix.nrows())
                .map(|row| {
                    matrix
                        .row(row)
                        .iter()
                        .map(|entry| Z2.to_integer(entry).to_string())
                        .collect::<Vec<_>>()
                        .join("")
                })
                .collect::<Vec<_>>()
                .join(",")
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

fn parse_path_flag(name: &str) -> Option<PathBuf> {
    parse_string_flag(name).map(PathBuf::from)
}

fn main() -> Result<(), Box<dyn Error>> {
    let maximum_module_dimension = parse_usize_flag("--max-module-dimension", 4);
    let type_bound = parse_usize_flag("--syzygy-type-bound", 64);
    let dimension_bound = parse_usize_flag("--syzygy-dimension-bound", 128);
    let output_path = parse_path_flag("--output").ok_or("--output is required")?;
    let family =
        parse_string_flag("--family").unwrap_or_else(|| "two-loop-relation-planes".to_owned());
    let (family_label, presentation_column, algebra_dimension, presentations) = match family
        .as_str()
    {
        "two-loop-relation-lines" => {
            let presentations = (1_u16..16)
                .map(|mask| {
                    Ok((
                        2_usize,
                        format!("{mask:01x}"),
                        build_two_loop_quadratic_subspace_algebra(&[mask])?,
                    ))
                })
                .collect::<Result<Vec<_>, Box<dyn Error>>>()?;
            (
                "all_radical_cube_zero_two_loop_quadratic_relation_lines",
                "relation_generator",
                6_usize,
                presentations,
            )
        }
        "two-loop-relation-planes" => {
            let mut presentations = Vec::new();
            for basis in two_dimensional_subspaces_of_binary_four_space() {
                let label = basis
                    .iter()
                    .map(|mask| format!("{mask:01x}"))
                    .collect::<Vec<_>>()
                    .join(",");
                presentations.push((
                    2_usize,
                    label,
                    build_two_loop_quadratic_subspace_algebra(&basis)?,
                ));
            }
            (
                "all_radical_cube_zero_two_loop_quadratic_relation_planes",
                "relation_basis",
                5_usize,
                presentations,
            )
        }
        "three-loop-form-orbits" => {
            let mut presentations = Vec::new();
            for orbit in congruence_orbits_of_nonzero_binary_three_matrices() {
                let representative = *orbit.first().expect("nonempty congruence orbit");
                presentations.push((
                    3_usize,
                    format!("{representative:03x}"),
                    build_three_loop_form_algebra(representative)?,
                ));
            }
            (
                "congruence_orbits_of_nonzero_three_loop_multiplication_forms",
                "form_representative",
                5_usize,
                presentations,
            )
        }
        "two-loop-loewy-four-deformations" => {
            let mut presentations = Vec::new();
            for deformation in (0_u16..16).filter(|mask| mask & 1 == 0) {
                presentations.push((
                    2_usize,
                    format!("{deformation:01x}"),
                    build_two_loop_loewy_four_algebra(deformation)?,
                ));
            }
            (
                "normalized_two_loop_loewy_four_deformations",
                "deformation_mask",
                5_usize,
                presentations,
            )
        }
        _ => {
            return Err(
                "--family must be two-loop-relation-lines, two-loop-relation-planes, three-loop-form-orbits, or two-loop-loewy-four-deformations".into(),
            );
        }
    };
    let algebra_count = presentations.len();
    if algebra_count == 0 {
        return Err("the presentation filter selected no algebra".into());
    }
    let mut processed = 0_usize;
    let mut self_orthogonal_modules = 0_usize;
    let mut unresolved = 0_usize;
    let mut candidates = 0_usize;
    let loop_range = presentations[0].0.to_string();
    let mut certificate = format!(
        "# field=GF(2) side=right rank=1 family={family_label} loop_count={loop_range} max_module_dimension={maximum_module_dimension} syzygy_type_bound={type_bound} syzygy_dimension_bound={dimension_bound}\n{presentation_column}\tindecomposables\tself_orthogonal\tunresolved\tcompatible_pairs\n"
    );
    println!(
        "CONFIG field=GF(2) side=right rank=1 family={family_label} \
         loop_count={loop_range} algebras={algebra_count} \
         max_module_dimension={maximum_module_dimension} \
         syzygy_type_bound={type_bound} syzygy_dimension_bound={dimension_bound}"
    );
    for (loop_count, presentation, algebra) in presentations {
        let QuiverAlgebra::Quotient(quotient) = &algebra else {
            unreachable!("relations produce a quotient")
        };
        if quotient_dimension(quotient)?
            != AlgebraDimension::Finite(Integer::from(algebra_dimension))
        {
            return Err(format!(
                "presentation {presentation} did not produce dimension {algebra_dimension}"
            )
            .into());
        }
        let modules = all_indec_modules_of_length_at_most(
            &algebra,
            &Integer::from(maximum_module_dimension),
        )?;
        let mut closures = vec![None; modules.len()];
        let mut certified = Vec::new();
        let mut algebra_unresolved = 0_usize;
        for (index, module) in modules.iter().enumerate() {
            match self_orthogonal_closure(module, type_bound, dimension_bound)? {
                SelfCheck::Rejected => {}
                SelfCheck::Unresolved { types, dimension } => {
                    unresolved += 1;
                    algebra_unresolved += 1;
                    println!(
                        "UNRESOLVED loops={loop_count} {presentation_column}={} module={index} \
                             types={types} dimension={dimension} signature={}",
                        presentation,
                        module_signature(module)
                    );
                }
                SelfCheck::Certified(closure) => {
                    self_orthogonal_modules += 1;
                    certified.push(index);
                    closures[index] = Some(closure);
                }
            }
        }
        let mut compatible_pairs = 0_usize;
        for (position, &left) in certified.iter().enumerate() {
            for &right in &certified[position + 1..] {
                if orthogonal_using_closure(
                    &modules[left],
                    closures[left].as_ref().expect("certified closure"),
                    &modules[right],
                )? && orthogonal_using_closure(
                    &modules[right],
                    closures[right].as_ref().expect("certified closure"),
                    &modules[left],
                )? {
                    compatible_pairs += 1;
                    candidates += 1;
                    println!(
                        "CANDIDATE loops={loop_count} {presentation_column}={} modules=[{left},{right}] \
                             syzygy_types=[{},{}] signatures=[{}|{}]",
                        presentation,
                        closures[left].as_ref().expect("certified").types.len(),
                        closures[right].as_ref().expect("certified").types.len(),
                        module_signature(&modules[left]),
                        module_signature(&modules[right]),
                    );
                }
            }
        }
        processed += 1;
        println!(
            "ALGEBRA loops={loop_count} {presentation_column}={} indecomposables={} \
                 self_orthogonal={} unresolved={algebra_unresolved} compatible_pairs={compatible_pairs}",
            presentation,
            modules.len(),
            certified.len(),
        );
        certificate.push_str(&format!(
            "{presentation}\t{}\t{}\t{algebra_unresolved}\t{compatible_pairs}\n",
            modules.len(),
            certified.len(),
        ));
    }
    println!(
        "SUMMARY processed_algebras={processed} self_orthogonal_modules={self_orthogonal_modules} \
         unresolved_modules={unresolved} candidate_pairs={candidates}"
    );
    certificate.push_str(&format!(
        "# summary processed_algebras={processed} self_orthogonal_modules={self_orthogonal_modules} unresolved_modules={unresolved} candidate_pairs={candidates}\n"
    ));
    fs::write(output_path, certificate)?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn binary_four_space_has_thirty_five_relation_planes() {
        let subspaces = two_dimensional_subspaces_of_binary_four_space();
        assert_eq!(subspaces.len(), 35);
        assert!(subspaces.iter().all(|basis| basis.len() == 2));
    }

    #[test]
    fn relation_lines_give_all_fifteen_dimension_six_presentations() {
        for mask in 1_u16..16 {
            let algebra =
                build_two_loop_quadratic_subspace_algebra(&[mask]).expect("one-relation quotient");
            let QuiverAlgebra::Quotient(quotient) = algebra else {
                panic!("relations produce a quotient");
            };
            assert_eq!(
                quotient_dimension(&quotient).expect("finite quotient"),
                AlgebraDimension::Finite(Integer::from(6))
            );
        }
    }

    #[test]
    fn binary_three_forms_have_eleven_congruence_orbits() {
        let orbits = congruence_orbits_of_nonzero_binary_three_matrices();
        assert_eq!(orbits.len(), 11);
        assert_eq!(orbits.iter().map(BTreeSet::len).sum::<usize>(), 511);
        assert_eq!(
            orbits
                .iter()
                .map(|orbit| *orbit.first().expect("nonempty orbit"))
                .collect::<Vec<_>>(),
            vec![
                0x001, 0x002, 0x00a, 0x00b, 0x00c, 0x013, 0x014, 0x054, 0x056, 0x057, 0x062,
            ]
        );
    }

    #[test]
    fn loewy_four_associativity_has_one_nonzero_orbit() {
        assert_eq!(
            associative_loewy_four_triples(),
            vec![(0x1, 0x1, 0x1), (0x8, 0x2, 0x2), (0xf, 0x3, 0x3)]
        );
    }
}
