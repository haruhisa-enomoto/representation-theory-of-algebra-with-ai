//! Differential test: Bardzell chain-automaton Ext dimensions (thread
//! tau-hochschild, experiments/tau-hochschild/monomial-coplus/search.py)
//! against the source-faithful Rust QPA port.
//!
//! Reads the case stream produced by emit_diff_cases.py on stdin.  For each
//! monomial bound quiver algebra it computes the minimal projective
//! resolutions of the simple (right) QPA modules up to the degree present in
//! the case data and extracts dim Ext^n(S_x, S_y) as the multiplicity of the
//! projective at vertex y in the degree-n term (top of the term).  The case
//! carries two predicted tables, DIRECT (left convention) and OP (opposite
//! algebra); the harness reports which one the QPA computation matches, and
//! fails if neither matches or the matching convention is inconsistent
//! across cases.

use std::collections::BTreeMap;
use std::io::Read;

use qpa_core::api::coefficients::{Integer, Z2};
use qpa_core::{ArrowSpec, PathAlgebra, Quiver, QuiverAlgebra, VertexIndex, top_of_module};
use qpa_gbnp::{projective_resolution, quotient_by_relations, simple_modules};

type Table = BTreeMap<(usize, usize, usize), usize>;

#[derive(Debug, Default)]
struct Case {
    id: usize,
    vertices: usize,
    arrows: Vec<(usize, usize)>,
    relations: Vec<Vec<usize>>,
    direct: Table,
    op: Table,
    max_degree: usize,
}

fn parse_cases(text: &str) -> Result<Vec<Case>, String> {
    let mut cases = Vec::new();
    let mut current: Option<Case> = None;
    for line in text.lines() {
        let tokens: Vec<&str> = line.split_whitespace().collect();
        match tokens.as_slice() {
            ["CASE", id] => {
                let mut case = Case::default();
                case.id = id.parse().map_err(|_| "bad CASE id")?;
                current = Some(case);
            }
            ["V", n] => {
                current.as_mut().ok_or("V outside CASE")?.vertices =
                    n.parse().map_err(|_| "bad V")?;
            }
            ["ARROWS", rest @ ..] => {
                let case = current.as_mut().ok_or("ARROWS outside CASE")?;
                for token in rest {
                    let (s, t) = token.split_once('-').ok_or("bad arrow token")?;
                    case.arrows.push((
                        s.parse().map_err(|_| "bad arrow src")?,
                        t.parse().map_err(|_| "bad arrow tgt")?,
                    ));
                }
            }
            ["RELS", rest @ ..] => {
                let case = current.as_mut().ok_or("RELS outside CASE")?;
                for token in rest {
                    let word: Result<Vec<usize>, _> =
                        token.split('.').map(str::parse).collect();
                    case.relations.push(word.map_err(|_| "bad relation token")?);
                }
            }
            [kind @ ("DIRECT" | "OP"), x, n, y, d] => {
                let case = current.as_mut().ok_or("row outside CASE")?;
                let key = (
                    x.parse().map_err(|_| "bad x")?,
                    n.parse().map_err(|_| "bad n")?,
                    y.parse().map_err(|_| "bad y")?,
                );
                let dim: usize = d.parse().map_err(|_| "bad dim")?;
                case.max_degree = case.max_degree.max(key.1);
                if *kind == "DIRECT" {
                    case.direct.insert(key, dim);
                } else {
                    case.op.insert(key, dim);
                }
            }
            ["END"] => cases.push(current.take().ok_or("END outside CASE")?),
            [] => {}
            other => return Err(format!("unrecognized line: {other:?}")),
        }
    }
    Ok(cases)
}

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index + 1).expect("vertices are zero-based, QPA one-based")
}

fn qpa_table(case: &Case) -> Result<Table, String> {
    let arrow_specs = case
        .arrows
        .iter()
        .enumerate()
        .map(|(index, &(source, target))| {
            ArrowSpec::named(vertex(source), vertex(target), format!("a{index}"))
        })
        .collect::<Vec<_>>();
    let quiver =
        Quiver::from_indexed(case.vertices, arrow_specs).map_err(|error| error.to_string())?;
    let parent = PathAlgebra::new(Z2, quiver).map_err(|error| error.to_string())?;
    let generators = parent.generators().to_vec();
    let mut relation_elements = Vec::new();
    for word in &case.relations {
        let (&first, rest) = word.split_first().ok_or("empty relation")?;
        let mut element = generators[case.vertices + first].clone();
        for &arrow in rest {
            element = element
                .multiply(&generators[case.vertices + arrow])
                .map_err(|error| error.to_string())?;
        }
        relation_elements.push(element);
    }
    let quotient =
        quotient_by_relations(parent, &relation_elements).map_err(|error| error.to_string())?;
    let algebra = QuiverAlgebra::Quotient(quotient);
    let simples = simple_modules(&algebra).map_err(|error| error.to_string())?;
    let mut table = Table::new();
    for (x, simple) in simples.iter().enumerate() {
        let resolution = projective_resolution(simple).map_err(|error| error.to_string())?;
        for n in 0..=case.max_degree {
            let term = resolution
                .object(&Integer::from(n))
                .map_err(|error| error.to_string())?;
            let tops = top_of_module(term)
                .map_err(|error| error.to_string())?
                .dimension_vector()
                .to_vec();
            for (y, &mult) in tops.iter().enumerate() {
                if mult > 0 {
                    table.insert((x, n, y), mult);
                }
            }
        }
    }
    Ok(table)
}

fn main() -> Result<(), String> {
    let mut input = String::new();
    std::io::stdin()
        .read_to_string(&mut input)
        .map_err(|error| error.to_string())?;
    let cases = parse_cases(&input)?;
    if cases.is_empty() {
        return Err("no cases on stdin".to_owned());
    }
    let mut convention: Option<&'static str> = None;
    for case in &cases {
        let computed = qpa_table(case)?;
        let matched = if computed == case.direct {
            "DIRECT"
        } else if computed == case.op {
            "OP"
        } else {
            let sample: Vec<_> = computed
                .iter()
                .filter(|(key, dim)| case.direct.get(key) != Some(dim))
                .take(5)
                .collect();
            return Err(format!(
                "case {}: QPA table matches neither prediction; \
                 first direct mismatches: {sample:?}",
                case.id
            ));
        };
        match convention {
            None => convention = Some(matched),
            Some(previous) if previous == matched => {}
            Some(previous) => {
                return Err(format!(
                    "case {}: inconsistent convention {matched} after {previous}",
                    case.id
                ));
            }
        }
        println!("case {}: OK ({matched})", case.id);
    }
    println!(
        "ALL {} CASES PASSED, convention = {}",
        cases.len(),
        convention.unwrap_or("?")
    );
    Ok(())
}
