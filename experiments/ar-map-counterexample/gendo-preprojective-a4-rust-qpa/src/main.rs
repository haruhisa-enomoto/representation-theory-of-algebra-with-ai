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
    all_indec_modules_of_length_at_most, end_of_basic_module_as_quiver_algebra_with_bound,
    ext_over_algebra, indec_projective_modules, quotient_by_relations,
};

#[derive(Debug)]
struct Options {
    start_index: usize,
    end_index: Option<usize>,
    subset_size: Option<usize>,
    rigid_only: bool,
    conversion_bound: usize,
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
        start_index: 0,
        end_index: None,
        subset_size: None,
        rigid_only: false,
        conversion_bound: 8,
        resolution_bound: 2,
        periodicity_bound: 2,
        summand_class_bound: 64,
        output: PathBuf::from("gendo-preprojective-a4-single-pairs-gf2.tsv"),
    };
    let mut output_explicit = false;
    let mut arguments = env::args().skip(1);
    while let Some(argument) = arguments.next() {
        match argument.as_str() {
            "--start-index" => {
                options.start_index = parse_usize(&argument, arguments.next())?;
            }
            "--end-index" => {
                options.end_index = Some(parse_usize(&argument, arguments.next())?);
            }
            "--subset-size" => {
                options.subset_size = Some(parse_usize(&argument, arguments.next())?);
            }
            "--rigid-only" => {
                options.rigid_only = true;
            }
            "--conversion-bound" => {
                options.conversion_bound = parse_usize(&argument, arguments.next())?;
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
                output_explicit = true;
                options.output = PathBuf::from(
                    arguments
                        .next()
                        .ok_or_else(|| "missing value after --output".to_string())?,
                );
            }
            _ => return Err(format!("unknown argument {argument:?}")),
        }
    }
    if options.subset_size == Some(0) || options.subset_size.is_some_and(|size| size > 30) {
        return Err("subset size must satisfy 1 <= size <= 30".to_string());
    }
    if let Some(size) = options.subset_size
        && !output_explicit
    {
        options.output = if size == 3 {
            PathBuf::from("gendo-preprojective-a4-triples-gf2.tsv")
        } else {
            PathBuf::from(format!("gendo-preprojective-a4-size-{size}-gf2.tsv"))
        };
    }
    Ok(options)
}

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index + 1).expect("zero-based index becomes positive")
}

fn preprojective_a4() -> Result<QuiverAlgebra<Z2>, String> {
    let size = 4;
    let mut arrows = Vec::new();
    for source in 0..size - 1 {
        arrows.push((source, source + 1));
        arrows.push((source + 1, source));
    }
    let quiver = Quiver::from_indexed(
        size,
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
        generators[size + first]
            .multiply(&generators[size + second])
            .expect("the preprojective paths are composable")
    };
    let relations = [
        path(0, 1),
        path(1, 0)
            .add(&path(2, 3))
            .expect("parallel paths can be added"),
        path(3, 2)
            .add(&path(4, 5))
            .expect("parallel paths can be added"),
        path(5, 4),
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
    if answer.len() != 30 {
        return Err(format!(
            "expected 30 nonprojective indecomposables, found {}",
            answer.len()
        ));
    }
    Ok(answer)
}

fn fixed_size_selections(count: usize, size: usize) -> Vec<Vec<usize>> {
    fn extend(
        count: usize,
        size: usize,
        next: usize,
        selection: &mut Vec<usize>,
        answer: &mut Vec<Vec<usize>>,
    ) {
        if selection.len() == size {
            answer.push(selection.clone());
            return;
        }
        let needed = size - selection.len();
        for index in next..=count - needed {
            selection.push(index);
            extend(count, size, index + 1, selection, answer);
            selection.pop();
        }
    }

    let mut answer = Vec::new();
    extend(count, size, 0, &mut Vec::new(), &mut answer);
    answer
}

fn selections(count: usize, subset_size: Option<usize>) -> Vec<Vec<usize>> {
    if let Some(size) = subset_size {
        return fixed_size_selections(count, size);
    }
    let mut selections = Vec::with_capacity(count + count * (count - 1) / 2);
    for first in 0..count {
        selections.push(vec![first]);
        for second in first + 1..count {
            selections.push(vec![first, second]);
        }
    }
    selections
}

fn rigid_compatibility(modules: &[PathAlgebraModule<Z2>]) -> Result<Vec<Vec<bool>>, String> {
    let mut compatibility = vec![vec![false; modules.len()]; modules.len()];
    for (source, source_module) in modules.iter().enumerate() {
        for (target, target_module) in modules.iter().enumerate() {
            compatibility[source][target] = ext_over_algebra(source_module, target_module)
                .map_err(|error| error.to_string())?
                .dimension()
                == 0;
        }
    }
    Ok(compatibility)
}

fn rigid_selection(selection: &[usize], compatibility: &[Vec<bool>]) -> bool {
    selection.iter().all(|&source| {
        selection
            .iter()
            .all(|&target| compatibility[source][target])
    })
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

    let base = preprojective_a4()?;
    let projectives = indec_projective_modules(&base).map_err(|error| error.to_string())?;
    let nonprojectives = nonprojective_indec_modules(&base, &projectives)?;
    let mut selections = selections(nonprojectives.len(), options.subset_size);
    if options.rigid_only {
        let compatibility = rigid_compatibility(&nonprojectives)?;
        selections.retain(|selection| rigid_selection(selection, &compatibility));
        eprintln!(
            "rigid_subset_size={} rigid_selections={}",
            options
                .subset_size
                .map_or_else(|| "1,2".to_string(), |size| size.to_string()),
            selections.len()
        );
    }
    let end_index = options.end_index.unwrap_or(selections.len());
    if options.start_index >= end_index || end_index > selections.len() {
        return Err(format!(
            "index interval must satisfy 0 <= start < end <= {}",
            selections.len()
        ));
    }

    writeln!(output, "# field=GF(2)").map_err(|error| error.to_string())?;
    writeln!(output, "# engine=Rust QPA stable API").map_err(|error| error.to_string())?;
    writeln!(output, "# module_side=right").map_err(|error| error.to_string())?;
    let subset_sizes = options
        .subset_size
        .map_or_else(|| "1,2".to_string(), |size| size.to_string());
    writeln!(
        output,
        "# base=preprojective-A4 module_length_bound=5 subset_sizes={} rigid_only={} conversion_bound={} resolution_bound={} periodicity_bound={} summand_class_bound={}",
        subset_sizes,
        options.rigid_only,
        options.conversion_bound,
        options.resolution_bound,
        options.periodicity_bound,
        options.summand_class_bound
    )
    .map_err(|error| error.to_string())?;
    writeln!(
        output,
        "index\tselected_modules\tselected_dimension_vectors\tend_vertices\trelation_search_bound\trelation_final_length\tstatus\tdetail\telapsed_ms"
    )
    .map_err(|error| error.to_string())?;

    let total = end_index - options.start_index;
    let mut counts = BTreeMap::<String, usize>::new();
    for (offset, selection_index) in (options.start_index..end_index).enumerate() {
        let started = Instant::now();
        let selected = &selections[selection_index];
        let selected_modules = selected
            .iter()
            .map(|index| (index + 1).to_string())
            .collect::<Vec<_>>()
            .join(",");
        let dimensions = dimension_certificate(selected, &nonprojectives);
        let mut summands = projectives.clone();
        summands.extend(selected.iter().map(|&index| nonprojectives[index].clone()));

        let converted =
            end_of_basic_module_as_quiver_algebra_with_bound(&summands, options.conversion_bound)
                .map_err(|error| {
                format!("index {selection_index}: endomorphism conversion failed: {error}")
            })?;
        if converted.relations_may_be_incomplete() {
            return Err(format!(
                "index {selection_index}: relation search may be incomplete at bound {}",
                options.conversion_bound
            ));
        }
        let classification = classify_with_summand_cycles(
            converted.algebra(),
            options.resolution_bound,
            options.periodicity_bound,
            options.summand_class_bound,
        )?;
        *counts.entry(classification.name().to_string()).or_default() += 1;
        writeln!(
            output,
            "{selection_index}\t{selected_modules}\t{dimensions}\t{}\t{}\t{}\t{}\t{}\t{}",
            converted.algebra().quiver().number_of_vertices(),
            converted.search_bound(),
            converted.final_search_length(),
            classification.name(),
            classification.detail(),
            started.elapsed().as_millis(),
        )
        .map_err(|error| error.to_string())?;
        output.flush().map_err(|error| error.to_string())?;

        if (offset + 1).is_multiple_of(25) || offset + 1 == total {
            eprintln!(
                "checked={}/{} index={} counts={counts:?}",
                offset + 1,
                total,
                selection_index
            );
        }
    }
    writeln!(output, "# counts={counts:?}").map_err(|error| error.to_string())?;
    output.flush().map_err(|error| error.to_string())?;
    eprintln!("output={} counts={counts:?}", options.output.display());
    Ok(())
}
