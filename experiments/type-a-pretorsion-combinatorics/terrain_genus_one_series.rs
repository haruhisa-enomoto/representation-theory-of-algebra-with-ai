//! Certify the genus-one terrain series by canonical theta-leaf growth.
//!
//! Every genus-one D-cycle terrain graph has a unique one-cycle theta core.
//! Repeatedly deleting the smallest off-core leaf gives a canonical history.
//! Reversing these histories enumerates all objects without duplication.  The
//! same run also isolates triangle decorations and the two ordered types of
//! four-vertex theta core, providing closed tests for the prospective channel
//! grammar before it is used on the full theta-template family.

use std::collections::{HashMap, HashSet};
use std::fs;
use std::path::PathBuf;
use std::time::Instant;
use std::time::SystemTime;

type Edge = (usize, usize);
type Graph = Vec<Edge>;

fn edge(a: usize, b: usize) -> Edge {
    if a < b {
        (a, b)
    } else {
        (b, a)
    }
}

fn range_inc(start: usize, end: usize) -> Vec<usize> {
    if start > end {
        Vec::new()
    } else {
        (start..=end).collect()
    }
}

fn range_dec(start: usize, end: usize) -> Vec<usize> {
    if start < end {
        Vec::new()
    } else {
        (end..=start).rev().collect()
    }
}

fn graph_from_paths(n: usize, paths: &[Vec<usize>; 3]) -> Option<Graph> {
    let mut chosen = HashSet::new();
    for p in paths {
        let vertices: HashSet<_> = p.iter().copied().collect();
        if vertices.len() != p.len() {
            return None;
        }
        for window in p.windows(2) {
            if window[0] == window[1] {
                return None;
            }
            chosen.insert(edge(window[0], window[1]));
        }
    }
    let mut degrees = vec![0usize; n];
    for &(a, b) in &chosen {
        degrees[a] += 1;
        degrees[b] += 1;
    }
    degrees.sort_unstable();
    let mut expected = vec![2usize; n];
    expected[n - 2] = 3;
    expected[n - 1] = 3;
    if chosen.len() != n + 1 || degrees != expected {
        return None;
    }
    let mut result: Vec<_> = chosen.into_iter().collect();
    result.sort_unstable();
    Some(result)
}

fn reflect(n: usize, paths: [Vec<usize>; 3]) -> [Vec<usize>; 3] {
    paths.map(|p| p.into_iter().map(|v| n - 1 - v).collect())
}

fn one_cycle_paths(n: usize, a: usize, b: usize) -> Vec<[Vec<usize>; 3]> {
    let top = n - 1;
    if a > 0 && b < top {
        if b == a + 1 {
            return Vec::new();
        }
        let direct = vec![a, b];
        let mut up = vec![a];
        up.extend(range_inc(a + 1, b - 1));
        up.push(b);
        let mut down = vec![a];
        down.extend(range_dec(b - 1, a + 1));
        down.push(b);
        let mut e0 = vec![a];
        e0.extend(range_dec(a - 1, 0));
        e0.extend(range_dec(top, b + 1));
        e0.push(b);
        let mut e1 = vec![a];
        if a >= 2 {
            e1.extend(range_dec(a - 1, 1));
        }
        e1.extend([top, 0]);
        if top >= b + 2 {
            e1.extend(range_dec(top - 1, b + 1));
        }
        e1.push(b);
        let mut out = Vec::new();
        for middle in [up, down] {
            for exterior in [e0.clone(), e1.clone()] {
                out.push([direct.clone(), middle.clone(), exterior]);
            }
        }
        return out;
    }
    if a == 0 && b < top {
        let direct = vec![0, b];
        let up = range_inc(0, b);
        let mut down = vec![0];
        if b >= 2 {
            down.extend(range_dec(b - 1, 1));
        }
        down.push(b);
        let mut full = vec![0];
        full.extend(range_dec(top, b + 1));
        full.push(b);
        let mut no_top = vec![0];
        if top >= b + 2 {
            no_top.extend(range_dec(top - 1, b + 1));
        }
        no_top.push(b);
        let single = vec![0, top, b];
        let mut max_middle = vec![0, top];
        if b >= 2 {
            max_middle.extend(range_inc(1, b - 1));
        }
        max_middle.push(b);
        let mut low = vec![0];
        if top >= b + 3 {
            low.extend(range_dec(top - 2, b + 1));
        }
        low.push(b);
        let penultimate = vec![0, top - 1, b];
        return vec![
            [direct.clone(), up.clone(), full.clone()],
            [direct.clone(), down, full],
            [up, no_top.clone(), single],
            [direct, no_top, max_middle.clone()],
            [low, penultimate, max_middle],
        ];
    }
    if a > 0 && b == top {
        return one_cycle_paths(n, 0, top - a)
            .into_iter()
            .map(|p| reflect(n, p))
            .collect();
    }
    assert!(a == 0 && b == top);
    let direct = vec![0, top];
    let cross = vec![0, top - 1, 1, top];
    let mut up = vec![0];
    if top >= 3 {
        up.extend(range_inc(2, top - 2));
    }
    up.push(top);
    let mut down = vec![0];
    if top >= 3 {
        down.extend(range_dec(top - 2, 2));
    }
    down.push(top);
    vec![[direct.clone(), cross.clone(), up], [direct, cross, down]]
}

fn cores(n: usize) -> Vec<Graph> {
    let mut result = HashSet::new();
    for a in 0..n {
        for b in a + 1..n {
            for paths in one_cycle_paths(n, a, b) {
                if let Some(graph) = graph_from_paths(n, &paths) {
                    result.insert(graph);
                }
            }
        }
    }
    let mut rows: Vec<_> = result.into_iter().collect();
    rows.sort();
    rows
}

fn branch_vertices(graph: &Graph, vertex_count: usize) -> (usize, usize) {
    let mut degrees = vec![0usize; vertex_count];
    for &(first, second) in graph {
        degrees[first] += 1;
        degrees[second] += 1;
    }
    let branch: Vec<_> = degrees
        .iter()
        .enumerate()
        .filter_map(|(vertex, &degree)| (degree == 3).then_some(vertex))
        .collect();
    assert_eq!(branch.len(), 2);
    (branch[0], branch[1])
}

fn core_category(graph: &Graph, vertex_count: usize) -> &'static str {
    let (source, target) = branch_vertices(graph, vertex_count);
    let maximum = vertex_count - 1;
    let middle = target - source - 1;
    if source > 0 && target < maximum {
        return if middle == 1 {
            "interior_middle_1"
        } else {
            "interior_middle_ge_2"
        };
    }
    if source == 0 && target == maximum {
        return "both_boundary";
    }
    let exterior = if source == 0 {
        maximum - target
    } else {
        source
    };
    match (middle, exterior) {
        (0, _) => "one_boundary_middle_0",
        (1, _) => "one_boundary_middle_1",
        (_, 1) => "one_boundary_long_exterior_1",
        (_, 2) => "one_boundary_long_exterior_2",
        _ => "one_boundary_long_exterior_ge_3",
    }
}

fn crosses(first: Edge, second: Edge) -> Option<Edge> {
    let (a, b) = first;
    let (c, d) = second;
    if a < c && c < b && b < d {
        Some((a, d))
    } else if c < a && a < d && d < b {
        Some((c, b))
    } else {
        None
    }
}

fn shift_vertex(v: usize, gap: usize) -> usize {
    if v < gap {
        v
    } else {
        v + 1
    }
}

fn insert_leaf(graph: &Graph, core: u64, gap: usize, parent: usize) -> Option<(Graph, u64)> {
    let shifted_parent = shift_vertex(parent, gap);
    let bridge = edge(gap, shifted_parent);
    let mut shifted = Vec::with_capacity(graph.len() + 1);
    for &(a, b) in graph {
        shifted.push(edge(shift_vertex(a, gap), shift_vertex(b, gap)));
    }
    shifted.push(bridge);
    shifted.sort_unstable();
    for &old in &shifted {
        if old == bridge {
            continue;
        }
        if let Some(forced) = crosses(bridge, old) {
            if shifted.binary_search(&forced).is_err() {
                return None;
            }
        }
    }
    let mut new_core = 0u64;
    for old in 0..graph_vertex_count(graph) {
        if core & (1u64 << old) != 0 {
            new_core |= 1u64 << shift_vertex(old, gap);
        }
    }
    Some((shifted, new_core))
}

fn graph_vertex_count(graph: &Graph) -> usize {
    graph.iter().flat_map(|&(a, b)| [a, b]).max().unwrap() + 1
}

fn new_leaf_is_canonical(graph: &Graph, core: u64, new_vertex: usize) -> bool {
    let n = graph_vertex_count(graph);
    let mut degree = vec![0usize; n];
    for &(a, b) in graph {
        degree[a] += 1;
        degree[b] += 1;
    }
    (0..new_vertex).all(|v| core & (1u64 << v) != 0 || degree[v] != 1)
}

fn grow(
    graph: &Graph,
    core: u64,
    category: &'static str,
    maximum_vertex_count: usize,
    counts: &mut HashMap<(usize, usize, &'static str), (u64, u64)>,
) {
    let vertex_count = graph_vertex_count(graph);
    let core_vertex_count = core.count_ones() as usize;
    let entry = counts
        .entry((vertex_count, core_vertex_count, category))
        .or_default();
    entry.0 += 1;
    if core & 1 != 0 && core & (1u64 << (vertex_count - 1)) != 0 {
        entry.1 += 1;
    }
    if vertex_count == maximum_vertex_count {
        return;
    }
    for gap in 0..=vertex_count {
        for parent in 0..vertex_count {
            if let Some((next, next_core)) = insert_leaf(graph, core, gap, parent) {
                if new_leaf_is_canonical(&next, next_core, gap) {
                    grow(&next, next_core, category, maximum_vertex_count, counts);
                }
            }
        }
    }
}

type Series = Vec<i128>;

fn series_add(rows: &[Series], degree_bound: usize) -> Series {
    (0..=degree_bound)
        .map(|degree| {
            rows.iter()
                .map(|row| row.get(degree).copied().unwrap_or(0))
                .sum()
        })
        .collect()
}

fn series_scale(row: &Series, scalar: i128) -> Series {
    row.iter().map(|value| scalar * value).collect()
}

fn series_multiply(left: &Series, right: &Series, degree_bound: usize) -> Series {
    let mut result = vec![0; degree_bound + 1];
    for (first, left_value) in left.iter().enumerate() {
        for (second, right_value) in right.iter().enumerate() {
            if first + second <= degree_bound {
                result[first + second] += left_value * right_value;
            }
        }
    }
    result
}

fn series_inverse(row: &Series, degree_bound: usize) -> Series {
    assert_eq!(row[0], 1);
    let mut result = vec![1];
    for degree in 1..=degree_bound {
        result.push(
            -(1..=degree.min(row.len() - 1))
                .map(|index| row[index] * result[degree - index])
                .sum::<i128>(),
        );
    }
    result
}

fn series_power(row: &Series, exponent: usize, degree_bound: usize) -> Series {
    let mut result = vec![0; degree_bound + 1];
    result[0] = 1;
    for _ in 0..exponent {
        result = series_multiply(&result, row, degree_bound);
    }
    result
}

fn catalan(index: usize) -> i128 {
    let mut result = 1i128;
    for step in 1..=index {
        result = result * (index + step) as i128 / step as i128;
    }
    result / (index + 1) as i128
}

fn outer_tree_series(degree_bound: usize) -> Series {
    let mut outer_tree = vec![0; degree_bound + 1];
    for degree in 1..=degree_bound {
        outer_tree[degree] = (1i128 << (degree - 1)) * catalan(degree - 1);
    }
    outer_tree
}

fn predicted_series(degree_bound: usize) -> (Series, Series) {
    let mut one = vec![0; degree_bound + 1];
    one[0] = 1;
    let outer_tree = outer_tree_series(degree_bound);
    let powers: Vec<_> = (0..=6)
        .map(|power| series_power(&outer_tree, power, degree_bound))
        .collect();
    let numerator = series_add(
        &[
            series_scale(&powers[0], 4),
            series_scale(&powers[1], -3),
            series_scale(&powers[2], 5),
            series_scale(&powers[3], 2),
            series_scale(&powers[5], -1),
            series_scale(&powers[6], -1),
        ],
        degree_bound,
    );
    let base = series_multiply(&powers[3], &numerator, degree_bound);
    let one_minus_outer = series_add(&[one.clone(), series_scale(&outer_tree, -1)], degree_bound);
    let one_minus_twice_outer =
        series_add(&[one.clone(), series_scale(&outer_tree, -2)], degree_bound);
    let one_minus_four_times_outer =
        series_add(&[one, series_scale(&outer_tree, -4)], degree_bound);
    let cyclic = series_multiply(
        &base,
        &series_multiply(
            &series_inverse(&one_minus_outer, degree_bound),
            &series_power(
                &series_inverse(&one_minus_twice_outer, degree_bound),
                4,
                degree_bound,
            ),
            degree_bound,
        ),
        degree_bound,
    );
    let total = series_multiply(
        &base,
        &series_multiply(
            &series_power(
                &series_inverse(&one_minus_outer, degree_bound),
                3,
                degree_bound,
            ),
            &series_multiply(
                &series_power(
                    &series_inverse(&one_minus_twice_outer, degree_bound),
                    3,
                    degree_bound,
                ),
                &series_inverse(&one_minus_four_times_outer, degree_bound),
                degree_bound,
            ),
            degree_bound,
        ),
        degree_bound,
    );
    (total, cyclic)
}

fn predicted_minimal_core_profiles(degree_bound: usize) -> (Series, Series) {
    let mut one = vec![0; degree_bound + 1];
    one[0] = 1;
    let outer_tree = outer_tree_series(degree_bound);
    let one_minus_twice_outer =
        series_add(&[one.clone(), series_scale(&outer_tree, -2)], degree_bound);
    let free_word = series_inverse(&one_minus_twice_outer, degree_bound);
    let triangle_channel = series_multiply(
        &series_power(&outer_tree, 2, degree_bound),
        &free_word,
        degree_bound,
    );
    let optional_channel = series_add(&[one.clone(), triangle_channel.clone()], degree_bound);
    let boundary_channels = series_add(&[one, series_scale(&triangle_channel, 2)], degree_bound);
    let edge_channels = series_power(&free_word, 5, degree_bound);
    (
        series_multiply(&edge_channels, &boundary_channels, degree_bound),
        series_multiply(
            &edge_channels,
            &series_power(&optional_channel, 2, degree_bound),
            degree_bound,
        ),
    )
}

fn predicted_triangle_core_profile(degree_bound: usize) -> Series {
    let mut one = vec![0; degree_bound + 1];
    one[0] = 1;
    let outer_tree = outer_tree_series(degree_bound);
    let one_minus_twice_outer =
        series_add(&[one.clone(), series_scale(&outer_tree, -2)], degree_bound);
    let free_word = series_inverse(&one_minus_twice_outer, degree_bound);
    let triangle_channel = series_add(
        &[
            one,
            series_multiply(
                &series_power(&outer_tree, 2, degree_bound),
                &free_word,
                degree_bound,
            ),
        ],
        degree_bound,
    );
    series_multiply(
        &series_power(&free_word, 3, degree_bound),
        &triangle_channel,
        degree_bound,
    )
}

fn parse_arguments() -> (usize, Option<PathBuf>) {
    let mut maximum_vertex_count = 11usize;
    let mut output = None;
    let mut arguments = std::env::args().skip(1);
    while let Some(argument) = arguments.next() {
        match argument.as_str() {
            "--through" => {
                maximum_vertex_count = arguments.next().unwrap().parse().unwrap();
            }
            "--output-json" => {
                output = Some(PathBuf::from(arguments.next().unwrap()));
            }
            _ => panic!("unknown argument: {}", argument),
        }
    }
    assert!((4..=12).contains(&maximum_vertex_count));
    (maximum_vertex_count, output)
}

fn main() {
    let (maximum_vertex_count, output) = parse_arguments();
    let started = Instant::now();
    let mut counts = HashMap::new();
    grow(
        &vec![(0, 1), (0, 2), (1, 2)],
        0b111,
        "triangle",
        maximum_vertex_count,
        &mut counts,
    );
    for core_vertex_count in 4..=maximum_vertex_count {
        let core_rows = cores(core_vertex_count);
        let expected = if core_vertex_count == 4 {
            4
        } else if core_vertex_count == 5 {
            17
        } else {
            2 * core_vertex_count * core_vertex_count - 6 * core_vertex_count - 2
        };
        assert_eq!(core_rows.len(), expected);
        for graph in core_rows {
            let category = core_category(&graph, core_vertex_count);
            grow(
                &graph,
                (1u64 << core_vertex_count) - 1,
                category,
                maximum_vertex_count,
                &mut counts,
            );
        }
    }
    let (predicted_total, predicted_cyclic) = predicted_series(maximum_vertex_count - 1);
    let maximum_triangle_off_core = maximum_vertex_count - 3;
    let predicted_triangle_core = predicted_triangle_core_profile(maximum_triangle_off_core);
    let mut triangle_core_rows = Vec::new();
    for off_core_vertex_count in 0..=maximum_triangle_off_core {
        let vertex_count = off_core_vertex_count + 3;
        let count = counts
            .get(&(vertex_count, 3, "triangle"))
            .map(|row| row.1)
            .unwrap_or(0);
        assert_eq!(
            count as i128,
            predicted_triangle_core[off_core_vertex_count]
        );
        triangle_core_rows.push(format!(
            "{{\"off_core_vertex_count\":{off_core_vertex_count},\"count\":{count}}}"
        ));
    }
    let maximum_off_core = maximum_vertex_count - 4;
    let (predicted_boundary_core, predicted_diagonal_core) =
        predicted_minimal_core_profiles(maximum_off_core);
    let mut minimal_core_rows = Vec::new();
    for off_core_vertex_count in 0..=maximum_off_core {
        let vertex_count = off_core_vertex_count + 4;
        let boundary_count = counts
            .get(&(vertex_count, 4, "one_boundary_middle_0"))
            .map(|row| row.1)
            .unwrap_or(0);
        let diagonal_count = counts
            .get(&(vertex_count, 4, "one_boundary_middle_1"))
            .map(|row| row.1)
            .unwrap_or(0);
        assert_eq!(
            boundary_count as i128,
            2 * predicted_boundary_core[off_core_vertex_count]
        );
        assert_eq!(
            diagonal_count as i128,
            2 * predicted_diagonal_core[off_core_vertex_count]
        );
        minimal_core_rows.push(format!(
            "{{\"off_core_vertex_count\":{off_core_vertex_count},\"boundary_missing_two_core_count\":{boundary_count},\"diagonal_missing_two_core_count\":{diagonal_count}}}"
        ));
    }
    let mut json_rows = Vec::new();
    for vertex_count in 4..=maximum_vertex_count {
        let mut strata = Vec::new();
        let mut total = 0u64;
        let mut cyclic = 0u64;
        for core_vertex_count in 4..=vertex_count {
            let mut category_rows: Vec<_> = counts
                .iter()
                .filter_map(
                    |(
                        &(row_vertex_count, row_core_vertex_count, category),
                        &(category_total, category_cyclic),
                    )| {
                        (row_vertex_count == vertex_count
                            && row_core_vertex_count == core_vertex_count)
                            .then_some((category, category_total, category_cyclic))
                    },
                )
                .collect();
            category_rows.sort();
            let stratum_total = category_rows
                .iter()
                .map(|(_, category_total, _)| category_total)
                .sum::<u64>();
            let stratum_cyclic = category_rows
                .iter()
                .map(|(_, _, category_cyclic)| category_cyclic)
                .sum::<u64>();
            total += stratum_total;
            cyclic += stratum_cyclic;
            let category_json: Vec<_> = category_rows
                .iter()
                .map(|(category, category_total, category_cyclic)| {
                    format!(
                        "{{\"category\":\"{category}\",\"count\":{category_total},\"theta_outer_piece_count\":{category_cyclic}}}"
                    )
                })
                .collect();
            strata.push(format!(
                "{{\"core_vertex_count\":{core_vertex_count},\"count\":{stratum_total},\"theta_outer_piece_count\":{stratum_cyclic},\"core_categories\":[{}]}}",
                category_json.join(",")
            ));
        }
        assert_eq!(total as i128, predicted_total[vertex_count - 1]);
        assert_eq!(cyclic as i128, predicted_cyclic[vertex_count - 1]);
        json_rows.push(format!(
            "{{\"vertex_count\":{vertex_count},\"genus_one_count\":{total},\"theta_outer_piece_count\":{cyclic},\"core_strata\":[{}]}}",
            strata.join(",")
        ));
    }
    let elapsed = started.elapsed().as_secs_f64();
    let generated_at_unix = SystemTime::now()
        .duration_since(SystemTime::UNIX_EPOCH)
        .unwrap()
        .as_secs();
    let payload = format!(
        "{{\n  \"schema\": \"terrain-genus-one-series-v1\",\n  \"generated_at_unix\": {generated_at_unix},\n  \"agent\": \"codex\",\n  \"backend\": \"deterministic canonical theta-leaf growth in Rust\",\n  \"deterministic\": true,\n  \"scope\": {{\"complete_vertex_count\":[4,{maximum_vertex_count}]}},\n  \"outer_tree_equation\": \"B=x/(1-2B)\",\n  \"channel_coordinates\": {{\"W\":\"1/(1-2B)\",\"Z\":\"B^2 W\"}},\n  \"genus_one_formula\": \"B^3(4-3B+5B^2+2B^3-B^5-B^6)/((1-B)^3(1-2B)^3(1-4B))\",\n  \"theta_outer_piece_formula\": \"B^3(4-3B+5B^2+2B^3-B^5-B^6)/((1-B)(1-2B)^4)\",\n  \"triangle_core_formula\": {{\"positive\":\"W^3(1+Z)\",\"rational\":\"(1+B^2/(1-2B))/(1-2B)^3\"}},\n  \"triangle_core_rows\": [\n    {}\n  ],\n  \"minimal_theta_core_formulas\": {{\"boundary_missing_per_core\":{{\"positive\":\"W^5(1+2Z)\",\"rational\":\"((1-B)^4-B^4)/(1-2B)^7\"}},\"diagonal_missing_per_core\":{{\"positive\":\"W^5(1+Z)^2\",\"rational\":\"(1-B)^4/(1-2B)^7\"}}}},\n  \"minimal_theta_core_rows\": [\n    {}\n  ],\n  \"rows\": [\n    {}\n  ],\n  \"elapsed_seconds\": {elapsed:.6}\n}}\n",
        triangle_core_rows.join(",\n    "),
        minimal_core_rows.join(",\n    "),
        json_rows.join(",\n    ")
    );
    if let Some(path) = output {
        fs::write(path, payload).unwrap();
    } else {
        print!("{payload}");
    }
}
