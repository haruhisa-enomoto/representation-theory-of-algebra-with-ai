use std::collections::{BTreeMap, BTreeSet, HashMap, HashSet};
use std::env;
use std::error::Error;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::time::Instant;

use ar_map_qpa::{Classification, classify};
use qpa_core::api::coefficients::{Q, RationalField, Z2, Zp};
use qpa_core::{
    ArrowSpec, PathAlgebra, PathAlgebraElement, QpaCoefficientField, Quiver, QuiverAlgebra,
    VertexIndex,
};
use qpa_gbnp::quotient_by_relations;
use rayon::prelude::*;

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
enum Family {
    OneBinomial,
    BinomialPlusMonomial,
    TwoBinomials,
    TwoBinomialsPlusMonomial,
    ThreeBinomials,
}

impl Family {
    fn parse(value: &str) -> Result<Self, String> {
        match value {
            "one-binomial" => Ok(Self::OneBinomial),
            "binomial-plus-monomial" => Ok(Self::BinomialPlusMonomial),
            "two-binomials" => Ok(Self::TwoBinomials),
            "two-binomials-plus-monomial" => Ok(Self::TwoBinomialsPlusMonomial),
            "three-binomials" => Ok(Self::ThreeBinomials),
            _ => Err(format!(
                "unknown family {value:?}; expected one-binomial, \
                 binomial-plus-monomial, two-binomials, or \
                 two-binomials-plus-monomial, or three-binomials"
            )),
        }
    }

    const fn name(self) -> &'static str {
        match self {
            Self::OneBinomial => "one-binomial",
            Self::BinomialPlusMonomial => "binomial-plus-monomial",
            Self::TwoBinomials => "two-binomials",
            Self::TwoBinomialsPlusMonomial => "two-binomials-plus-monomial",
            Self::ThreeBinomials => "three-binomials",
        }
    }
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
enum FieldChoice {
    Gf2,
    Gf3,
    Gf5,
    Rational,
}

impl FieldChoice {
    fn parse(value: &str) -> Result<Self, String> {
        match value {
            "gf2" => Ok(Self::Gf2),
            "gf3" => Ok(Self::Gf3),
            "gf5" => Ok(Self::Gf5),
            "q" => Ok(Self::Rational),
            _ => Err(format!(
                "unknown field {value:?}; expected gf2, gf3, gf5, or q"
            )),
        }
    }

    const fn name(self) -> &'static str {
        match self {
            Self::Gf2 => "GF(2)",
            Self::Gf3 => "GF(3)",
            Self::Gf5 => "GF(5)",
            Self::Rational => "Q",
        }
    }
}

#[derive(Clone, Debug)]
struct QuiverPath {
    source: usize,
    target: usize,
    arrows: Vec<usize>,
    vertices: Vec<usize>,
}

#[derive(Clone, Debug)]
struct Candidate {
    identifier: usize,
    vertex_count: usize,
    arrows: Vec<(usize, usize)>,
    first: Vec<usize>,
    second: Vec<usize>,
    monomial: Option<Vec<usize>>,
    third: Option<Vec<usize>>,
    fourth: Option<Vec<usize>>,
    fifth: Option<Vec<usize>>,
    sixth: Option<Vec<usize>>,
}

fn permutations(size: usize) -> Vec<Vec<usize>> {
    fn visit(position: usize, values: &mut [usize], answer: &mut Vec<Vec<usize>>) {
        if position == values.len() {
            answer.push(values.to_vec());
            return;
        }
        for index in position..values.len() {
            values.swap(position, index);
            visit(position + 1, values, answer);
            values.swap(position, index);
        }
    }

    let mut values = (0..size).collect::<Vec<_>>();
    let mut answer = Vec::new();
    visit(0, &mut values, &mut answer);
    answer
}

fn edge_signature(size: usize, arrows: &[(usize, usize)], permutation: &[usize]) -> Vec<usize> {
    let mut answer = arrows
        .iter()
        .map(|&(source, target)| permutation[source] * size + permutation[target])
        .collect::<Vec<_>>();
    answer.sort_unstable();
    answer
}

fn canonical_edge_signature(
    size: usize,
    arrows: &[(usize, usize)],
    all_permutations: &[Vec<usize>],
) -> Vec<usize> {
    all_permutations
        .iter()
        .map(|permutation| edge_signature(size, arrows, permutation))
        .min()
        .expect("there is at least one permutation")
}

fn connected(size: usize, arrows: &[(usize, usize)]) -> bool {
    let mut seen = vec![false; size];
    let mut stack = vec![0];
    seen[0] = true;
    while let Some(vertex) = stack.pop() {
        for &(source, target) in arrows {
            let neighbor = if source == vertex {
                Some(target)
            } else if target == vertex {
                Some(source)
            } else {
                None
            };
            if let Some(neighbor) = neighbor
                && !seen[neighbor]
            {
                seen[neighbor] = true;
                stack.push(neighbor);
            }
        }
    }
    seen.into_iter().all(|value| value)
}

fn all_paths(size: usize, arrows: &[(usize, usize)]) -> Vec<QuiverPath> {
    let mut latest = arrows
        .iter()
        .enumerate()
        .map(|(index, &(source, target))| QuiverPath {
            source,
            target,
            arrows: vec![index],
            vertices: vec![source, target],
        })
        .collect::<Vec<_>>();
    let mut answer = latest.clone();
    for _length in 2..size {
        let mut new_paths = Vec::new();
        for path in &latest {
            for (index, &(source, target)) in arrows.iter().enumerate() {
                if path.target == source {
                    let mut arrow_word = path.arrows.clone();
                    arrow_word.push(index);
                    let mut vertices = path.vertices.clone();
                    vertices.push(target);
                    new_paths.push(QuiverPath {
                        source: path.source,
                        target,
                        arrows: arrow_word,
                        vertices,
                    });
                }
            }
        }
        answer.extend(new_paths.clone());
        latest = new_paths;
    }
    answer
}

fn presentation_signature(
    first: &QuiverPath,
    second: &QuiverPath,
    monomial: Option<&QuiverPath>,
    automorphisms: &[Vec<usize>],
) -> Vec<usize> {
    automorphisms
        .iter()
        .map(|permutation| {
            let mut words = [
                first
                    .vertices
                    .iter()
                    .map(|&vertex| permutation[vertex])
                    .collect::<Vec<_>>(),
                second
                    .vertices
                    .iter()
                    .map(|&vertex| permutation[vertex])
                    .collect::<Vec<_>>(),
            ];
            words.sort();
            let mut signature = Vec::new();
            signature.push(words[0].len());
            signature.extend(&words[0]);
            signature.push(usize::MAX);
            signature.push(words[1].len());
            signature.extend(&words[1]);
            if let Some(monomial) = monomial {
                signature.push(usize::MAX - 1);
                signature.push(monomial.vertices.len());
                signature.extend(monomial.vertices.iter().map(|&vertex| permutation[vertex]));
            }
            signature
        })
        .min()
        .expect("the identity is an automorphism")
}

fn two_binomial_signature(
    first: &QuiverPath,
    second: &QuiverPath,
    third: &QuiverPath,
    fourth: &QuiverPath,
    monomial: Option<&QuiverPath>,
    automorphisms: &[Vec<usize>],
) -> Vec<usize> {
    automorphisms
        .iter()
        .map(|permutation| {
            let mapped = |path: &QuiverPath| {
                path.vertices
                    .iter()
                    .map(|&vertex| permutation[vertex])
                    .collect::<Vec<_>>()
            };
            let first_support = BTreeSet::from([mapped(first), mapped(second)]);
            let second_support = BTreeSet::from([mapped(third), mapped(fourth)]);
            let mut sum_support = first_support.clone();
            for path in &second_support {
                if !sum_support.remove(path) {
                    sum_support.insert(path.clone());
                }
            }
            let mut supports = vec![first_support, second_support, sum_support];
            supports.sort();
            let mut signature = Vec::new();
            for support in supports {
                signature.push(support.len());
                for path in support {
                    signature.push(path.len());
                    signature.extend(path);
                    signature.push(usize::MAX - 2);
                }
                signature.push(usize::MAX - 3);
            }
            if let Some(monomial) = monomial {
                let path = mapped(monomial);
                signature.push(usize::MAX - 4);
                signature.push(path.len());
                signature.extend(path);
            }
            signature
        })
        .min()
        .expect("the identity is an automorphism")
}

fn three_binomial_signature(
    relations: [(&QuiverPath, &QuiverPath); 3],
    automorphisms: &[Vec<usize>],
) -> Vec<usize> {
    automorphisms
        .iter()
        .map(|permutation| {
            let mapped = |path: &QuiverPath| {
                path.vertices
                    .iter()
                    .map(|&vertex| permutation[vertex])
                    .collect::<Vec<_>>()
            };
            let mapped_relations = relations.map(|(first, second)| [mapped(first), mapped(second)]);
            let mut supports = Vec::new();
            for mask in 1_u8..8 {
                let mut support = BTreeSet::new();
                for (index, relation) in mapped_relations.iter().enumerate() {
                    if mask & (1 << index) == 0 {
                        continue;
                    }
                    for path in relation {
                        if !support.remove(path) {
                            support.insert(path.clone());
                        }
                    }
                }
                supports.push(support);
            }
            supports.sort();
            let mut signature = Vec::new();
            for support in supports {
                signature.push(support.len());
                for path in support {
                    signature.push(path.len());
                    signature.extend(path);
                    signature.push(usize::MAX - 2);
                }
                signature.push(usize::MAX - 3);
            }
            signature
        })
        .min()
        .expect("the identity is an automorphism")
}

fn contains_subword(word: &[usize], possible_subword: &[usize]) -> bool {
    word.windows(possible_subword.len())
        .any(|window| window == possible_subword)
}

fn generate_candidates(
    size: usize,
    family: Family,
    minimum_arrows: usize,
    maximum_arrows: usize,
) -> Result<Vec<Candidate>, String> {
    if !(2..=8).contains(&size) {
        return Err("the canonical generator supports 2 through 8 vertices".to_owned());
    }
    let possible_arrows = (0..size)
        .flat_map(|source| ((source + 1)..size).map(move |target| (source, target)))
        .collect::<Vec<_>>();
    let all_permutations = permutations(size);
    let mut quiver_representatives = HashMap::<Vec<usize>, Vec<(usize, usize)>>::new();
    for mask in 1_u64..(1_u64 << possible_arrows.len()) {
        let arrows = possible_arrows
            .iter()
            .enumerate()
            .filter_map(|(index, &arrow)| (mask & (1_u64 << index) != 0).then_some(arrow))
            .collect::<Vec<_>>();
        if !connected(size, &arrows) {
            continue;
        }
        let signature = canonical_edge_signature(size, &arrows, &all_permutations);
        quiver_representatives.entry(signature).or_insert(arrows);
    }

    let mut candidates = Vec::new();
    for arrows in quiver_representatives.values() {
        if !(minimum_arrows..=maximum_arrows).contains(&arrows.len()) {
            continue;
        }
        let identity = (0..size).collect::<Vec<_>>();
        let original_signature = edge_signature(size, arrows, &identity);
        let automorphisms = all_permutations
            .iter()
            .filter(|permutation| edge_signature(size, arrows, permutation) == original_signature)
            .cloned()
            .collect::<Vec<_>>();
        let nontrivial_paths = all_paths(size, arrows)
            .into_iter()
            .filter(|path| path.arrows.len() >= 2)
            .collect::<Vec<_>>();
        let mut seen_relations = HashSet::new();
        if family == Family::ThreeBinomials {
            let binomials = (0..nontrivial_paths.len())
                .flat_map(|first| {
                    ((first + 1)..nontrivial_paths.len()).filter_map({
                        let paths = &nontrivial_paths;
                        move |second| {
                            ((paths[first].source, paths[first].target)
                                == (paths[second].source, paths[second].target))
                                .then_some((first, second))
                        }
                    })
                })
                .collect::<Vec<_>>();
            for first_relation in 0..binomials.len() {
                for second_relation in (first_relation + 1)..binomials.len() {
                    for third_relation in (second_relation + 1)..binomials.len() {
                        let selected = [
                            binomials[first_relation],
                            binomials[second_relation],
                            binomials[third_relation],
                        ];
                        let mut sum_support = BTreeSet::new();
                        for (first, second) in selected {
                            for path in [first, second] {
                                if !sum_support.remove(&path) {
                                    sum_support.insert(path);
                                }
                            }
                        }
                        if sum_support.is_empty() {
                            continue;
                        }
                        let signature = three_binomial_signature(
                            selected.map(|(first, second)| {
                                (&nontrivial_paths[first], &nontrivial_paths[second])
                            }),
                            &automorphisms,
                        );
                        if seen_relations.insert(signature) {
                            candidates.push(Candidate {
                                identifier: 0,
                                vertex_count: size,
                                arrows: arrows.clone(),
                                first: nontrivial_paths[selected[0].0].arrows.clone(),
                                second: nontrivial_paths[selected[0].1].arrows.clone(),
                                monomial: None,
                                third: Some(nontrivial_paths[selected[1].0].arrows.clone()),
                                fourth: Some(nontrivial_paths[selected[1].1].arrows.clone()),
                                fifth: Some(nontrivial_paths[selected[2].0].arrows.clone()),
                                sixth: Some(nontrivial_paths[selected[2].1].arrows.clone()),
                            });
                        }
                    }
                }
            }
            continue;
        }
        if matches!(
            family,
            Family::TwoBinomials | Family::TwoBinomialsPlusMonomial
        ) {
            let binomials = (0..nontrivial_paths.len())
                .flat_map(|first| {
                    ((first + 1)..nontrivial_paths.len()).filter_map({
                        let paths = &nontrivial_paths;
                        move |second| {
                            ((paths[first].source, paths[first].target)
                                == (paths[second].source, paths[second].target))
                                .then_some((first, second))
                        }
                    })
                })
                .collect::<Vec<_>>();
            for first_relation in 0..binomials.len() {
                for second_relation in (first_relation + 1)..binomials.len() {
                    let (first, second) = binomials[first_relation];
                    let (third, fourth) = binomials[second_relation];
                    let monomials = match family {
                        Family::TwoBinomials => vec![None],
                        Family::TwoBinomialsPlusMonomial => nontrivial_paths
                            .iter()
                            .filter(|monomial| {
                                [first, second, third, fourth]
                                    .into_iter()
                                    .all(|relation_path| {
                                        !contains_subword(
                                            &nontrivial_paths[relation_path].arrows,
                                            &monomial.arrows,
                                        )
                                    })
                            })
                            .map(Some)
                            .collect::<Vec<_>>(),
                        _ => unreachable!("two-binomial branch only"),
                    };
                    for monomial in monomials {
                        let signature = two_binomial_signature(
                            &nontrivial_paths[first],
                            &nontrivial_paths[second],
                            &nontrivial_paths[third],
                            &nontrivial_paths[fourth],
                            monomial,
                            &automorphisms,
                        );
                        if seen_relations.insert(signature) {
                            candidates.push(Candidate {
                                identifier: 0,
                                vertex_count: size,
                                arrows: arrows.clone(),
                                first: nontrivial_paths[first].arrows.clone(),
                                second: nontrivial_paths[second].arrows.clone(),
                                monomial: monomial.map(|path| path.arrows.clone()),
                                third: Some(nontrivial_paths[third].arrows.clone()),
                                fourth: Some(nontrivial_paths[fourth].arrows.clone()),
                                fifth: None,
                                sixth: None,
                            });
                        }
                    }
                }
            }
            continue;
        }
        for first_index in 0..nontrivial_paths.len() {
            for second_index in (first_index + 1)..nontrivial_paths.len() {
                let first = &nontrivial_paths[first_index];
                let second = &nontrivial_paths[second_index];
                if (first.source, first.target) != (second.source, second.target) {
                    continue;
                }
                let monomials = match family {
                    Family::OneBinomial => vec![None],
                    Family::BinomialPlusMonomial => nontrivial_paths
                        .iter()
                        .filter(|monomial| {
                            !contains_subword(&first.arrows, &monomial.arrows)
                                && !contains_subword(&second.arrows, &monomial.arrows)
                        })
                        .map(Some)
                        .collect::<Vec<_>>(),
                    Family::TwoBinomials => unreachable!("handled above"),
                    Family::TwoBinomialsPlusMonomial => unreachable!("handled above"),
                    Family::ThreeBinomials => unreachable!("handled above"),
                };
                for monomial in monomials {
                    let signature = presentation_signature(first, second, monomial, &automorphisms);
                    if seen_relations.insert(signature) {
                        candidates.push(Candidate {
                            identifier: 0,
                            vertex_count: size,
                            arrows: arrows.clone(),
                            first: first.arrows.clone(),
                            second: second.arrows.clone(),
                            monomial: monomial.map(|path| path.arrows.clone()),
                            third: None,
                            fourth: None,
                            fifth: None,
                            sixth: None,
                        });
                    }
                }
            }
        }
    }
    candidates.sort_by(|left, right| {
        (
            &left.arrows,
            &left.first,
            &left.second,
            &left.monomial,
            &left.third,
            &left.fourth,
            &left.fifth,
            &left.sixth,
        )
            .cmp(&(
                &right.arrows,
                &right.first,
                &right.second,
                &right.monomial,
                &right.third,
                &right.fourth,
                &right.fifth,
                &right.sixth,
            ))
    });
    for (index, candidate) in candidates.iter_mut().enumerate() {
        candidate.identifier = index + 1;
    }
    Ok(candidates)
}

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index + 1).expect("candidate vertices are one-based and nonzero")
}

fn path_element<F: QpaCoefficientField>(
    parent: &PathAlgebra<F>,
    vertex_count: usize,
    word: &[usize],
) -> Result<PathAlgebraElement<F>, String> {
    let (&first, rest) = word
        .split_first()
        .ok_or_else(|| "relation path must be nonempty".to_owned())?;
    let generators = parent.generators();
    let mut answer = generators[vertex_count + first].clone();
    for &arrow in rest {
        answer = answer
            .multiply(&generators[vertex_count + arrow])
            .map_err(|error| error.to_string())?;
    }
    Ok(answer)
}

fn candidate_algebra<F: QpaCoefficientField>(
    candidate: &Candidate,
    field: F,
) -> Result<QuiverAlgebra<F>, String> {
    let arrow_specs = candidate
        .arrows
        .iter()
        .enumerate()
        .map(|(index, &(source, target))| {
            ArrowSpec::named(vertex(source), vertex(target), format!("a{}", index + 1))
        })
        .collect::<Vec<_>>();
    let quiver = Quiver::from_indexed(candidate.vertex_count, arrow_specs)
        .map_err(|error| error.to_string())?;
    let parent = PathAlgebra::new(field, quiver).map_err(|error| error.to_string())?;
    let first = path_element(&parent, candidate.vertex_count, &candidate.first)?;
    let second = path_element(&parent, candidate.vertex_count, &candidate.second)?;
    let binomial = first.add(&second).map_err(|error| error.to_string())?;
    let mut relations = vec![binomial];
    if let Some(monomial) = &candidate.monomial {
        relations.push(path_element(&parent, candidate.vertex_count, monomial)?);
    }
    if let (Some(third), Some(fourth)) = (&candidate.third, &candidate.fourth) {
        let third = path_element(&parent, candidate.vertex_count, third)?;
        let fourth = path_element(&parent, candidate.vertex_count, fourth)?;
        relations.push(third.add(&fourth).map_err(|error| error.to_string())?);
    }
    if let (Some(fifth), Some(sixth)) = (&candidate.fifth, &candidate.sixth) {
        let fifth = path_element(&parent, candidate.vertex_count, fifth)?;
        let sixth = path_element(&parent, candidate.vertex_count, sixth)?;
        relations.push(fifth.add(&sixth).map_err(|error| error.to_string())?);
    }
    let quotient = quotient_by_relations(parent, &relations).map_err(|error| error.to_string())?;
    Ok(QuiverAlgebra::Quotient(quotient))
}

fn classify_candidate<F: QpaCoefficientField>(
    candidate: &Candidate,
    resolution_bound: usize,
    field: F,
) -> Result<Classification, String> {
    let algebra = candidate_algebra(candidate, field)?;
    classify(&algebra, resolution_bound)
}

fn calibration_for<F: QpaCoefficientField + Clone>(field: F) -> Result<(), String> {
    let diamond = Candidate {
        identifier: 0,
        vertex_count: 4,
        arrows: vec![(0, 1), (0, 2), (1, 3), (2, 3)],
        first: vec![0, 2],
        second: vec![1, 3],
        monomial: None,
        third: None,
        fourth: None,
        fifth: None,
        sixth: None,
    };
    let pentagon = Candidate {
        identifier: 0,
        vertex_count: 5,
        arrows: vec![(0, 1), (0, 3), (1, 2), (2, 4), (3, 4)],
        first: vec![0, 2, 3],
        second: vec![1, 4],
        monomial: None,
        third: None,
        fourth: None,
        fifth: None,
        sixth: None,
    };
    let m3 = Candidate {
        identifier: 0,
        vertex_count: 5,
        arrows: vec![(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 4)],
        first: vec![0, 3],
        second: vec![1, 4],
        monomial: None,
        third: Some(vec![0, 3]),
        fourth: Some(vec![2, 5]),
        fifth: None,
        sixth: None,
    };
    match classify_candidate(&diamond, 10, field.clone())? {
        Classification::AuslanderGorenstein { terminal } if terminal == vec![4, 3, 2, 1] => {}
        other => return Err(format!("diamond calibration failed: {other:?}")),
    }
    match classify_candidate(&pentagon, 12, field.clone())? {
        Classification::Nonbijective { terminal } if terminal == vec![5, 5, 4, 2, 1] => {}
        other => return Err(format!("pentagon calibration failed: {other:?}")),
    }
    match classify_candidate(&m3, 12, field)? {
        Classification::NotWellDefined {
            injective: 1,
            degree: 2,
            multiplicities,
        } if multiplicities == vec![0, 0, 0, 0, 2] => {}
        other => return Err(format!("M3 calibration failed: {other:?}")),
    }
    Ok(())
}

fn calibration(field: FieldChoice) -> Result<(), String> {
    match field {
        FieldChoice::Gf2 => calibration_for(Z2),
        FieldChoice::Gf3 => calibration_for(Zp::new(3)),
        FieldChoice::Gf5 => calibration_for(Zp::new(5)),
        FieldChoice::Rational => calibration_for::<RationalField>(Q),
    }?;
    println!(
        "CALIBRATION field={} passed diamond=AG pentagon=NONBIJECTIVE M3=NOT_WELL_DEFINED",
        field.name()
    );
    Ok(())
}

fn classify_in_field(
    candidate: &Candidate,
    resolution_bound: usize,
    field: FieldChoice,
) -> Result<Classification, String> {
    match field {
        FieldChoice::Gf2 => classify_candidate(candidate, resolution_bound, Z2),
        FieldChoice::Gf3 => classify_candidate(candidate, resolution_bound, Zp::new(3)),
        FieldChoice::Gf5 => classify_candidate(candidate, resolution_bound, Zp::new(5)),
        FieldChoice::Rational => {
            classify_candidate::<RationalField>(candidate, resolution_bound, Q)
        }
    }
}

fn arrows_text(arrows: &[(usize, usize)]) -> String {
    arrows
        .iter()
        .map(|&(source, target)| format!("{source}-{target}"))
        .collect::<Vec<_>>()
        .join(",")
}

fn word_text(word: &[usize]) -> String {
    word.iter()
        .map(usize::to_string)
        .collect::<Vec<_>>()
        .join(",")
}

#[derive(Debug)]
struct Arguments {
    family: Family,
    field: FieldChoice,
    vertices: usize,
    minimum_arrows: usize,
    maximum_arrows: usize,
    start: usize,
    stop: Option<usize>,
    threads: usize,
    batch_size: usize,
    resolution_bound: Option<usize>,
    calibration_only: bool,
    record_survivors_only: bool,
    output: Option<PathBuf>,
}

fn arguments() -> Result<Arguments, String> {
    let mut answer = Arguments {
        family: Family::OneBinomial,
        field: FieldChoice::Gf2,
        vertices: 6,
        minimum_arrows: 0,
        maximum_arrows: usize::MAX,
        start: 1,
        stop: None,
        threads: std::thread::available_parallelism().map_or(1, usize::from),
        batch_size: 200,
        resolution_bound: None,
        calibration_only: false,
        record_survivors_only: false,
        output: None,
    };
    let values = env::args().skip(1).collect::<Vec<_>>();
    let mut position = 0;
    while position < values.len() {
        let flag = &values[position];
        if flag == "--calibration-only" {
            answer.calibration_only = true;
            position += 1;
            continue;
        }
        if flag == "--record-survivors-only" {
            answer.record_survivors_only = true;
            position += 1;
            continue;
        }
        let value = values
            .get(position + 1)
            .ok_or_else(|| format!("missing value after {flag}"))?;
        if flag == "--output" {
            answer.output = Some(PathBuf::from(value));
            position += 2;
            continue;
        }
        if flag == "--family" {
            answer.family = Family::parse(value)?;
            position += 2;
            continue;
        }
        if flag == "--field" {
            answer.field = FieldChoice::parse(value)?;
            position += 2;
            continue;
        }
        let parsed = value
            .parse::<usize>()
            .map_err(|_| format!("invalid integer for {flag}: {value}"))?;
        match flag.as_str() {
            "--vertices" => answer.vertices = parsed,
            "--min-arrows" => answer.minimum_arrows = parsed,
            "--max-arrows" => answer.maximum_arrows = parsed,
            "--start" => answer.start = parsed,
            "--stop" => answer.stop = Some(parsed),
            "--threads" => answer.threads = parsed,
            "--batch-size" => answer.batch_size = parsed,
            "--resolution-bound" => answer.resolution_bound = Some(parsed),
            _ => return Err(format!("unknown argument: {flag}")),
        }
        position += 2;
    }
    if answer.threads == 0 || answer.batch_size == 0 {
        return Err("threads and batch size must be positive".to_owned());
    }
    if answer.minimum_arrows > answer.maximum_arrows {
        return Err("minimum arrows cannot exceed maximum arrows".to_owned());
    }
    if answer.field != FieldChoice::Gf2
        && matches!(
            answer.family,
            Family::TwoBinomials | Family::TwoBinomialsPlusMonomial | Family::ThreeBinomials
        )
    {
        return Err(
            "odd-characteristic and rational searches currently support only one-binomial and \
             binomial-plus-monomial; multi-binomial canonicalization is GF(2)-specific"
                .to_owned(),
        );
    }
    Ok(answer)
}

fn main() -> Result<(), Box<dyn Error>> {
    let arguments = arguments()?;
    calibration(arguments.field)?;
    if arguments.calibration_only {
        return Ok(());
    }

    let generated_at = Instant::now();
    let all_candidates = generate_candidates(
        arguments.vertices,
        arguments.family,
        arguments.minimum_arrows,
        arguments.maximum_arrows,
    )?;
    let mut arrow_counts = BTreeMap::<usize, usize>::new();
    for candidate in &all_candidates {
        *arrow_counts.entry(candidate.arrows.len()).or_default() += 1;
    }
    let filtered = all_candidates
        .iter()
        .filter(|candidate| {
            (arguments.minimum_arrows..=arguments.maximum_arrows).contains(&candidate.arrows.len())
        })
        .collect::<Vec<_>>();
    let stop = arguments.stop.unwrap_or(filtered.len());
    if arguments.start == 0 || stop < arguments.start || stop > filtered.len() {
        return Err(format!(
            "range must satisfy 1 <= start <= stop <= {}",
            filtered.len()
        )
        .into());
    }
    let candidates = &filtered[arguments.start - 1..stop];
    let resolution_bound = arguments
        .resolution_bound
        .unwrap_or(2 * arguments.vertices + 2);
    println!(
        "GENERATED family={} field={} vertices={} all={} arrow_filtered={} selected={}-{} seconds={:.3}",
        arguments.family.name(),
        arguments.field.name(),
        arguments.vertices,
        all_candidates.len(),
        filtered.len(),
        arguments.start,
        stop,
        generated_at.elapsed().as_secs_f64()
    );
    println!("ARROW_COUNTS {arrow_counts:?}");

    let pool = rayon::ThreadPoolBuilder::new()
        .num_threads(arguments.threads)
        .build()?;
    let mut output = arguments
        .output
        .as_ref()
        .map(File::create)
        .transpose()?
        .map(BufWriter::new);
    if let Some(writer) = output.as_mut() {
        writeln!(writer, "# ar-map-small-acyclic-relations-v1")?;
        writeln!(writer, "# family={}", arguments.family.name())?;
        writeln!(writer, "# vertices={}", arguments.vertices)?;
        writeln!(
            writer,
            "# arrow_range={}-{}",
            arguments.minimum_arrows, arguments.maximum_arrows
        )?;
        writeln!(writer, "# range={}-{}", arguments.start, stop)?;
        writeln!(writer, "# field={}", arguments.field.name())?;
        writeln!(writer, "# module_side=right")?;
        writeln!(writer, "# qpa_engine=source-faithful-rust-port")?;
        writeln!(writer, "# qpa_crate_api=0.1.0")?;
        writeln!(writer, "# resolution_bound={resolution_bound}")?;
        writeln!(writer, "# encoding=zero-based vertices and arrow indices")?;
        writeln!(
            writer,
            "# recording={}",
            if arguments.record_survivors_only {
                "non-NOT_ONE_GORENSTEIN rows only"
            } else {
                "all rows"
            }
        )?;
        writeln!(
            writer,
            "id\tarrows\tfirst_path\tsecond_path\tmonomial_path\tthird_path\tfourth_path\tfifth_path\tsixth_path\tstatus\tdetail"
        )?;
    }

    let started = Instant::now();
    let mut counts = BTreeMap::<&'static str, usize>::new();
    let mut checked = 0;
    for batch in candidates.chunks(arguments.batch_size) {
        let results = pool.install(|| {
            batch
                .par_iter()
                .map(|candidate| {
                    (
                        candidate,
                        classify_in_field(candidate, resolution_bound, arguments.field),
                    )
                })
                .collect::<Vec<_>>()
        });
        for (candidate, result) in results {
            let status = result
                .map_err(|error| format!("candidate {} failed: {error}", candidate.identifier))?;
            *counts.entry(status.name()).or_default() += 1;
            if let Some(writer) = output.as_mut()
                && (!arguments.record_survivors_only
                    || !matches!(status, Classification::NotOneGorenstein))
            {
                writeln!(
                    writer,
                    "{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}",
                    candidate.identifier,
                    arrows_text(&candidate.arrows),
                    word_text(&candidate.first),
                    word_text(&candidate.second),
                    candidate
                        .monomial
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    candidate
                        .third
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    candidate
                        .fourth
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    candidate
                        .fifth
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    candidate
                        .sixth
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    status.name(),
                    status.detail()
                )?;
            }
            if matches!(status, Classification::Counterexample { .. }) {
                println!(
                    "COUNTEREXAMPLE id={} arrows={} relation={}+{} monomial={} second_relation={}+{} third_relation={}+{} {}",
                    candidate.identifier,
                    arrows_text(&candidate.arrows),
                    word_text(&candidate.first),
                    word_text(&candidate.second),
                    candidate
                        .monomial
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    candidate
                        .third
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    candidate
                        .fourth
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    candidate
                        .fifth
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    candidate
                        .sixth
                        .as_deref()
                        .map(word_text)
                        .unwrap_or_else(|| "-".to_owned()),
                    status.detail()
                );
            }
        }
        checked += batch.len();
        println!(
            "BATCH checked={checked}/{} counts={counts:?} seconds={:.3}",
            candidates.len(),
            started.elapsed().as_secs_f64()
        );
    }
    println!(
        "SUMMARY family={} vertices={} range={}-{} total={} counts={counts:?} seconds={:.3}",
        arguments.family.name(),
        arguments.vertices,
        arguments.start,
        stop,
        candidates.len(),
        started.elapsed().as_secs_f64()
    );
    if let Some(writer) = output.as_mut() {
        writeln!(writer, "# counts={counts:?}")?;
        writer.flush()?;
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::{Family, FieldChoice, calibration, generate_candidates};

    #[test]
    fn bound_quiver_builder_matches_reference_qpa_cases() {
        calibration(FieldChoice::Gf2).unwrap();
    }

    #[test]
    fn canonical_generator_matches_small_reference_counts() {
        assert_eq!(
            generate_candidates(3, Family::OneBinomial, 0, usize::MAX)
                .unwrap()
                .len(),
            0
        );
        assert_eq!(
            generate_candidates(4, Family::OneBinomial, 0, usize::MAX)
                .unwrap()
                .len(),
            12
        );
        assert_eq!(
            generate_candidates(5, Family::OneBinomial, 0, usize::MAX)
                .unwrap()
                .len(),
            852
        );
        assert_eq!(
            generate_candidates(5, Family::BinomialPlusMonomial, 0, usize::MAX)
                .unwrap()
                .len(),
            4_978
        );
        assert_eq!(
            generate_candidates(5, Family::TwoBinomials, 0, usize::MAX)
                .unwrap()
                .len(),
            2_954
        );
        assert_eq!(
            generate_candidates(5, Family::TwoBinomialsPlusMonomial, 0, usize::MAX)
                .unwrap()
                .len(),
            15_012
        );
        assert_eq!(
            generate_candidates(5, Family::ThreeBinomials, 0, usize::MAX)
                .unwrap()
                .len(),
            8_254
        );
    }
}
