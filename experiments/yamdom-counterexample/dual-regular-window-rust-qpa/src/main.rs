//! Thread yamdom-counterexample: the dual-regular Ext window of local algebras.
//!
//! For a connected non-selfinjective algebra A, Mueller's theorem gives
//! domdim End_A(A + D(A)) = W(A) + 1 with
//! W(A) = inf{ i >= 1 : Ext_A^i(D(A), A) != 0 }.
//! For local A the endomorphism algebra has exactly two simple modules, so
//! every local algebra with W(A) >= 2 beats the known dominant-dimension
//! record 3 at two simples (Marczinzik--Owens arXiv:2505.12915), and a family
//! with unbounded W(A) refutes Yamagata's conjecture.
//!
//! All algebra and module computations run through the source-faithful Rust
//! QPA port (qpa-core / qpa-gbnp).  This binary only generates candidate
//! presentations, calls the port, and reports.
//!
//! Subcommands:
//!   calibrate            reproduce the Marczinzik--Owens example end to end
//!   probe <spec-json>    analyze one candidate presentation (see parse_spec)

use qpa_core::api::coefficients::{Integer, Q, Ring, Z2, Zp};
use qpa_core::quotient::AlgebraDimension;
use qpa_core::{ArrowSpec, PathAlgebra, PathAlgebraElement, Quiver, QuiverAlgebra, VertexIndex};
use qpa_gbnp::{
    DominantDimensionResult, dominant_dimension_of_algebra,
    end_of_basic_module_as_quiver_algebra_with_bound, ext_over_algebra, indec_injective_modules,
    indec_projective_modules, is_selfinjective_algebra, nth_syzygy, quotient_by_relations,
};

use qpa_core::api::coefficients::Field;

fn algebra_dimension<F: Field>(algebra: &QuiverAlgebra<F>) -> Result<Option<usize>, String> {
    match algebra {
        QuiverAlgebra::Path(_) => Err("expected a quotient algebra".into()),
        QuiverAlgebra::Quotient(quotient) => match quotient.dimension().map_err(|e| e.to_string())?
        {
            AlgebraDimension::Finite(n) => Ok(usize::try_from(n).ok()),
            AlgebraDimension::Infinite => Ok(None),
        },
    }
}

/// One relator: an integer linear combination of words in the loops.
/// Word letters are loop indices (0 = a, 1 = b, ...).
type Relator = Vec<(i64, Vec<usize>)>;

#[derive(Clone, Debug)]
struct Spec {
    /// 0 = rationals, otherwise the prime p for GF(p).
    characteristic: u64,
    loops: usize,
    /// General quiver: vertex count and arrow (source, target) pairs
    /// (1-based).  Empty = use `loops` loops at one vertex.
    vertices: usize,
    arrows: Vec<(usize, usize)>,
    relators: Vec<Relator>,
    /// Ext window search depth.
    depth: usize,
    /// End-algebra construction: 0 = skip, otherwise the search bound for
    /// EndOfBasicModuleAsQuiverAlgebra and the domdim bound.
    certify_bound: usize,
    /// Optional cyclic-module generator for rigid-module analysis (mode
    /// `rigid`): the module is u*A inside the regular module.
    module_u: Option<Relator>,
    /// Optional 2x2 matrix entries g11, g12, g21, g22 for mode `pair`.
    pair_entries: [Option<Relator>; 4],
    /// Mode `sub`: copies of the regular module and generator combo rows.
    sub_copies: usize,
    sub_generators: Vec<Vec<Option<Relator>>>,
}

#[derive(Debug, Default)]
struct Report {
    dimension: Option<usize>,
    selfinjective: Option<bool>,
    ext_dims: Vec<usize>,
    window: Option<usize>,
    end_vertices: Option<usize>,
    end_dimension: Option<usize>,
    end_domdim: Option<String>,
    notes: Vec<String>,
}

fn one_vertex_quiver(loops: usize) -> Result<Quiver, String> {
    let v = VertexIndex::new(1).expect("vertex 1");
    let names = ["a", "b", "c", "d", "e"];
    let arrows = (0..loops)
        .map(|i| ArrowSpec::named(v, v, names[i]))
        .collect::<Vec<_>>();
    Quiver::from_indexed(1, arrows).map_err(|e| e.to_string())
}

fn spec_quiver(spec: &Spec) -> Result<Quiver, String> {
    if spec.vertices == 0 {
        return one_vertex_quiver(spec.loops);
    }
    let names = ["a", "b", "c", "d", "e", "f", "g", "h"];
    let arrows = spec
        .arrows
        .iter()
        .enumerate()
        .map(|(i, &(src, tgt))| {
            Ok(ArrowSpec::named(
                VertexIndex::new(src).ok_or("bad vertex index")?,
                VertexIndex::new(tgt).ok_or("bad vertex index")?,
                names[i],
            ))
        })
        .collect::<Result<Vec<_>, String>>()?;
    Quiver::from_indexed(spec.vertices, arrows).map_err(|e| e.to_string())
}

/// Build the quotient algebra for a spec over field F; `scalar` embeds i64.
fn build_algebra<F>(
    field: F,
    spec: &Spec,
    scalar: impl Fn(i64) -> F::Element,
) -> Result<QuiverAlgebra<F>, String>
where
    F: qpa_core::coefficient::QpaCoefficientField,
{
    let quiver = spec_quiver(spec)?;
    let vertex_count = quiver.number_of_vertices();
    let parent = PathAlgebra::new(field, quiver).map_err(|e| e.to_string())?;
    let generators = parent.generators().to_vec();
    let mut relators: Vec<PathAlgebraElement<F>> = Vec::new();
    for relator in &spec.relators {
        let mut sum: Option<PathAlgebraElement<F>> = None;
        for (coefficient, word) in relator {
            if word.is_empty() {
                return Err("empty word in relator".into());
            }
            let mut term = generators[vertex_count + word[0]].clone();
            for &letter in &word[1..] {
                term = term
                    .multiply(&generators[vertex_count + letter])
                    .map_err(|e| e.to_string())?;
            }
            if term.is_zero() {
                return Err("noncomposable word in relator".into());
            }
            let term = term
                .scale_right(&scalar(*coefficient))
                .map_err(|e| e.to_string())?;
            sum = Some(match sum {
                None => term,
                Some(acc) => acc.add(&term).map_err(|e| e.to_string())?,
            });
        }
        relators.push(sum.ok_or("empty relator")?);
    }
    let quotient = quotient_by_relations(parent, &relators).map_err(|e| e.to_string())?;
    Ok(QuiverAlgebra::Quotient(quotient))
}

fn analyze<F>(algebra: &QuiverAlgebra<F>, spec: &Spec) -> Result<Report, String>
where
    F: qpa_core::coefficient::QpaCoefficientField,
{
    let mut report = Report::default();
    let Some(dimension) = algebra_dimension(algebra)? else {
        report.notes.push("infinite-dimensional".into());
        return Ok(report);
    };
    report.dimension = Some(dimension);
    let selfinjective = is_selfinjective_algebra(algebra)
        .map_err(|e| format!("{e:?}"))?
        .ok_or("selfinjectivity unavailable")?;
    report.selfinjective = Some(selfinjective);
    if selfinjective {
        return Ok(report);
    }
    let projectives = indec_projective_modules(algebra).map_err(|e| format!("{e:?}"))?;
    let injectives = indec_injective_modules(algebra).map_err(|e| format!("{e:?}"))?;
    let regular = if projectives.len() == 1 {
        projectives[0].clone()
    } else {
        qpa_core::direct_sum_of_qpa_modules(&projectives)
            .map_err(|e| format!("{e:?}"))?
            .ok_or("direct sum unavailable")?
    };
    let regular = &regular;
    let dual_regular = if injectives.len() == 1 {
        injectives[0].clone()
    } else {
        qpa_core::direct_sum_of_qpa_modules(&injectives)
            .map_err(|e| format!("{e:?}"))?
            .ok_or("direct sum unavailable")?
    };
    let dual_regular = &dual_regular;
    for degree in 1..=spec.depth {
        let shifted = nth_syzygy(dual_regular, &Integer::from(degree as i64 - 1))
            .map_err(|e| format!("{e:?}"))?;
        let ext = ext_over_algebra(&shifted, regular).map_err(|e| format!("{e:?}"))?;
        let dim = ext.basis().len();
        report.ext_dims.push(dim);
        if dim != 0 {
            report.window = Some(degree);
            break;
        }
    }
    if report.window.is_none() {
        report
            .notes
            .push(format!("window exceeds depth {}", spec.depth));
    }
    let interesting = report.window.map_or(true, |w| w >= 2);
    if spec.certify_bound > 0 && interesting && projectives.len() == 1 {
        let end = end_of_basic_module_as_quiver_algebra_with_bound(
            &[regular.clone(), dual_regular.clone()],
            spec.certify_bound,
        )
        .map_err(|e| format!("{e:?}"))?;
        if end.relations_may_be_incomplete() {
            report
                .notes
                .push("end relations may be incomplete at bound".into());
        }
        let end_algebra = end.into_algebra();
        report.end_vertices = Some(end_algebra.quiver().number_of_vertices());
        report.end_dimension = algebra_dimension(&end_algebra)?;
        let domdim =
            dominant_dimension_of_algebra(&end_algebra, &Integer::from(spec.certify_bound as i64))
                .map_err(|e| format!("{e:?}"))?;
        report.end_domdim = Some(match domdim {
            None => "unavailable".to_string(),
            Some(DominantDimensionResult::Finite(n)) => n.to_string(),
            Some(DominantDimensionResult::Infinite) => "infinite".to_string(),
            Some(DominantDimensionResult::ExceedsBound) => "exceeds-bound".to_string(),
        });
    }
    Ok(report)
}

fn run_spec(spec: &Spec) -> Result<Report, String> {
    if spec.characteristic == 0 {
        let algebra = build_algebra(Q, spec, |n| {
            qpa_core::api::coefficients::Rational::from(n)
        })?;
        analyze(&algebra, spec)
    } else if spec.characteristic == 2 {
        let algebra = build_algebra(Z2, spec, |n| {
            let residue = n.rem_euclid(2) as u64;
            Z2.nth(residue.into())
        })?;
        analyze(&algebra, spec)
    } else {
        let p = spec.characteristic as u32;
        let field = Zp::new(p);
        let algebra = build_algebra(field.clone(), spec, move |n| {
            let residue = n.rem_euclid(p as i64) as u64;
            field.nth(residue.into())
        })?;
        analyze(&algebra, spec)
    }
}

fn print_report(label: &str, report: &Report) {
    println!(
        "{label}: dim={:?} selfinjective={:?} ext(D(A),A)={:?} window={:?} \
         end_vertices={:?} end_dim={:?} end_domdim={:?} notes={:?}",
        report.dimension,
        report.selfinjective,
        report.ext_dims,
        report.window,
        report.end_vertices,
        report.end_dimension,
        report.end_domdim,
        report.notes
    );
}

/// Spec syntax: "char=0; loops=2; depth=6; certify=12; rel= 1*aa; rel= 1*ab + 1*bb + 1*bba".
fn parse_spec(text: &str) -> Result<Spec, String> {
    let mut spec = Spec {
        characteristic: 0,
        vertices: 0,
        arrows: Vec::new(),
        loops: 2,
        relators: Vec::new(),
        depth: 6,
        certify_bound: 0,
        module_u: None,
        pair_entries: [None, None, None, None],
        sub_copies: 2,
        sub_generators: Vec::new(),
    };
    for part in text.split(';') {
        let part = part.trim();
        if part.is_empty() {
            continue;
        }
        let (key, value) = part.split_once('=').ok_or_else(|| format!("bad part {part}"))?;
        let value = value.trim();
        match key.trim() {
            "char" => spec.characteristic = value.parse().map_err(|_| "bad char")?,
            "vertices" => spec.vertices = value.parse().map_err(|_| "bad vertices")?,
            "arrows" => {
                for token in value.split(',') {
                    let (src, tgt) = token
                        .trim()
                        .split_once('-')
                        .ok_or("bad arrow token")?;
                    spec.arrows.push((
                        src.trim().parse().map_err(|_| "bad arrow source")?,
                        tgt.trim().parse().map_err(|_| "bad arrow target")?,
                    ));
                }
            }
            "loops" => spec.loops = value.parse().map_err(|_| "bad loops")?,
            "depth" => spec.depth = value.parse().map_err(|_| "bad depth")?,
            "certify" => spec.certify_bound = value.parse().map_err(|_| "bad certify")?,
            "copies" => spec.sub_copies = value.parse().map_err(|_| "bad copies")?,
            "gen" => {
                let mut row = Vec::new();
                for part in value.split('|') {
                    let part = part.trim();
                    if part == "0" || part.is_empty() {
                        row.push(None);
                        continue;
                    }
                    let mut relator = Relator::new();
                    for term in part.split('+') {
                        let term = term.trim();
                        let (coeff, word) = term
                            .split_once('*')
                            .ok_or_else(|| format!("bad term {term}"))?;
                        let coefficient: i64 =
                            coeff.trim().parse().map_err(|_| "bad coefficient")?;
                        let letters = word
                            .trim()
                            .chars()
                            .map(|c| match c {
                                'a' => Ok(0),
                                'b' => Ok(1),
                                'c' => Ok(2),
                                'd' => Ok(3),
                                'e' => Ok(4),
                                other => Err(format!("bad letter {other}")),
                            })
                            .collect::<Result<Vec<usize>, String>>()?;
                        relator.push((coefficient, letters));
                    }
                    row.push(Some(relator));
                }
                spec.sub_generators.push(row);
            }
            "rel" | "u" | "g11" | "g12" | "g21" | "g22" => {
                let mut relator = Relator::new();
                for term in value.split('+') {
                    let term = term.trim();
                    let (coeff, word) = term
                        .split_once('*')
                        .ok_or_else(|| format!("bad term {term}"))?;
                    let coefficient: i64 = coeff.trim().parse().map_err(|_| "bad coefficient")?;
                    let letters = word
                        .trim()
                        .chars()
                        .map(|c| match c {
                            'a' => Ok(0),
                            'b' => Ok(1),
                            'c' => Ok(2),
                            'd' => Ok(3),
                            'e' => Ok(4),
                            'f' => Ok(5),
                            'g' => Ok(6),
                            'h' => Ok(7),
                            other => Err(format!("bad letter {other}")),
                        })
                        .collect::<Result<Vec<usize>, String>>()?;
                    relator.push((coefficient, letters));
                }
                match key.trim() {
                    "u" => spec.module_u = Some(relator),
                    "g11" => spec.pair_entries[0] = Some(relator),
                    "g12" => spec.pair_entries[1] = Some(relator),
                    "g21" => spec.pair_entries[2] = Some(relator),
                    "g22" => spec.pair_entries[3] = Some(relator),
                    _ => spec.relators.push(relator),
                }
            }
            other => return Err(format!("unknown key {other}")),
        }
    }
    Ok(spec)
}

fn marczinzik_owens_spec(characteristic: u64) -> Spec {
    Spec {
        characteristic,
        loops: 2,
        vertices: 0,
        arrows: Vec::new(),
        relators: vec![
            vec![(1, vec![0, 0])],
            vec![(1, vec![0, 1]), (1, vec![1, 1]), (1, vec![1, 1, 0])],
        ],
        depth: 6,
        certify_bound: 12,
        module_u: None,
        pair_entries: [None, None, None, None],
    sub_copies: 2,
    sub_generators: Vec::new(),
    }
}

/// Render a spec back to the probe syntax.
fn spec_string(spec: &Spec) -> String {
    let names = ['a', 'b', 'c', 'd', 'e'];
    let mut parts = vec![
        format!("char={}", spec.characteristic),
        format!("loops={}", spec.loops),
        format!("depth={}", spec.depth),
        format!("certify={}", spec.certify_bound),
    ];
    if spec.vertices > 0 {
        parts.push(format!("vertices={}", spec.vertices));
        parts.push(format!(
            "arrows={}",
            spec.arrows
                .iter()
                .map(|(s, t)| format!("{s}-{t}"))
                .collect::<Vec<_>>()
                .join(",")
        ));
    }
    let render = |relator: &Relator| -> String {
        relator
            .iter()
            .map(|(coefficient, word)| {
                let w: String = word.iter().map(|&l| names[l]).collect();
                format!("{coefficient}*{w}")
            })
            .collect::<Vec<_>>()
            .join(" + ")
    };
    for relator in &spec.relators {
        parts.push(format!("rel={}", render(relator)));
    }
    if let Some(u) = &spec.module_u {
        parts.push(format!("u={}", render(u)));
    }
    for (label, entry) in ["g11", "g12", "g21", "g22"].iter().zip(&spec.pair_entries) {
        if let Some(relator) = entry {
            parts.push(format!("{label}={}", render(relator)));
        }
    }
    if spec.sub_copies != 2 {
        parts.push(format!("copies={}", spec.sub_copies));
    }
    for row in &spec.sub_generators {
        let slots: Vec<String> = row
            .iter()
            .map(|slot| slot.as_ref().map_or("0".to_string(), |r| render(r)))
            .collect();
        parts.push(format!("gen={}", slots.join(" | ")));
    }
    parts.join("; ")
}

/// Snapshot the current executable so sweeps survive rebuilds of the target.
fn worker_exe() -> Result<std::path::PathBuf, String> {
    use std::sync::OnceLock;
    static SNAPSHOT: OnceLock<std::path::PathBuf> = OnceLock::new();
    if let Some(path) = SNAPSHOT.get() {
        return Ok(path.clone());
    }
    let exe = std::env::current_exe().map_err(|e| e.to_string())?;
    let snapshot = exe.with_file_name(format!("sweep-worker-{}", std::process::id()));
    std::fs::copy(&exe, &snapshot).map_err(|e| e.to_string())?;
    #[cfg(unix)]
    {
        use std::os::unix::fs::PermissionsExt;
        let mut permissions = std::fs::metadata(&snapshot)
            .map_err(|e| e.to_string())?
            .permissions();
        permissions.set_mode(0o755);
        std::fs::set_permissions(&snapshot, permissions).map_err(|e| e.to_string())?;
    }
    let _ = SNAPSHOT.set(snapshot.clone());
    Ok(snapshot)
}

/// Run one candidate in a subprocess with a wall-clock timeout (seconds).
fn probe_with_timeout(spec: &Spec, timeout_secs: u64) -> Result<String, String> {
    probe_args_with_timeout(&["probe".to_string(), spec_string(spec)], timeout_secs)
}

fn probe_args_with_timeout(args: &[String], timeout_secs: u64) -> Result<String, String> {
    use std::process::{Command, Stdio};
    let exe = worker_exe()?;
    let mut child = Command::new(exe)
        .args(args)
        .stdout(Stdio::piped())
        .stderr(Stdio::null())
        .spawn()
        .map_err(|e| e.to_string())?;
    let start = std::time::Instant::now();
    loop {
        match child.try_wait().map_err(|e| e.to_string())? {
            Some(_status) => {
                let mut out = String::new();
                use std::io::Read;
                if let Some(mut stdout) = child.stdout.take() {
                    stdout.read_to_string(&mut out).map_err(|e| e.to_string())?;
                }
                return Ok(out.trim().to_string());
            }
            None => {
                if start.elapsed().as_secs() >= timeout_secs {
                    let _ = child.kill();
                    let _ = child.wait();
                    return Ok("TIMEOUT".to_string());
                }
                std::thread::sleep(std::time::Duration::from_millis(30));
            }
        }
    }
}

/// Family mo-cubic: perturb the Marczinzik--Owens presentation.
/// r1 = a^2 (+ optional cubic terms), r2 = ab + beta*ba + gamma*b^2 + cubics.
fn family_mo_cubic() -> Vec<Spec> {
    let cubic_words: [Vec<usize>; 4] = [
        vec![1, 1, 0], // b^2 a
        vec![1, 0, 1], // bab
        vec![0, 1, 1], // ab^2
        vec![1, 1, 1], // b^3
    ];
    let mut specs = Vec::new();
    for beta in [0_i64, 1, -1] {
        for gamma in [1_i64, -1] {
            let coefficient_choices = [0_i64, 1, -1];
            for c0 in coefficient_choices {
                for c1 in coefficient_choices {
                    for c2 in coefficient_choices {
                        for c3 in coefficient_choices {
                            let mut r2: Relator =
                                vec![(1, vec![0, 1])];
                            if beta != 0 {
                                r2.push((beta, vec![1, 0]));
                            }
                            r2.push((gamma, vec![1, 1]));
                            let cs = [c0, c1, c2, c3];
                            for (ci, w) in cs.iter().zip(cubic_words.iter()) {
                                if *ci != 0 {
                                    r2.push((*ci, w.clone()));
                                }
                            }
                            specs.push(Spec {
                                characteristic: 0,
                                vertices: 0,
                                arrows: Vec::new(),
                                loops: 2,
                                relators: vec![vec![(1, vec![0, 0])], r2],
                                depth: 6,
                                certify_bound: 0,
                                module_u: None,
                                pair_entries: [None, None, None, None],
                            sub_copies: 2,
                            sub_generators: Vec::new(),
                            });
                        }
                    }
                }
            }
        }
    }
    specs
}

/// Deterministic splitmix64 for reproducible random families.
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }
    fn below(&mut self, n: u64) -> u64 {
        self.next() % n
    }
    fn pick<T: Copy>(&mut self, options: &[T]) -> T {
        options[self.below(options.len() as u64) as usize]
    }
}

/// Family deep-b: r1 = a^2, r2 = ab + gamma*b^m + sum of degree-(m+1) words,
/// r3 = b^n; Loewy length grows with m, n.
fn family_deep_b() -> Vec<Spec> {
    let mut specs = Vec::new();
    for m in [2_usize, 3] {
        for n in [3_usize, 4, 5] {
            if n < m {
                continue;
            }
            // candidate correction words of degree m+1 in a,b (no aa factor)
            let words: Vec<Vec<usize>> = correction_words(m + 1);
            for gamma in [1_i64, -1] {
                for beta in [0_i64, 1, -1] {
                    for mask in 0..(1_u32 << words.len().min(4)) {
                        for sign_pattern in 0..(1_u32 << mask.count_ones().min(4)) {
                            let mut r2: Relator = vec![(1, vec![0, 1])];
                            if beta != 0 {
                                r2.push((beta, vec![1, 0]));
                            }
                            r2.push((gamma, vec![1; m]));
                            let mut bit = 0;
                            for (w_i, w) in words.iter().enumerate().take(4) {
                                if mask & (1 << w_i) != 0 {
                                    let sign =
                                        if sign_pattern & (1 << bit) != 0 { -1 } else { 1 };
                                    r2.push((sign, w.clone()));
                                    bit += 1;
                                }
                            }
                            specs.push(Spec {
                                characteristic: 0,
                                vertices: 0,
                                arrows: Vec::new(),
                                loops: 2,
                                relators: vec![
                                    vec![(1, vec![0, 0])],
                                    r2,
                                    vec![(1, vec![1; n])],
                                ],
                                depth: 7,
                                certify_bound: 0,
                                module_u: None,
                                pair_entries: [None, None, None, None],
                            sub_copies: 2,
                            sub_generators: Vec::new(),
                            });
                        }
                    }
                }
            }
        }
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|s| spec_string(s));
    specs
}

/// Words of the given degree in a,b that contain no aa factor and start with b
/// or contain a single a (small useful pool).
fn correction_words(degree: usize) -> Vec<Vec<usize>> {
    let mut out = Vec::new();
    let count = 1_usize << degree;
    for mask in 0..count {
        let word: Vec<usize> = (0..degree).map(|i| (mask >> i) & 1).collect();
        let has_aa = word.windows(2).any(|w| w == [0, 0]);
        let a_count = word.iter().filter(|&&l| l == 0).count();
        if !has_aa && a_count <= 1 {
            out.push(word);
        }
    }
    out
}

/// Family random-broad: randomized presentations, 2 or 3 loops, 2-4 relators,
/// degree <= 4, coefficients in {1,-1,2,-2}.
fn family_random_broad(count: usize, seed: u64) -> Vec<Spec> {
    let mut rng = Rng(seed);
    let mut specs = Vec::new();
    while specs.len() < count {
        let loops = if rng.below(4) == 0 { 3 } else { 2 };
        let relator_count = 2 + rng.below(3) as usize;
        let mut relators = Vec::new();
        // always kill a^2 or a^2 +- (word) to keep the local shape tight
        let mut r1: Relator = vec![(1, vec![0, 0])];
        if rng.below(3) == 0 {
            let d = 2 + rng.below(2) as usize;
            r1.push((rng.pick(&[1, -1]), random_word(&mut rng, loops, d)));
        }
        relators.push(r1);
        for _ in 1..relator_count {
            let term_count = 2 + rng.below(3) as usize;
            let mut relator = Relator::new();
            for t in 0..term_count {
                let degree = if t == 0 { 2 } else { 2 + rng.below(3) as usize };
                relator.push((
                    rng.pick(&[1, -1, 2, -2]),
                    random_word(&mut rng, loops, degree),
                ));
            }
            relators.push(relator);
        }
        // nilpotency guards so more candidates are finite-dimensional
        for l in 1..loops {
            if rng.below(2) == 0 {
                let n = 3 + rng.below(3) as usize;
                relators.push(vec![(1, vec![l; n])]);
            }
        }
        specs.push(Spec {
            characteristic: 0,
            vertices: 0,
            arrows: Vec::new(),
            loops,
            relators,
            depth: 7,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
        sub_copies: 2,
        sub_generators: Vec::new(),
        });
    }
    specs
}

fn random_word(rng: &mut Rng, loops: usize, degree: usize) -> Vec<usize> {
    (0..degree).map(|_| rng.below(loops as u64) as usize).collect()
}


/// Family quad-class: systematic quadratic-part types with higher
/// corrections and nilpotency caps, two loops, char 0.
fn family_quad_class() -> Vec<Spec> {
    let mut specs = Vec::new();
    let cubic_pool: [Vec<usize>; 6] = [
        vec![1, 1, 0],
        vec![1, 0, 1],
        vec![0, 1, 1],
        vec![1, 1, 1],
        vec![1, 1, 1, 0],
        vec![1, 1, 1, 1],
    ];
    let coefficient_pool = [0_i64, 1, -1];
    let mut push = |relators: Vec<Relator>| {
        specs.push(Spec {
            characteristic: 0,
            vertices: 0,
            arrows: Vec::new(),
            loops: 2,
            relators,
            depth: 6,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
        sub_copies: 2,
        sub_generators: Vec::new(),
        });
    };
    // V1: [a^2, ab + beta ba + gamma b^2 (+ corrections)], optional b^m cap
    for beta in [0_i64, 1, -1, 2, -2, 3] {
        for gamma in [0_i64, 1, -1, 2] {
            for (c1, w1) in coefficient_pool.iter().zip([0, 1, 2].iter()) {
                let _ = (c1, w1);
            }
            for c_index in 0..cubic_pool.len() {
                for c_sign in [0_i64, 1, -1] {
                    for m in [0_usize, 3, 4, 5] {
                        let mut r2: Relator = vec![(1, vec![0, 1])];
                        if beta != 0 {
                            r2.push((beta, vec![1, 0]));
                        }
                        if gamma != 0 {
                            r2.push((gamma, vec![1, 1]));
                        }
                        if c_sign != 0 {
                            r2.push((c_sign, cubic_pool[c_index].clone()));
                        }
                        if r2.len() == 1 && m == 0 {
                            continue;
                        }
                        let mut relators = vec![vec![(1, vec![0, 0])], r2];
                        if m > 0 {
                            relators.push(vec![(1, vec![1; m])]);
                        }
                        push(relators);
                    }
                }
            }
        }
    }
    // V2: [a^2 + lambda b^2, ab + beta ba (+ correction)], b^m cap
    for lambda in [1_i64, -1, 2, -2] {
        for beta in [0_i64, 1, -1, 2, -2] {
            for c_index in 0..cubic_pool.len() {
                for c_sign in [0_i64, 1, -1] {
                    for m in [0_usize, 3, 4, 5] {
                        let r1: Relator = vec![(1, vec![0, 0]), (lambda, vec![1, 1])];
                        let mut r2: Relator = vec![(1, vec![0, 1])];
                        if beta != 0 {
                            r2.push((beta, vec![1, 0]));
                        }
                        if c_sign != 0 {
                            r2.push((c_sign, cubic_pool[c_index].clone()));
                        }
                        let mut relators = vec![r1, r2];
                        if m > 0 {
                            relators.push(vec![(1, vec![1; m])]);
                        }
                        push(relators);
                    }
                }
            }
        }
    }
    // V4: single mixed quadratic [ab + beta ba (+ corr)], caps a^s, b^m
    for beta in [1_i64, -1, 2, -2, 3, -3] {
        for s in [2_usize, 3] {
            for m in [2_usize, 3, 4] {
                for c_index in 0..cubic_pool.len() {
                    for c_sign in [0_i64, 1, -1] {
                        let mut r: Relator = vec![(1, vec![0, 1]), (beta, vec![1, 0])];
                        if c_sign != 0 {
                            r.push((c_sign, cubic_pool[c_index].clone()));
                        }
                        push(vec![
                            vec![(1, vec![0; s])],
                            vec![(1, vec![1; m])],
                            r,
                        ]);
                    }
                }
            }
        }
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|s| spec_string(s));
    specs
}


/// Family dimten: perturbations of the dim-10 basin
/// [a^2, ab + ba + gamma b^2 + corrections].
fn family_dimten() -> Vec<Spec> {
    let words: Vec<Vec<usize>> = vec![
        vec![1, 1, 0],
        vec![1, 0, 1],
        vec![0, 1, 1],
        vec![1, 1, 1],
        vec![1, 1, 1, 0],
        vec![1, 1, 0, 1],
        vec![1, 0, 1, 1],
        vec![0, 1, 1, 1],
        vec![1, 1, 1, 1],
    ];
    let mut specs = Vec::new();
    for beta in [1_i64, -1, 2] {
        for gamma in [1_i64, -1, 2, -2] {
            // choose up to three correction words with coefficients
            for i in 0..words.len() {
                for j in i..words.len() {
                    for ci in [1_i64, -1, 2] {
                        for cj in [0_i64, 1, -1] {
                            if i == j && cj != 0 {
                                continue;
                            }
                            let mut r2: Relator = vec![
                                (1, vec![0, 1]),
                                (beta, vec![1, 0]),
                                (gamma, vec![1, 1]),
                            ];
                            r2.push((ci, words[i].clone()));
                            if cj != 0 {
                                r2.push((cj, words[j].clone()));
                            }
                            specs.push(Spec {
                                characteristic: 0,
                                vertices: 0,
                                arrows: Vec::new(),
                                loops: 2,
                                relators: vec![vec![(1, vec![0, 0])], r2],
                                depth: 6,
                                certify_bound: 0,
                                module_u: None,
                                pair_entries: [None, None, None, None],
                            sub_copies: 2,
                            sub_generators: Vec::new(),
                            });
                        }
                    }
                }
            }
        }
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|s| spec_string(s));
    specs
}


/// Family mass2: deterministic mass enumeration of two-loop local shapes
/// over GF(3), depth 3 (flags Ext^1 = Ext^2 = 0 candidates for char-0
/// verification).
fn family_mass2() -> Vec<Spec> {
    let mut pool: Vec<Vec<usize>> = Vec::new();
    for degree in [3_usize, 4] {
        for mask in 0..(1_usize << degree) {
            let word: Vec<usize> = (0..degree).map(|i| (mask >> i) & 1).collect();
            if word.windows(2).any(|w| w == [0, 0]) {
                continue;
            }
            pool.push(word);
        }
    }
    let mut specs = Vec::new();
    let mut push = |relators: Vec<Relator>| {
        specs.push(Spec {
            characteristic: 3,
            vertices: 0,
            arrows: Vec::new(),
            loops: 2,
            relators,
            depth: 3,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
        sub_copies: 2,
        sub_generators: Vec::new(),
        });
    };
    let coefficients = [1_i64, 2];
    let mut quad_types: Vec<Relator> = Vec::new();
    for beta in [0_i64, 1, 2] {
        for gamma in [0_i64, 1, 2] {
            let mut q: Relator = vec![(1, vec![0, 1])];
            if beta != 0 {
                q.push((beta, vec![1, 0]));
            }
            if gamma != 0 {
                q.push((gamma, vec![1, 1]));
            }
            quad_types.push(q);
        }
    }
    for quad in &quad_types {
        for i in 0..pool.len() {
            for &ci in &coefficients {
                for cap in [0_usize, 3, 4] {
                    let mut r2 = quad.clone();
                    r2.push((ci, pool[i].clone()));
                    let mut relators = vec![vec![(1, vec![0, 0])], r2];
                    if cap > 0 {
                        relators.push(vec![(1, vec![1; cap])]);
                    }
                    push(relators);
                }
                for j in (i + 1)..pool.len() {
                    for &cj in &coefficients {
                        let mut r2 = quad.clone();
                        r2.push((ci, pool[i].clone()));
                        r2.push((cj, pool[j].clone()));
                        push(vec![vec![(1, vec![0, 0])], r2.clone()]);
                        push(vec![
                            vec![(1, vec![0, 0])],
                            r2,
                            vec![(1, vec![1, 1, 1, 1])],
                        ]);
                    }
                }
            }
        }
    }
    for beta in [0_i64, 1, 2] {
        let mut quad: Relator = vec![(1, vec![0, 1])];
        if beta != 0 {
            quad.push((beta, vec![1, 0]));
        }
        for cap in [3_usize, 4] {
            for i in 0..pool.len() {
                if pool[i] == vec![1; pool[i].len()] {
                    continue;
                }
                for &ci in &coefficients {
                    let mut r3: Relator = vec![(1, vec![1; cap])];
                    r3.push((ci, pool[i].clone()));
                    push(vec![vec![(1, vec![0, 0])], quad.clone(), r3]);
                }
            }
        }
    }
    for lambda in [1_i64, 2] {
        for quad in &quad_types {
            if quad.iter().any(|(_, w)| w == &vec![1, 1]) {
                continue;
            }
            for i in 0..pool.len() {
                for &ci in &coefficients {
                    let mut r2 = quad.clone();
                    r2.push((ci, pool[i].clone()));
                    push(vec![
                        vec![(1, vec![0, 0]), (lambda, vec![1, 1])],
                        r2,
                    ]);
                }
            }
        }
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|s| spec_string(s));
    specs
}


/// Family mass3: structured three-loop shapes over GF(3), depth 3.
/// Quantum-exterior-type relation sets with one relation mutated to break
/// selfinjectivity, plus caps.
fn family_mass3() -> Vec<Spec> {
    let mut specs = Vec::new();
    let mut push = |relators: Vec<Relator>, depth: usize| {
        specs.push(Spec {
            characteristic: 3,
            vertices: 0,
            arrows: Vec::new(),
            loops: 3,
            relators,
            depth,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
        sub_copies: 2,
        sub_generators: Vec::new(),
        });
    };
    // degree-3 words in a,b,c with no aa/bb/cc factor (correction pool)
    let mut pool: Vec<Vec<usize>> = Vec::new();
    for degree in [2_usize, 3] {
        for value in 0..(3_usize.pow(degree as u32)) {
            let mut v = value;
            let mut word = Vec::new();
            for _ in 0..degree {
                word.push(v % 3);
                v /= 3;
            }
            if word.windows(2).any(|w| w[0] == w[1]) {
                continue;
            }
            if degree == 2 && word[0] < word[1] {
                continue; // keep only "descending" quadratic corrections
            }
            pool.push(word);
        }
    }
    for beta in [1_i64, 2] {
        for gamma in [1_i64, 2] {
            for delta in [1_i64, 2] {
                let base: Vec<Relator> = vec![
                    vec![(1, vec![0, 0])],
                    vec![(1, vec![1, 1])],
                    vec![(1, vec![2, 2])],
                    vec![(1, vec![1, 0]), (beta, vec![0, 1])],
                    vec![(1, vec![2, 0]), (gamma, vec![0, 2])],
                    vec![(1, vec![2, 1]), (delta, vec![1, 2])],
                ];
                // mutate one relation by adding a pool word, or replace a
                // square by a cube cap
                for target in 0..6 {
                    for (wi, word) in pool.iter().enumerate() {
                        let _ = wi;
                        for coefficient in [1_i64, 2] {
                            let mut relators = base.clone();
                            relators[target].push((coefficient, word.clone()));
                            push(relators, 3);
                        }
                    }
                }
                // replace c^2 by c^3 (deeper Loewy) with optional correction
                for (wi, word) in pool.iter().enumerate() {
                    let _ = wi;
                    for coefficient in [0_i64, 1, 2] {
                        let mut relators = base.clone();
                        relators[2] = vec![(1, vec![2, 2, 2])];
                        if coefficient != 0 {
                            relators[2].push((coefficient, word.clone()));
                        }
                        push(relators, 3);
                        if coefficient == 0 {
                            break;
                        }
                    }
                }
            }
        }
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|s| spec_string(s));
    specs
}


/// Family qci-pair: 2x2-matrix modules over quantum complete intersections.
fn family_qci_pair() -> Vec<Spec> {
    let mut specs = Vec::new();
    let qs = [2_i64, 3, 5, -2];
    let x = |k: usize| vec![0; k];
    let y = |k: usize| vec![1; k];
    let xy = vec![0, 1];
    for (a, b) in [(3_usize, 2_usize), (4, 2), (3, 3)] {
        for &q in &qs {
            let relators = vec![
                vec![(1, x(a))],
                vec![(1, y(b))],
                vec![(1, vec![1, 0]), (-q, vec![0, 1])],
            ];
            let mut entry_sets: Vec<[Relator; 4]> = Vec::new();
            for c in [1_i64, -1, 2, 3] {
                entry_sets.push([
                    vec![(1, x(1))],
                    vec![(c, y(1))],
                    vec![(1, y(b - 1))],
                    vec![(1, x(a - 1))],
                ]);
                entry_sets.push([
                    vec![(1, x(1))],
                    vec![(c, y(b - 1))],
                    vec![(1, y(1))],
                    vec![(1, x(a - 1))],
                ]);
                entry_sets.push([
                    vec![(1, x(2))],
                    vec![(c, y(1))],
                    vec![(1, y(b - 1))],
                    vec![(1, x(a - 2).into_iter().chain(vec![]).collect())],
                ]);
                entry_sets.push([
                    vec![(1, x(1))],
                    vec![(c, xy.clone())],
                    vec![(1, y(1))],
                    vec![(1, x(a - 1))],
                ]);
                entry_sets.push([
                    vec![(1, x(1)), (c, y(1))],
                    vec![(1, xy.clone())],
                    vec![(1, y(1))],
                    vec![(1, x(1)), (-c, y(1))],
                ]);
            }
            for entries in entry_sets {
                specs.push(Spec {
                    characteristic: 0,
                    vertices: 0,
                    arrows: Vec::new(),
                    loops: 2,
                    relators: relators.clone(),
                    depth: 6,
                    certify_bound: 0,
                    module_u: None,
                    pair_entries: [
                        Some(entries[0].clone()),
                        Some(entries[1].clone()),
                        Some(entries[2].clone()),
                        Some(entries[3].clone()),
                    ],
                    sub_copies: 2,
                    sub_generators: Vec::new(),
                });
            }
        }
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|s| spec_string(s));
    specs
}


/// Family mass3b: randomized Marczinzik--Owens-style three-loop shapes over
/// GF(3), depth 3.  Always r1 = a^2; r2 has quadratic part ab (+ba +b^2);
/// c-relations and bc/cb-handling drawn from templates; small cubic
/// corrections; optional caps.
fn family_mass3b(count: usize, seed: u64) -> Vec<Spec> {
    let mut rng = Rng(seed);
    let cubic_pool: [Vec<usize>; 8] = [
        vec![1, 1, 0],
        vec![1, 0, 1],
        vec![1, 1, 1],
        vec![2, 2, 0],
        vec![2, 0, 2],
        vec![2, 2, 2],
        vec![1, 2, 0],
        vec![2, 1, 0],
    ];
    let mut specs = Vec::new();
    while specs.len() < count {
        let mut relators: Vec<Relator> = vec![vec![(1, vec![0, 0])]];
        // r2: ab + beta ba + gamma bb + correction
        let mut r2: Relator = vec![(1, vec![0, 1])];
        let beta = rng.pick(&[0_i64, 1, 2]);
        if beta != 0 {
            r2.push((beta, vec![1, 0]));
        }
        let gamma = rng.pick(&[0_i64, 1, 2]);
        if gamma != 0 {
            r2.push((gamma, vec![1, 1]));
        }
        if rng.below(2) == 0 {
            r2.push((
                rng.pick(&[1_i64, 2]),
                cubic_pool[rng.below(8) as usize].clone(),
            ));
        }
        relators.push(r2);
        // r3: c-relation template
        let mut r3: Relator = match rng.below(4) {
            0 => vec![(1, vec![0, 2]), (rng.pick(&[1_i64, 2]), vec![2, 2])],
            1 => vec![(1, vec![2, 2]), (rng.pick(&[1_i64, 2]), vec![0, 2])],
            2 => vec![(1, vec![0, 2]), (rng.pick(&[1_i64, 2]), vec![2, 0])],
            _ => vec![(1, vec![2, 2])],
        };
        if rng.below(2) == 0 {
            r3.push((
                rng.pick(&[1_i64, 2]),
                cubic_pool[rng.below(8) as usize].clone(),
            ));
        }
        relators.push(r3);
        // bc / cb handling
        match rng.below(3) {
            0 => {
                relators.push(vec![(1, vec![1, 2])]);
                relators.push(vec![(1, vec![2, 1])]);
            }
            1 => {
                relators.push(vec![
                    (1, vec![1, 2]),
                    (rng.pick(&[1_i64, 2]), vec![2, 1]),
                ]);
            }
            _ => {
                relators.push(vec![
                    (1, vec![1, 2]),
                    (rng.pick(&[1_i64, 2]), vec![1, 1]),
                ]);
                relators.push(vec![
                    (1, vec![2, 1]),
                    (rng.pick(&[1_i64, 2]), vec![1, 1]),
                ]);
            }
        }
        // optional caps
        if rng.below(2) == 0 {
            relators.push(vec![(1, vec![1; 3 + rng.below(2) as usize])]);
        }
        if rng.below(2) == 0 {
            relators.push(vec![(1, vec![2; 3])]);
        }
        specs.push(Spec {
            characteristic: 3,
            loops: 3,
            vertices: 0,
            arrows: Vec::new(),
            relators,
            depth: 3,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
            sub_copies: 2,
            sub_generators: Vec::new(),
        });
    }
    specs
}


/// Family altdeep: alternating-shape two-loop presentations with tails up to
/// degree 5 over GF(5), targeting the height-7/9 extensions of the dim-10
/// basin.
fn family_altdeep(count: usize, seed: u64) -> Vec<Spec> {
    let mut rng = Rng(seed);
    // alternating words (no aa, no bb) of degrees 3..5, plus b-heavy words
    let pool: Vec<Vec<usize>> = vec![
        vec![1, 1, 0],
        vec![1, 0, 1],
        vec![0, 1, 1],
        vec![1, 0, 1, 0],
        vec![0, 1, 0, 1],
        vec![1, 1, 0, 1],
        vec![1, 0, 1, 1],
        vec![0, 1, 1, 0],
        vec![1, 0, 1, 0, 1],
        vec![0, 1, 0, 1, 0],
        vec![1, 1, 0, 1, 0],
        vec![0, 1, 0, 1, 1],
    ];
    let mut specs = Vec::new();
    while specs.len() < count {
        let mut r2: Relator = vec![
            (1, vec![0, 1]),
            (rng.pick(&[1_i64, 2, 3, 4]), vec![1, 0]),
            (rng.pick(&[1_i64, 2, 3, 4]), vec![1, 1]),
        ];
        let tails = 1 + rng.below(4) as usize;
        for _ in 0..tails {
            r2.push((
                rng.pick(&[1_i64, 2, 3, 4]),
                pool[rng.below(pool.len() as u64) as usize].clone(),
            ));
        }
        specs.push(Spec {
            characteristic: 5,
            loops: 2,
            vertices: 0,
            arrows: Vec::new(),
            relators: vec![vec![(1, vec![0, 0])], r2],
            depth: 3,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
            sub_copies: 2,
            sub_generators: Vec::new(),
        });
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|x| spec_string(x));
    specs
}


/// Family altdeep2: two-loop alternating shapes with tails up to degree 7
/// over GF(5), hunting the dim-18 rung.
fn family_altdeep2(count: usize, seed: u64) -> Vec<Spec> {
    let mut rng = Rng(seed);
    let mut pool: Vec<Vec<usize>> = Vec::new();
    for degree in 3..=7 {
        for mask in 0..(1_usize << degree) {
            let word: Vec<usize> = (0..degree).map(|i| (mask >> i) & 1).collect();
            if word.windows(2).any(|w| w == [0, 0]) {
                continue;
            }
            pool.push(word);
        }
    }
    let mut specs = Vec::new();
    while specs.len() < count {
        let mut r2: Relator = vec![
            (1, vec![0, 1]),
            (rng.pick(&[1_i64, 2, 3, 4]), vec![1, 0]),
            (rng.pick(&[1_i64, 2, 3, 4]), vec![1, 1]),
        ];
        let tails = 2 + rng.below(4) as usize;
        for _ in 0..tails {
            r2.push((
                rng.pick(&[1_i64, 2, 3, 4]),
                pool[rng.below(pool.len() as u64) as usize].clone(),
            ));
        }
        specs.push(Spec {
            characteristic: 5,
            loops: 2,
            vertices: 0,
            arrows: Vec::new(),
            relators: vec![vec![(1, vec![0, 0])], r2],
            depth: 3,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
            sub_copies: 2,
            sub_generators: Vec::new(),
        });
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|x| spec_string(x));
    specs
}

/// Family mass3c: three-loop shapes with cross-entangled c-relations
/// (c cannot be split off as a tensor factor), GF(3), depth 3.
fn family_mass3c(count: usize, seed: u64) -> Vec<Spec> {
    let mut rng = Rng(seed);
    let cubic_pool: [Vec<usize>; 6] = [
        vec![1, 1, 0],
        vec![1, 0, 1],
        vec![2, 1, 0],
        vec![1, 2, 0],
        vec![2, 2, 0],
        vec![1, 1, 2],
    ];
    let mut specs = Vec::new();
    while specs.len() < count {
        let mut relators: Vec<Relator> = vec![vec![(1, vec![0, 0])]];
        let mut r2: Relator = vec![(1, vec![0, 1])];
        if rng.below(2) == 0 {
            r2.push((rng.pick(&[1_i64, 2]), vec![1, 0]));
        }
        r2.push((rng.pick(&[1_i64, 2]), vec![1, 1]));
        if rng.below(2) == 0 {
            r2.push((
                rng.pick(&[1_i64, 2]),
                cubic_pool[rng.below(6) as usize].clone(),
            ));
        }
        relators.push(r2);
        // cross-entangled c-relations: c*? mixed with a,b-words
        match rng.below(3) {
            0 => {
                relators.push(vec![
                    (1, vec![0, 2]),
                    (rng.pick(&[1_i64, 2]), vec![2, 1]),
                ]);
                relators.push(vec![
                    (1, vec![2, 0]),
                    (rng.pick(&[1_i64, 2]), vec![1, 2]),
                ]);
            }
            1 => {
                relators.push(vec![
                    (1, vec![2, 2]),
                    (rng.pick(&[1_i64, 2]), vec![0, 1]),
                    (rng.pick(&[0_i64, 1, 2]), vec![1, 0]),
                ]);
                relators.push(vec![
                    (1, vec![0, 2]),
                    (rng.pick(&[1_i64, 2]), vec![2, 0]),
                ]);
                relators.push(vec![
                    (1, vec![1, 2]),
                    (rng.pick(&[1_i64, 2]), vec![2, 1]),
                ]);
            }
            _ => {
                relators.push(vec![
                    (1, vec![0, 2]),
                    (rng.pick(&[1_i64, 2]), vec![1, 1]),
                ]);
                relators.push(vec![
                    (1, vec![2, 0]),
                    (rng.pick(&[1_i64, 2]), vec![1, 2]),
                ]);
                relators.push(vec![(1, vec![2, 2, 2])]);
            }
        }
        if rng.below(2) == 0 {
            relators.push(vec![(1, vec![1; 3 + rng.below(2) as usize])]);
        }
        specs.push(Spec {
            characteristic: 3,
            loops: 3,
            vertices: 0,
            arrows: Vec::new(),
            relators,
            depth: 3,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
            sub_copies: 2,
            sub_generators: Vec::new(),
        });
    }
    specs
}


/// Family subrand: randomized entangled submodules of (B_2)^2 over the
/// Z_2-cover base (and its x^5 sibling), hunting phi >= 4 (cell (a), n = 3).
fn family_subrand(count: usize, seed: u64) -> Vec<Spec> {
    let mut rng = Rng(seed);
    // paths from vertex 1 and 2 in the cover quiver (letters a,b,c,d):
    // from v1: a(1->2), c(1->1), ca(1->2), ad(1->2), ac?? use curated pool
    let from_v1: [Vec<usize>; 6] = [
        vec![0],          // a
        vec![2],          // c
        vec![2, 0],       // ca
        vec![0, 3],       // ad
        vec![0, 1],       // ab
        vec![2, 0, 3],    // cad
    ];
    let from_v2: [Vec<usize>; 6] = [
        vec![1],          // b
        vec![3],          // d
        vec![3, 1],       // db
        vec![1, 2],       // bc
        vec![1, 0],       // ba
        vec![3, 1, 2],    // dbc
    ];
    let bases: [(&str, usize); 2] = [("x3", 3), ("x5", 5)];
    let mut specs = Vec::new();
    while specs.len() < count {
        let (_, xs) = bases[rng.below(2) as usize];
        let relators: Vec<Relator> = if xs == 3 {
            vec![
                vec![(1, vec![0, 1, 0])],
                vec![(1, vec![1, 0, 1])],
                vec![(1, vec![2, 2])],
                vec![(1, vec![3, 3])],
                vec![(1, vec![2, 0]), (-2, vec![0, 3])],
                vec![(1, vec![3, 1]), (-2, vec![1, 2])],
            ]
        } else {
            vec![
                vec![(1, vec![0, 1, 0, 1, 0])],
                vec![(1, vec![1, 0, 1, 0, 1])],
                vec![(1, vec![2, 2])],
                vec![(1, vec![3, 3])],
                vec![(1, vec![2, 0]), (-2, vec![0, 3])],
                vec![(1, vec![3, 1]), (-2, vec![1, 2])],
            ]
        };
        // generators: 1-2 rows, each with 2-3 slots filled over 4 slots
        let mut rows: Vec<Vec<Option<Relator>>> = Vec::new();
        let nrows = 1 + rng.below(2) as usize;
        for _ in 0..nrows {
            let mut row: Vec<Option<Relator>> = vec![None, None, None, None];
            let fills = 2 + rng.below(2) as usize;
            for _ in 0..fills {
                let slot = rng.below(4) as usize;
                // slots 0,2 assumed P at one vertex; 1,3 the other; combos
                // must be vertex-uniform per row to entangle: pick pool by
                // parity of slot
                let pool = if slot % 2 == 0 { &from_v1 } else { &from_v2 };
                let mut combo: Relator = Vec::new();
                let terms = 1 + rng.below(2) as usize;
                for _ in 0..terms {
                    combo.push((
                        rng.pick(&[1_i64, -1, 2, 3]),
                        pool[rng.below(6) as usize].clone(),
                    ));
                }
                row[slot] = Some(combo);
            }
            rows.push(row);
        }
        specs.push(Spec {
            characteristic: 0,
            loops: 0,
            vertices: 2,
            arrows: vec![(1, 2), (2, 1), (1, 1), (2, 2)],
            relators,
            depth: 6,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
            sub_copies: 2,
            sub_generators: rows,
        });
    }
    specs
}


/// Family mass2gf2: systematic GF(2) two-loop enumeration; r2 = ab (+ba)
/// (+bb) + a subset (size <= 3) of tail words of degree 3..6 with no aa
/// factor; optional b-caps.  Purely combinatorial thanks to GF(2).
fn family_mass2gf2() -> Vec<Spec> {
    let mut pool: Vec<Vec<usize>> = Vec::new();
    for degree in 3..=6 {
        for mask in 0..(1_usize << degree) {
            let word: Vec<usize> = (0..degree).map(|i| (mask >> i) & 1).collect();
            if word.windows(2).any(|w| w == [0, 0]) {
                continue;
            }
            pool.push(word);
        }
    }
    let n = pool.len();
    let mut specs = Vec::new();
    let mut push = |r2: Relator, cap: usize| {
        let mut relators = vec![vec![(1, vec![0, 0])], r2];
        if cap > 0 {
            relators.push(vec![(1, vec![1; cap])]);
        }
        specs.push(Spec {
            characteristic: 2,
            loops: 2,
            vertices: 0,
            arrows: Vec::new(),
            relators,
            depth: 3,
            certify_bound: 0,
            module_u: None,
            pair_entries: [None, None, None, None],
            sub_copies: 2,
            sub_generators: Vec::new(),
        });
    };
    for quad in 0..4_usize {
        // quad: bit0 = include ba, bit1 = include bb
        let base: Relator = {
            let mut r: Relator = vec![(1, vec![0, 1])];
            if quad & 1 != 0 {
                r.push((1, vec![1, 0]));
            }
            if quad & 2 != 0 {
                r.push((1, vec![1, 1]));
            }
            r
        };
        // singletons and pairs and triples of tails
        for i in 0..n {
            for cap in [0_usize, 3, 4] {
                let mut r = base.clone();
                r.push((1, pool[i].clone()));
                push(r, cap);
            }
            for j in (i + 1)..n {
                let mut r = base.clone();
                r.push((1, pool[i].clone()));
                r.push((1, pool[j].clone()));
                push(r.clone(), 0);
                for k in (j + 1)..n {
                    if (i + j + k) % 3 != 0 {
                        continue; // thin the triple layer
                    }
                    let mut r3 = base.clone();
                    r3.push((1, pool[i].clone()));
                    r3.push((1, pool[j].clone()));
                    r3.push((1, pool[k].clone()));
                    push(r3, 0);
                }
            }
        }
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|x| spec_string(x));
    specs
}

fn run_sweep(family: &str, timeout_secs: u64, workers: usize) -> Result<(), String> {
    let specs = match family {
        "mo-cubic" => family_mo_cubic(),
        "deep-b" => family_deep_b(),
        "qci-rigid" => family_qci_rigid(),
        "quad-class" => family_quad_class(),
        "dimten" => family_dimten(),
        "mass2" => family_mass2(),
        "mass3" => family_mass3(),
        "qci-pair" => family_qci_pair(),
        "mass2gf2" => family_mass2gf2(),
        family if family.starts_with("subrand") => {
            let seed: u64 = family
                .rsplit_once('-')
                .and_then(|(_, x)| x.parse().ok())
                .unwrap_or(1);
            family_subrand(20_000, seed)
        }
        family if family.starts_with("altdeep2") => {
            let seed: u64 = family
                .rsplit_once('-')
                .and_then(|(_, x)| x.parse().ok())
                .unwrap_or(1);
            family_altdeep2(60_000, seed)
        }
        family if family.starts_with("mass3c") => {
            let seed: u64 = family
                .rsplit_once('-')
                .and_then(|(_, x)| x.parse().ok())
                .unwrap_or(1);
            family_mass3c(80_000, seed)
        }
        family if family.starts_with("altdeep") => {
            let seed: u64 = family
                .rsplit_once('-')
                .and_then(|(_, x)| x.parse().ok())
                .unwrap_or(1);
            family_altdeep(60_000, seed)
        }
        family if family.starts_with("mass3b") => {
            let seed: u64 = family
                .rsplit_once('-')
                .and_then(|(_, x)| x.parse().ok())
                .unwrap_or(1);
            family_mass3b(100_000, seed)
        }
        family if family.starts_with("random-broad") => {
            let seed: u64 = family
                .rsplit_once('-')
                .and_then(|(_, s)| s.parse().ok())
                .unwrap_or(1);
            family_random_broad(20000, seed)
        }
        other => return Err(format!("unknown family {other}")),
    };
    eprintln!("sweep {family}: {} candidates", specs.len());
    worker_exe()?; // snapshot once before workers race
    let hits = std::sync::atomic::AtomicUsize::new(0);
    let done = std::sync::atomic::AtomicUsize::new(0);
    let next = std::sync::atomic::AtomicUsize::new(0);
    let output = std::sync::Mutex::new(());
    std::thread::scope(|scope| {
        for _ in 0..workers {
            scope.spawn(|| loop {
                let index = next.fetch_add(1, std::sync::atomic::Ordering::SeqCst);
                if index >= specs.len() {
                    break;
                }
                let spec = &specs[index];
                let mode = if !spec.sub_generators.is_empty() {
                    "sub"
                } else if spec.pair_entries.iter().any(Option::is_some) {
                    "pair"
                } else if spec.module_u.is_some() {
                    "rigid"
                } else {
                    "probe"
                };
                let line = match probe_args_with_timeout(
                    &[mode.to_string(), spec_string(spec)],
                    timeout_secs,
                ) {
                    Ok(line) => line,
                    Err(error) => format!("DRIVER-ERROR {error}"),
                };
                let is_hit = (line.contains("window=Some(")
                    && !line.contains("window=Some(1)"))
                    || line.contains("phi=Some(2")
                    || line.contains("phi=Some(3")
                    || line.contains("phi=Some(4")
                    || line.contains("phi=Some(5")
                    || line.contains("phi=Some(6")
                    || line.contains("phi=Some(7")
                    || line.contains("phi=Some(8")
                    || (line.contains("phi=None")
                        && line.contains("projective=false")
                        && line.contains("dimM"));
                let unresolved = line.contains("TIMEOUT")
                    || line.contains("exceeds depth")
                    || line.contains("DRIVER-ERROR");
                if is_hit || unresolved {
                    hits.fetch_add(1, std::sync::atomic::Ordering::SeqCst);
                    let _guard = output.lock().unwrap();
                    println!("[{index}] SPEC {}", spec_string(spec));
                    println!("[{index}] {line}");
                }
                let d = done.fetch_add(1, std::sync::atomic::Ordering::SeqCst);
                if d % 200 == 0 {
                    eprintln!(
                        "  ... {d}/{} ({} interesting so far)",
                        specs.len(),
                        hits.load(std::sync::atomic::Ordering::SeqCst)
                    );
                }
            });
        }
    });
    eprintln!(
        "sweep {family} done: {} interesting candidates",
        hits.load(std::sync::atomic::Ordering::SeqCst)
    );
    Ok(())
}

fn detail(text: &str) -> Result<(), String> {
    let spec = parse_spec(text)?;
    if spec.characteristic != 0 {
        return Err("detail mode currently uses char 0".into());
    }
    let algebra = build_algebra(Q, &spec, |n| qpa_core::api::coefficients::Rational::from(n))?;
    let Some(dimension) = algebra_dimension(&algebra)? else {
        println!("infinite-dimensional");
        return Ok(());
    };
    let selfinjective = is_selfinjective_algebra(&algebra)
        .map_err(|e| format!("{e:?}"))?
        .ok_or("selfinjectivity unavailable")?;
    println!("dim={dimension} selfinjective={selfinjective}");
    let projectives = indec_projective_modules(&algebra).map_err(|e| format!("{e:?}"))?;
    let injectives = indec_injective_modules(&algebra).map_err(|e| format!("{e:?}"))?;
    let regular = &projectives[0];
    let dual_regular = &injectives[0];
    let mut betti = Vec::new();
    let mut syzygy_dims = Vec::new();
    let mut ext_profile = Vec::new();
    for degree in 0..=spec.depth {
        let syzygy = nth_syzygy(dual_regular, &Integer::from(degree as i64))
            .map_err(|e| format!("{e:?}"))?;
        syzygy_dims.push(syzygy.dimension());
        let top = qpa_core::top_of_module(syzygy.clone()).map_err(|e| format!("{e:?}"))?;
        betti.push(top.dimension());
        if degree >= 1 {
            let shifted = nth_syzygy(dual_regular, &Integer::from(degree as i64 - 1))
                .map_err(|e| format!("{e:?}"))?;
            let ext = ext_over_algebra(&shifted, regular).map_err(|e| format!("{e:?}"))?;
            ext_profile.push(ext.basis().len());
        }
    }
    let right_socle = qpa_core::socle_of_module(projectives[0].clone())
        .map_err(|e| format!("{e:?}"))?;
    println!("dim soc(A_A) = {}   dim soc(_AA) = betti[0]", right_socle.dimension());
    println!("betti(D(A))={betti:?}  (betti[i] = top of Omega^i D(A))");
    println!("dim Omega^i D(A) = {syzygy_dims:?}");
    println!("ext^i(D(A),A), i=1..: {ext_profile:?}");
    Ok(())
}


/// Rigid-module analysis: M = u*A inside the regular module of a (normally
/// selfinjective) local algebra.  Reports dim M, projectivity, and the
/// self-Ext profile Ext^i(M,M) for i = 1..depth.
fn rigid(text: &str) -> Result<(), String> {
    let spec = parse_spec(text)?;
    let u = spec.module_u.clone().ok_or("rigid mode needs u=")?;
    if spec.characteristic == 0 {
        rigid_run(Q, &spec, &u, |n| qpa_core::api::coefficients::Rational::from(n))
    } else if spec.characteristic == 2 {
        rigid_run(Z2, &spec, &u, |n| {
            let residue = n.rem_euclid(2) as u64;
            Z2.nth(residue.into())
        })
    } else {
        let p = spec.characteristic as u32;
        let field = Zp::new(p);
        rigid_run(field.clone(), &spec, &u, move |n| {
            let residue = n.rem_euclid(p as i64) as u64;
            field.nth(residue.into())
        })
    }
}

fn rigid_run<F>(
    field: F,
    spec: &Spec,
    u: &Relator,
    scalar: impl Fn(i64) -> F::Element,
) -> Result<(), String>
where
    F: qpa_core::coefficient::QpaCoefficientField,
{
    use qpa_core::element_utilities::QuiverAlgebraElement;
    use qpa_core::{minimal_generating_set_of_module, subrepresentation};
    use qpa_gbnp::is_projective_module;
    let algebra = build_algebra(field, spec, &scalar)?;
    let Some(dimension) = algebra_dimension(&algebra)? else {
        println!("RIGID infinite-dimensional");
        return Ok(());
    };
    let selfinjective = is_selfinjective_algebra(&algebra)
        .map_err(|e| format!("{e:?}"))?
        .ok_or("selfinjectivity unavailable")?;
    // Build u in the parent path algebra, then map into the quotient.
    let QuiverAlgebra::Quotient(quotient) = &algebra else {
        return Err("expected quotient".into());
    };
    let parent = quotient.original_path_algebra();
    let generators = parent.generators().to_vec();
    let offset = algebra.quiver().number_of_vertices();
    let mut sum: Option<PathAlgebraElement<F>> = None;
    for (coefficient, word) in u {
        let mut term = generators[offset + word[0]].clone();
        for &letter in &word[1..] {
            term = term
                .multiply(&generators[offset + letter])
                .map_err(|e| e.to_string())?;
        }
        let term = term
            .scale_right(&scalar(*coefficient))
            .map_err(|e| e.to_string())?;
        sum = Some(match sum {
            None => term,
            Some(acc) => acc.add(&term).map_err(|e| e.to_string())?,
        });
    }
    let u_parent = sum.ok_or("empty u")?;
    let u_quotient = quotient.element(u_parent.clone()).map_err(|e| e.to_string())?;
    if u_quotient.is_zero() {
        println!("RIGID u=0 in algebra");
        return Ok(());
    }
    let projectives = indec_projective_modules(&algebra).map_err(|e| format!("{e:?}"))?;
    // pick the projective whose top generator is not killed by u
    let mut chosen: Option<(usize, _)> = None;
    for (index, projective) in projectives.iter().enumerate() {
        let top_generators = minimal_generating_set_of_module(projective.clone())
            .map_err(|e| format!("{e:?}"))?;
        if top_generators.len() != 1 {
            return Err("indecomposable projective should be cyclic".into());
        }
        let image = top_generators[0]
            .act(&QuiverAlgebraElement::Quotient(u_quotient.clone()))
            .map_err(|e| format!("{e:?}"))?;
        if image != projective.zero_element() {
            if chosen.is_some() {
                return Err("u is supported at more than one vertex".into());
            }
            chosen = Some((index, image));
        }
    }
    let Some((src, m0)) = chosen else {
        println!("RIGID u acts as zero on all projective generators");
        return Ok(());
    };
    let regular = &projectives[src];
    let module = subrepresentation(regular.clone(), &[m0]).map_err(|e| format!("{e:?}"))?;
    let module_dim = module.dimension();
    let projective = is_projective_module(&module).map_err(|e| format!("{e:?}"))?;
    let mut profile = Vec::new();
    let mut syzygy_dims = Vec::new();
    let mut phi = None;
    if !projective && module_dim > 0 {
        for degree in 1..=spec.depth {
            let shifted = nth_syzygy(&module, &Integer::from(degree as i64 - 1))
                .map_err(|e| format!("{e:?}"))?;
            syzygy_dims.push(shifted.dimension());
            let ext = ext_over_algebra(&shifted, &module).map_err(|e| format!("{e:?}"))?;
            profile.push(ext.basis().len());
            if phi.is_none() && *profile.last().unwrap() != 0 {
                phi = Some(degree);
            }
        }
    }
    println!(
        "RIGID dimA={dimension} selfinjective={selfinjective} dimM={module_dim} \
         projective={projective} ext(M,M)={profile:?} phi={phi:?} \
         syzygy_dims={syzygy_dims:?}"
    );
    if spec.certify_bound > 0 && !projective && module_dim > 0 {
        let indecomposable = qpa_core::is_indecomposable_module(&module)
            .map_err(|e| format!("{e:?}"))?;
        let mut summands: Vec<_> = projectives.to_vec();
        summands.push(module.clone());
        let end = end_of_basic_module_as_quiver_algebra_with_bound(
            &summands,
            spec.certify_bound,
        )
        .map_err(|e| format!("{e:?}"))?;
        let incomplete = end.relations_may_be_incomplete();
        let end_algebra = end.into_algebra();
        let end_vertices = end_algebra.quiver().number_of_vertices();
        let end_dim = algebra_dimension(&end_algebra)?;
        let end_selfinj = is_selfinjective_algebra(&end_algebra)
            .map_err(|e| format!("{e:?}"))?;
        let domdim =
            dominant_dimension_of_algebra(&end_algebra, &Integer::from(spec.certify_bound as i64))
                .map_err(|e| format!("{e:?}"))?;
        let domdim = match domdim {
            None => "unavailable".to_string(),
            Some(DominantDimensionResult::Finite(n)) => n.to_string(),
            Some(DominantDimensionResult::Infinite) => "infinite".to_string(),
            Some(DominantDimensionResult::ExceedsBound) => "exceeds-bound".to_string(),
        };
        let gldim = qpa_gbnp::global_dimension_of_algebra(&end_algebra, spec.certify_bound)
            .map_err(|e| format!("{e:?}"))?;
        let end_projectives =
            indec_projective_modules(&end_algebra).map_err(|e| format!("{e:?}"))?;
        let mut injdim_regular: Option<usize> = Some(0);
        for projective in &end_projectives {
            let dimension = qpa_gbnp::inj_dimension_of_module(
                projective,
                &Integer::from(spec.certify_bound as i64),
            )
            .map_err(|e| format!("{e:?}"))?;
            injdim_regular = match (injdim_regular, dimension) {
                (Some(current), Some(next)) => Some(current.max(next)),
                _ => None,
            };
        }
        println!(
            "CERTIFY indecomposableM={indecomposable:?} end_vertices={end_vertices} \
             end_dim={end_dim:?} end_selfinjective={end_selfinj:?} \
             end_domdim={domdim} end_gldim={gldim:?} end_injdim_regular={injdim_regular:?} \
             relations_incomplete={incomplete}"
        );
    }
    Ok(())
}

/// Family qci-rigid: cyclic modules over quantum complete intersections and
/// rank-3 quantum exterior algebras, char 0, integer q of infinite order.
fn family_qci_rigid() -> Vec<Spec> {
    let mut specs = Vec::new();
    let qs = [2_i64, 3, 5, -2, -3, 7];
    // QCI(a,b,q): rel x^a, y^b, yx - q xy   (x = a-loop 0, y = b-loop 1)
    for (a, b) in [(3_usize, 2_usize), (4, 2), (3, 3), (5, 2), (4, 3)] {
        for &q in &qs {
            let relators = vec![
                vec![(1, vec![0; a])],
                vec![(1, vec![1; b])],
                vec![(1, vec![1, 0]), (-q, vec![0, 1])],
            ];
            // u families: linear and mixed
            let mut us: Vec<Relator> = Vec::new();
            for c in [1_i64, -1, 2, -2, 3] {
                us.push(vec![(1, vec![0]), (c, vec![1])]);
                us.push(vec![(1, vec![0]), (c, vec![0, 1])]);
                if a >= 3 {
                    us.push(vec![(1, vec![0, 0]), (c, vec![1])]);
                    us.push(vec![(1, vec![0]), (c, vec![1]), (c, vec![0, 0])]);
                }
                if b >= 3 {
                    us.push(vec![(1, vec![0]), (c, vec![1, 1])]);
                    us.push(vec![(1, vec![0, 0]), (c, vec![1, 1])]);
                }
                for d in [1_i64, -1, 2] {
                    us.push(vec![(1, vec![0]), (c, vec![1]), (d, vec![0, 1])]);
                }
            }
            for u in us {
                specs.push(Spec {
                    characteristic: 0,
                    vertices: 0,
                    arrows: Vec::new(),
                    loops: 2,
                    relators: relators.clone(),
                    depth: 8,
                    certify_bound: 0,
                    module_u: Some(u),
                    pair_entries: [None, None, None, None],
                sub_copies: 2,
                sub_generators: Vec::new(),
                });
            }
        }
    }
    // QE3(q1,q2,q3): x^2, y^2, z^2, skew-commutators
    for &q in &qs {
        for triple in [(q, q, q), (q, 1, 1), (q, -q, 1)] {
            let (q1, q2, q3) = triple;
            let relators = vec![
                vec![(1, vec![0, 0])],
                vec![(1, vec![1, 1])],
                vec![(1, vec![2, 2])],
                vec![(1, vec![1, 0]), (q1, vec![0, 1])],
                vec![(1, vec![2, 0]), (q2, vec![0, 2])],
                vec![(1, vec![2, 1]), (q3, vec![1, 2])],
            ];
            for c in [1_i64, -1, 2, -2] {
                for d in [1_i64, -1, 2, 0] {
                    let mut u: Relator = vec![(1, vec![0]), (c, vec![1])];
                    if d != 0 {
                        u.push((d, vec![2]));
                    }
                    specs.push(Spec {
                        characteristic: 0,
                        vertices: 0,
                        arrows: Vec::new(),
                        loops: 3,
                        relators: relators.clone(),
                        depth: 8,
                        certify_bound: 0,
                        module_u: Some(u),
                        pair_entries: [None, None, None, None],
                    sub_copies: 2,
                    sub_generators: Vec::new(),
                    });
                }
            }
        }
    }
    specs.sort_by_key(spec_string);
    specs.dedup_by_key(|s| spec_string(s));
    specs
}


/// Pair mode: M = submodule of P + P generated by the columns of the 2x2
/// matrix (g11 g12; g21 g22) of algebra elements (Gasharov--Peeva shape).
/// Reports dim M, Betti/syzygy data, and the self-Ext profile.
fn pair(text: &str) -> Result<(), String> {
    let spec = parse_spec(text)?;
    if spec.pair_entries.iter().any(Option::is_none) {
        return Err("pair mode needs g11=, g12=, g21=, g22=".into());
    }
    if spec.characteristic == 0 {
        pair_run(Q, &spec, |n| qpa_core::api::coefficients::Rational::from(n))
    } else {
        let p = spec.characteristic as u32;
        let field = Zp::new(p);
        pair_run(field.clone(), &spec, move |n| {
            let residue = n.rem_euclid(p as i64) as u64;
            field.nth(residue.into())
        })
    }
}

fn pair_run<F>(
    field: F,
    spec: &Spec,
    scalar: impl Fn(i64) -> F::Element,
) -> Result<(), String>
where
    F: qpa_core::coefficient::QpaCoefficientField,
{
    use qpa_core::element_utilities::QuiverAlgebraElement;
    use qpa_core::direct_sum_of_qpa_modules;
    use qpa_core::{minimal_generating_set_of_module, subrepresentation};
    use qpa_gbnp::is_projective_module;
    let algebra = build_algebra(field, spec, &scalar)?;
    let Some(dimension) = algebra_dimension(&algebra)? else {
        println!("PAIR infinite-dimensional");
        return Ok(());
    };
    let selfinjective = is_selfinjective_algebra(&algebra)
        .map_err(|e| format!("{e:?}"))?
        .ok_or("selfinjectivity unavailable")?;
    let QuiverAlgebra::Quotient(quotient) = &algebra else {
        return Err("expected quotient".into());
    };
    let parent = quotient.original_path_algebra();
    let generators = parent.generators().to_vec();
    let offset = algebra.quiver().number_of_vertices();
    let build_entry = |relator: &Relator| -> Result<_, String> {
        let mut sum: Option<PathAlgebraElement<F>> = None;
        for (coefficient, word) in relator {
            let mut term = generators[offset + word[0]].clone();
            for &letter in &word[1..] {
                term = term
                    .multiply(&generators[offset + letter])
                    .map_err(|e| e.to_string())?;
            }
            let term = term
                .scale_right(&scalar(*coefficient))
                .map_err(|e| e.to_string())?;
            sum = Some(match sum {
                None => term,
                Some(acc) => acc.add(&term).map_err(|e| e.to_string())?,
            });
        }
        quotient
            .element(sum.ok_or("empty entry")?)
            .map_err(|e| e.to_string())
    };
    let entries: Vec<_> = spec
        .pair_entries
        .iter()
        .map(|entry| build_entry(entry.as_ref().unwrap()))
        .collect::<Result<Vec<_>, String>>()?;
    let projectives = indec_projective_modules(&algebra).map_err(|e| format!("{e:?}"))?;
    let regular = &projectives[0];
    let coefficients_of = |element: &qpa_core::quotient::QuotientPathAlgebraElement<F>| {
        quotient
            .canonical_basis_coefficients(element)
            .map_err(|e| e.to_string())
    };
    // Convention self-check: for each entry g, the module element built from
    // canonical coefficients must equal generator.act(g).
    let top_generators =
        minimal_generating_set_of_module(regular.clone()).map_err(|e| format!("{e:?}"))?;
    if top_generators.len() != 1 {
        return Err("regular module should be cyclic".into());
    }
    for entry in &entries {
        let acted = top_generators[0]
            .act(&QuiverAlgebraElement::Quotient(entry.clone()))
            .map_err(|e| format!("{e:?}"))?;
        let direct = regular
            .element_from_vertex_coordinates(vec![coefficients_of(entry)?])
            .map_err(|e| format!("{e:?}"))?;
        if acted != direct {
            return Err("basis-convention self-check failed".into());
        }
    }
    let doubled =
        direct_sum_of_qpa_modules(&[regular.clone(), regular.clone()])
            .map_err(|e| format!("{e:?}"))?
            .ok_or("direct sum unavailable")?;
    let column = |top_entry: usize, bottom_entry: usize| -> Result<_, String> {
        let mut coordinates = coefficients_of(&entries[top_entry])?;
        coordinates.extend(coefficients_of(&entries[bottom_entry])?);
        doubled
            .element_from_vertex_coordinates(vec![coordinates])
            .map_err(|e| format!("{e:?}"))
    };
    // entries order: g11, g12, g21, g22; columns (g11,g21), (g12,g22)
    let m1 = column(0, 2)?;
    let m2 = column(1, 3)?;
    let module =
        subrepresentation(doubled, &[m1, m2]).map_err(|e| format!("{e:?}"))?;
    let module_dim = module.dimension();
    let projective = is_projective_module(&module).map_err(|e| format!("{e:?}"))?;
    let mut profile = Vec::new();
    let mut syzygy_dims = Vec::new();
    let mut phi = None;
    if !projective && module_dim > 0 {
        for degree in 1..=spec.depth {
            let shifted = nth_syzygy(&module, &Integer::from(degree as i64 - 1))
                .map_err(|e| format!("{e:?}"))?;
            syzygy_dims.push(shifted.dimension());
            let ext = ext_over_algebra(&shifted, &module).map_err(|e| format!("{e:?}"))?;
            profile.push(ext.basis().len());
            if phi.is_none() && *profile.last().unwrap() != 0 {
                phi = Some(degree);
            }
        }
    }
    println!(
        "PAIR dimA={dimension} selfinjective={selfinjective} dimM={module_dim} \
         projective={projective} ext(M,M)={profile:?} phi={phi:?} \
         syzygy_dims={syzygy_dims:?}"
    );
    Ok(())
}


fn debug_act(text: &str) -> Result<(), String> {
    use qpa_core::element_utilities::QuiverAlgebraElement;
    use qpa_core::minimal_generating_set_of_module;
    let spec = parse_spec(text)?;
    let u = spec.module_u.clone().ok_or("needs u=")?;
    let algebra = build_algebra(Q, &spec, |n| qpa_core::api::coefficients::Rational::from(n))?;
    let QuiverAlgebra::Quotient(quotient) = &algebra else {
        return Err("expected quotient".into());
    };
    let parent = quotient.original_path_algebra();
    let generators = parent.generators().to_vec();
    let vertex_count = algebra.quiver().number_of_vertices();
    let mut sum: Option<PathAlgebraElement<Q>> = None;
    for (c, word) in &u {
        let mut term = generators[vertex_count + word[0]].clone();
        for &l in &word[1..] {
            term = term.multiply(&generators[vertex_count + l]).map_err(|e| e.to_string())?;
        }
        let term = term
            .scale_right(&qpa_core::api::coefficients::Rational::from(*c))
            .map_err(|e| e.to_string())?;
        sum = Some(match sum {
            None => term,
            Some(a) => a.add(&term).map_err(|e| e.to_string())?,
        });
    }
    let uq = quotient.element(sum.unwrap()).map_err(|e| e.to_string())?;
    println!("u = {:?}", uq.representative().terms().len());
    let projectives = indec_projective_modules(&algebra).map_err(|e| format!("{e:?}"))?;
    for (i, pr) in projectives.iter().enumerate() {
        let gens = minimal_generating_set_of_module(pr.clone()).map_err(|e| format!("{e:?}"))?;
        println!(
            "P[{i}]: dimvec={:?} #gens={}",
            pr.dimension_vector(),
            gens.len()
        );
        for g in &gens {
            let img = g
                .act(&QuiverAlgebraElement::Quotient(uq.clone()))
                .map_err(|e| format!("{e:?}"))?;
            let zero = img == pr.zero_element();
            println!("   image zero={zero}");
            if !zero {
                let sub = qpa_core::subrepresentation(pr.clone(), &[img.clone()])
                    .map_err(|e| format!("{e:?}"))?;
                println!(
                    "   sub dimvec={:?} dim={}",
                    sub.dimension_vector(),
                    sub.dimension()
                );
            }
        }
    }
    Ok(())
}


/// Sub mode: M = submodule of A^k generated by the given uniform elements.
/// Spec keys: copies=k (default 2); each gen=<combo>|<combo>|... assigns a
/// path-combination to each generator slot of A^k (n*k slots, in the order
/// of indec_projective_modules repeated k times); "0" = empty slot.
fn submode(text: &str) -> Result<(), String> {
    let spec = parse_spec(text)?;
    if spec.sub_generators.is_empty() {
        return Err("sub mode needs gen= lines".into());
    }
    if spec.characteristic == 0 {
        submode_run(Q, &spec, |n| qpa_core::api::coefficients::Rational::from(n))
    } else {
        let p = spec.characteristic as u32;
        let field = Zp::new(p);
        submode_run(field.clone(), &spec, move |n| {
            let residue = n.rem_euclid(p as i64) as u64;
            field.nth(residue.into())
        })
    }
}

fn submode_run<F>(
    field: F,
    spec: &Spec,
    scalar: impl Fn(i64) -> F::Element,
) -> Result<(), String>
where
    F: qpa_core::coefficient::QpaCoefficientField,
{
    use qpa_core::element_utilities::QuiverAlgebraElement;
    use qpa_core::{direct_sum_of_qpa_modules, minimal_generating_set_of_module, subrepresentation};
    use qpa_gbnp::is_projective_module;
    let algebra = build_algebra(field, spec, &scalar)?;
    let Some(dimension) = algebra_dimension(&algebra)? else {
        println!("SUB infinite-dimensional");
        return Ok(());
    };
    let selfinjective = is_selfinjective_algebra(&algebra)
        .map_err(|e| format!("{e:?}"))?
        .ok_or("selfinjectivity unavailable")?;
    let QuiverAlgebra::Quotient(quotient) = &algebra else {
        return Err("expected quotient".into());
    };
    let parent = quotient.original_path_algebra();
    let generators = parent.generators().to_vec();
    let offset = algebra.quiver().number_of_vertices();
    let projectives = indec_projective_modules(&algebra).map_err(|e| format!("{e:?}"))?;
    let mut summands = Vec::new();
    for _ in 0..spec.sub_copies.max(1) {
        summands.extend(projectives.iter().cloned());
    }
    let free = direct_sum_of_qpa_modules(&summands)
        .map_err(|e| format!("{e:?}"))?
        .ok_or("direct sum unavailable")?;
    let free_generators =
        minimal_generating_set_of_module(free.clone()).map_err(|e| format!("{e:?}"))?;
    if free_generators.len() != summands.len() {
        return Err(format!(
            "free module has {} generators, expected {}",
            free_generators.len(),
            summands.len()
        ));
    }
    let mut module_generators = Vec::new();
    for combo_row in &spec.sub_generators {
        if combo_row.len() > free_generators.len() {
            return Err("more slots than free generators".into());
        }
        let mut element: Option<qpa_core::PathAlgebraModuleElement<F>> = None;
        for (slot, combo) in combo_row.iter().enumerate() {
            let Some(combo) = combo else { continue };
            // build the algebra element for this slot
            let mut sum: Option<PathAlgebraElement<F>> = None;
            for (coefficient, word) in combo {
                let mut term = generators[offset + word[0]].clone();
                for &letter in &word[1..] {
                    term = term
                        .multiply(&generators[offset + letter])
                        .map_err(|e| e.to_string())?;
                }
                let term = term
                    .scale_right(&scalar(*coefficient))
                    .map_err(|e| e.to_string())?;
                sum = Some(match sum {
                    None => term,
                    Some(acc) => acc.add(&term).map_err(|e| e.to_string())?,
                });
            }
            let slot_element = quotient
                .element(sum.ok_or("empty combo")?)
                .map_err(|e| e.to_string())?;
            let image = free_generators[slot]
                .act(&QuiverAlgebraElement::Quotient(slot_element))
                .map_err(|e| format!("{e:?}"))?;
            element = Some(match element {
                None => image,
                Some(acc) => acc.add(&image).map_err(|e| format!("{e:?}"))?,
            });
        }
        if let Some(e) = element {
            if e != free.zero_element() {
                module_generators.push(e);
            }
        }
    }
    if module_generators.is_empty() {
        println!("SUB all generators zero");
        return Ok(());
    }
    let module =
        subrepresentation(free, &module_generators).map_err(|e| format!("{e:?}"))?;
    let module_dim = module.dimension();
    let projective = is_projective_module(&module).map_err(|e| format!("{e:?}"))?;
    let mut profile = Vec::new();
    let mut syzygy_dims = Vec::new();
    let mut phi = None;
    if !projective && module_dim > 0 {
        for degree in 1..=spec.depth {
            let shifted = nth_syzygy(&module, &Integer::from(degree as i64 - 1))
                .map_err(|e| format!("{e:?}"))?;
            syzygy_dims.push(shifted.dimension());
            let ext = ext_over_algebra(&shifted, &module).map_err(|e| format!("{e:?}"))?;
            profile.push(ext.basis().len());
            if phi.is_none() && *profile.last().unwrap() != 0 {
                phi = Some(degree);
            }
        }
    }
    println!(
        "SUB dimA={dimension} selfinjective={selfinjective} dimM={module_dim} \
         projective={projective} ext(M,M)={profile:?} phi={phi:?} \
         syzygy_dims={syzygy_dims:?}"
    );
    Ok(())
}

fn main() -> Result<(), String> {
    let args: Vec<String> = std::env::args().collect();
    match args.get(1).map(String::as_str) {
        Some("detail") => detail(args.get(2).ok_or("detail needs a spec")?),
        Some("rigid") => rigid(args.get(2).ok_or("rigid needs a spec")?),
        Some("debug-act") => debug_act(args.get(2).ok_or("needs spec")?),
        Some("sub") => submode(args.get(2).ok_or("sub needs a spec")?),
        Some("pair") => pair(args.get(2).ok_or("pair needs a spec")?),
        Some("sweep") => {
            let family = args.get(2).ok_or("sweep needs a family")?;
            let workers = args
                .get(3)
                .and_then(|w| w.parse().ok())
                .unwrap_or(8);
            run_sweep(family, 20, workers)
        }
        Some("calibrate") => {
            for characteristic in [0_u64, 13, 101] {
                let spec = marczinzik_owens_spec(characteristic);
                let report = run_spec(&spec)?;
                print_report(&format!("marczinzik-owens char {characteristic}"), &report);
            }
            Ok(())
        }
        Some("probe") => {
            let text = args.get(2).ok_or("probe needs a spec argument")?;
            let spec = parse_spec(text)?;
            let report = run_spec(&spec)?;
            print_report("probe", &report);
            Ok(())
        }
        _ => Err("usage: calibrate | probe <spec>".into()),
    }
}
