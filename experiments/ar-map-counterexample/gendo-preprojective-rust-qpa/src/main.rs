use std::collections::BTreeMap;
use std::env;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::time::Instant;

use ar_map_qpa::classify_with_summand_cycles;
use qpa_core::api::coefficients::{Integer, Z2};
use qpa_core::{
    ArrowSpec, PathAlgebra, PathAlgebraModule, Quiver, QuiverAlgebra, VertexIndex,
    isomorphic_modules,
};
use qpa_gbnp::{
    all_indec_modules_of_length_at_most, end_of_basic_module_as_quiver_algebra,
    indec_projective_modules, quotient_by_relations,
};

#[derive(Debug)]
struct Options {
    start_mask: usize,
    end_mask: usize,
    resolution_bound: usize,
    periodicity_bound: usize,
    summand_class_bound: usize,
    output: PathBuf,
}

fn parse_usize(flag: &str, value: Option<String>) -> Result<usize, String> {
    value
        .ok_or_else(|| format!("missing value after {flag}"))?
        .parse()
        .map_err(|_| format!("invalid integer after {flag}"))
}

fn options() -> Result<Options, String> {
    let mut options = Options {
        start_mask: 1,
        end_mask: 512,
        resolution_bound: 12,
        periodicity_bound: 12,
        summand_class_bound: 64,
        output: PathBuf::from("gendo-preprojective-a3-gf2.tsv"),
    };
    let mut arguments = env::args().skip(1);
    while let Some(argument) = arguments.next() {
        match argument.as_str() {
            "--start-mask" => {
                options.start_mask = parse_usize(&argument, arguments.next())?;
            }
            "--end-mask" => {
                options.end_mask = parse_usize(&argument, arguments.next())?;
            }
            "--resolution-bound" => {
                options.resolution_bound = parse_usize(&argument, arguments.next())?;
            }
            "--periodicity-bound" => {
                options.periodicity_bound = parse_usize(&argument, arguments.next())?;
            }
            "--summand-class-bound" => {
                options.summand_class_bound = parse_usize(&argument, arguments.next())?;
            }
            "--output" => {
                options.output = PathBuf::from(
                    arguments
                        .next()
                        .ok_or_else(|| "missing value after --output".to_string())?,
                );
            }
            _ => return Err(format!("unknown argument {argument:?}")),
        }
    }
    if options.start_mask == 0 || options.start_mask >= options.end_mask || options.end_mask > 512 {
        return Err("mask interval must satisfy 1 <= start < end <= 512".to_string());
    }
    Ok(options)
}

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index + 1).expect("zero-based index becomes positive")
}

fn preprojective_a3() -> Result<QuiverAlgebra<Z2>, String> {
    let arrows = [(0, 1), (1, 0), (1, 2), (2, 1)];
    let quiver = Quiver::from_indexed(
        3,
        arrows
            .iter()
            .enumerate()
            .map(|(index, &(source, target))| {
                ArrowSpec::named(vertex(source), vertex(target), format!("a{index}"))
            })
            .collect(),
    )
    .map_err(|error| error.to_string())?;
    let parent = PathAlgebra::new(Z2, quiver).map_err(|error| error.to_string())?;
    let generators = parent.generators();
    let path = |first: usize, second: usize| {
        generators[3 + first]
            .multiply(&generators[3 + second])
            .expect("the preprojective paths are composable")
    };
    let relations = [
        path(0, 1),
        path(1, 0)
            .add(&path(2, 3))
            .expect("parallel paths can be added"),
        path(3, 2),
    ];
    let quotient = quotient_by_relations(parent, &relations).map_err(|error| error.to_string())?;
    Ok(QuiverAlgebra::Quotient(quotient))
}

fn nonprojective_indec_modules(
    algebra: &QuiverAlgebra<Z2>,
    projectives: &[PathAlgebraModule<Z2>],
) -> Result<Vec<PathAlgebraModule<Z2>>, String> {
    let modules = all_indec_modules_of_length_at_most(algebra, &Integer::from(5))
        .map_err(|error| error.to_string())?;
    let mut answer = Vec::new();
    for module in modules {
        let mut projective = false;
        for candidate in projectives {
            if isomorphic_modules(candidate, &module).map_err(|error| error.to_string())? {
                projective = true;
                break;
            }
        }
        if !projective {
            answer.push(module);
        }
    }
    if answer.len() != 9 {
        return Err(format!(
            "expected 9 nonprojective indecomposables, found {}",
            answer.len()
        ));
    }
    Ok(answer)
}

fn selected_indices(mask: usize, count: usize) -> Vec<usize> {
    (0..count)
        .filter(|&index| mask & (1 << index) != 0)
        .collect()
}

fn dimension_certificate(selected: &[usize], modules: &[PathAlgebraModule<Z2>]) -> String {
    selected
        .iter()
        .map(|&index| {
            modules[index]
                .dimension_vector()
                .iter()
                .map(usize::to_string)
                .collect::<Vec<_>>()
                .join(",")
        })
        .collect::<Vec<_>>()
        .join(";")
}

fn main() -> Result<(), String> {
    let options = options()?;
    if let Some(parent) = options.output.parent()
        && !parent.as_os_str().is_empty()
    {
        std::fs::create_dir_all(parent).map_err(|error| error.to_string())?;
    }
    let mut output = BufWriter::new(
        File::create(&options.output)
            .map_err(|error| format!("could not create {}: {error}", options.output.display()))?,
    );

    let base = preprojective_a3()?;
    let projectives = indec_projective_modules(&base).map_err(|error| error.to_string())?;
    let nonprojectives = nonprojective_indec_modules(&base, &projectives)?;

    writeln!(output, "# field=GF(2)").map_err(|error| error.to_string())?;
    writeln!(output, "# engine=Rust QPA stable API").map_err(|error| error.to_string())?;
    writeln!(
        output,
        "# base=preprojective-A3 resolution_bound={} periodicity_bound={} summand_class_bound={}",
        options.resolution_bound, options.periodicity_bound, options.summand_class_bound
    )
    .map_err(|error| error.to_string())?;
    writeln!(
        output,
        "mask\tselected_modules\tselected_dimension_vectors\tend_vertices\tstatus\tdetail\telapsed_ms"
    )
    .map_err(|error| error.to_string())?;

    let total = options.end_mask - options.start_mask;
    let mut counts = BTreeMap::<String, usize>::new();
    for (offset, mask) in (options.start_mask..options.end_mask).enumerate() {
        let started = Instant::now();
        let selected = selected_indices(mask, nonprojectives.len());
        let selected_modules = selected
            .iter()
            .map(|index| (index + 1).to_string())
            .collect::<Vec<_>>()
            .join(",");
        let dimensions = dimension_certificate(&selected, &nonprojectives);
        let mut summands = projectives.clone();
        summands.extend(selected.iter().map(|&index| nonprojectives[index].clone()));

        let converted = end_of_basic_module_as_quiver_algebra(&summands)
            .map_err(|error| format!("mask {mask}: endomorphism conversion failed: {error}"))?;
        let classification = classify_with_summand_cycles(
            converted.algebra(),
            options.resolution_bound,
            options.periodicity_bound,
            options.summand_class_bound,
        )?;
        *counts.entry(classification.name().to_string()).or_default() += 1;
        writeln!(
            output,
            "{mask}\t{selected_modules}\t{dimensions}\t{}\t{}\t{}\t{}",
            converted.algebra().quiver().number_of_vertices(),
            classification.name(),
            classification.detail(),
            started.elapsed().as_millis(),
        )
        .map_err(|error| error.to_string())?;
        output.flush().map_err(|error| error.to_string())?;

        if (offset + 1).is_multiple_of(25) || offset + 1 == total {
            eprintln!(
                "checked={}/{} mask={} counts={counts:?}",
                offset + 1,
                total,
                mask
            );
        }
    }
    eprintln!("output={} counts={counts:?}", options.output.display());
    Ok(())
}
