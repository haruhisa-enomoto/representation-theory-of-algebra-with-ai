//! Exact GF(2) cubic-pair orbit census for D31 profile D.
//!
//! We fix the distinguished line `a=<e_0>` in the two-dimensional arrow
//! space.  Every allowed cubic tensor q has a nonzero left annihilator.  To
//! avoid scanning all 2^32 tensors, first normalize one annihilator to e_0,
//! enumerate the resulting 2^24 slice under its stabilizer, and then forget
//! the chosen annihilator by a union-find quotient.

use std::collections::{BTreeMap, HashMap, VecDeque};
use std::fs::File;
use std::io::{BufWriter, Write};
use std::time::Instant;

const SLICE_BITS: usize = 24;
const SLICE_SIZE: usize = 1 << SLICE_BITS;

#[derive(Clone)]
struct Action {
    tables: [[u32; 256]; 3],
}

impl Action {
    fn apply(&self, value: u32) -> u32 {
        self.tables[0][(value & 255) as usize]
            ^ self.tables[1][((value >> 8) & 255) as usize]
            ^ self.tables[2][((value >> 16) & 255) as usize]
    }
}

#[derive(Clone)]
struct Orbit {
    representative: u32,
    size: u32,
    e_rank: u8,
    f_rank: u8,
    e_a_rank: u8,
    intersection_rank: u8,
    forced_rank: u8,
    kernel_dimension: u8,
}

struct UnionFind {
    parent: Vec<usize>,
    rank: Vec<u8>,
}

impl UnionFind {
    fn new(n: usize) -> Self {
        Self {
            parent: (0..n).collect(),
            rank: vec![0; n],
        }
    }

    fn find(&mut self, mut x: usize) -> usize {
        let mut root = x;
        while self.parent[root] != root {
            root = self.parent[root];
        }
        while self.parent[x] != x {
            let next = self.parent[x];
            self.parent[x] = root;
            x = next;
        }
        root
    }

    fn union(&mut self, x: usize, y: usize) {
        let mut rx = self.find(x);
        let mut ry = self.find(y);
        if rx == ry {
            return;
        }
        if self.rank[rx] < self.rank[ry] {
            std::mem::swap(&mut rx, &mut ry);
        }
        self.parent[ry] = rx;
        if self.rank[rx] == self.rank[ry] {
            self.rank[rx] += 1;
        }
    }
}

fn bit_is_set(bits: &[u64], index: usize) -> bool {
    ((bits[index >> 6] >> (index & 63)) & 1) != 0
}

fn set_bit(bits: &mut [u64], index: usize) {
    bits[index >> 6] |= 1u64 << (index & 63);
}

fn insert_basis(basis: &mut [u8; 8], mut value: u8) -> bool {
    while value != 0 {
        let pivot = 7 - value.leading_zeros() as usize;
        if basis[pivot] != 0 {
            value ^= basis[pivot];
        } else {
            basis[pivot] = value;
            return true;
        }
    }
    false
}

fn rank(values: &[u8]) -> u8 {
    let mut basis = [0u8; 8];
    let mut answer = 0;
    for &value in values {
        if insert_basis(&mut basis, value) {
            answer += 1;
        }
    }
    answer
}

fn rows_from_slice(value: u32) -> [u8; 4] {
    [
        0,
        (value & 255) as u8,
        ((value >> 8) & 255) as u8,
        ((value >> 16) & 255) as u8,
    ]
}

fn f_columns(rows: &[u8; 4]) -> [u8; 4] {
    let mut answer = [0u8; 4];
    for right_y in 0..4 {
        let mut column = 0u8;
        for left_y in 0..4 {
            for x in 0..2 {
                let source_bit = x * 4 + right_y;
                if ((rows[left_y] >> source_bit) & 1) != 0 {
                    column |= 1 << (left_y * 2 + x);
                }
            }
        }
        answer[right_y] = column;
    }
    answer
}

fn e_a_values(rows: &[u8; 4]) -> Vec<u8> {
    let mut answer = Vec::new();
    for mask in 1u8..16 {
        let mut value = 0u8;
        for (index, &row) in rows.iter().enumerate() {
            if ((mask >> index) & 1) != 0 {
                value ^= row;
            }
        }
        if value != 0 && (value & 0xf0) == 0 {
            answer.push(value);
        }
    }
    answer
}

fn e_a_tensor_x(values: &[u8]) -> Vec<u8> {
    let mut answer = Vec::new();
    for &value in values {
        for x in 0..2 {
            let mut tensor = 0u8;
            for y in 0..4 {
                if ((value >> y) & 1) != 0 {
                    tensor |= 1 << (2 * y + x);
                }
            }
            answer.push(tensor);
        }
    }
    answer
}

fn invariants(value: u32) -> (u8, u8, u8, u8, u8, u8) {
    let rows = rows_from_slice(value);
    let e_rank = rank(&rows);
    let f = f_columns(&rows);
    let f_rank = rank(&f);
    let e_a = e_a_values(&rows);
    let e_a_rank = rank(&e_a);
    let e_a_x = e_a_tensor_x(&e_a);
    let e_a_x_rank = rank(&e_a_x);
    let mut joined = Vec::with_capacity(4 + e_a_x.len());
    joined.extend_from_slice(&f);
    joined.extend_from_slice(&e_a_x);
    let intersection_rank = f_rank + e_a_x_rank - rank(&joined);
    let forced_rank = 2 * e_rank + f_rank - intersection_rank;
    let kernel_dimension = 4 - e_rank;
    (
        e_rank,
        f_rank,
        e_a_rank,
        intersection_rank,
        forced_rank,
        kernel_dimension,
    )
}

fn action_columns(gu: [u8; 2], gv: [u8; 4]) -> [u32; 32] {
    let mut columns = [0u32; 32];
    for left_y in 0..4 {
        for x in 0..2 {
            for right_y in 0..4 {
                let source = left_y * 8 + x * 4 + right_y;
                let mut image = 0u32;
                for left_out in 0..4 {
                    if ((gv[left_y] >> left_out) & 1) == 0 {
                        continue;
                    }
                    for x_out in 0..2 {
                        if ((gu[x] >> x_out) & 1) == 0 {
                            continue;
                        }
                        for right_out in 0..4 {
                            if ((gv[right_y] >> right_out) & 1) != 0 {
                                image ^= 1u32 << (left_out * 8 + x_out * 4 + right_out);
                            }
                        }
                    }
                }
                columns[source] = image;
            }
        }
    }
    columns
}

fn apply_columns(columns: &[u32; 32], mut value: u32) -> u32 {
    let mut answer = 0u32;
    while value != 0 {
        let bit = value.trailing_zeros() as usize;
        answer ^= columns[bit];
        value &= value - 1;
    }
    answer
}

fn slice_action(gu: [u8; 2], gv: [u8; 4]) -> Action {
    let columns = action_columns(gu, gv);
    let mut tables = [[0u32; 256]; 3];
    for block in 0..3 {
        for byte in 0..256u32 {
            let image = apply_columns(&columns, byte << (8 * (block + 1)));
            assert_eq!(image & 255, 0);
            tables[block][byte as usize] = image >> 8;
        }
    }
    Action { tables }
}

fn stabilizer_generators() -> Vec<Action> {
    let identity_u = [1u8, 2u8];
    let identity_v = [1u8, 2u8, 4u8, 8u8];
    let mut changes = Vec::new();

    // Stabilizer of a=e_0 in GL(2,2).
    changes.push(([1, 3], identity_v));

    // GL(span(e_1,e_2,e_3)).
    changes.push((identity_u, [1, 4, 2, 8]));
    changes.push((identity_u, [1, 2, 8, 4]));
    changes.push((identity_u, [1, 6, 4, 8]));

    // Unipotent radical preserving the hyperplane span(e_1,e_2,e_3).
    changes.push((identity_u, [3, 2, 4, 8]));

    changes
        .into_iter()
        .map(|(gu, gv)| slice_action(gu, gv))
        .collect()
}

fn determinant_nonzero(columns: [u8; 4]) -> bool {
    rank(&columns) == 4
}

fn all_gl4() -> Vec<[u8; 4]> {
    let mut answer = Vec::with_capacity(20160);
    for packed in 0u32..(1u32 << 16) {
        let columns = [
            (packed & 15) as u8,
            ((packed >> 4) & 15) as u8,
            ((packed >> 8) & 15) as u8,
            ((packed >> 12) & 15) as u8,
        ];
        if determinant_nonzero(columns) {
            answer.push(columns);
        }
    }
    assert_eq!(answer.len(), 20160);
    answer
}

fn first_row(columns: &[u8; 4]) -> u8 {
    let mut answer = 0u8;
    for (index, &column) in columns.iter().enumerate() {
        if (column & 1) != 0 {
            answer |= 1 << index;
        }
    }
    answer
}

fn kernel_vectors(rows: &[u8; 4]) -> Vec<u8> {
    let mut answer = Vec::new();
    for mask in 1u8..16 {
        let mut value = 0u8;
        for (index, &row) in rows.iter().enumerate() {
            if ((mask >> index) & 1) != 0 {
                value ^= row;
            }
        }
        if value == 0 {
            answer.push(mask);
        }
    }
    answer
}

fn json_map(distribution: &BTreeMap<String, u64>) -> String {
    distribution
        .iter()
        .map(|(key, value)| format!("    \"{}\": {}", key, value))
        .collect::<Vec<_>>()
        .join(",\n")
}

fn main() {
    let started = Instant::now();
    let word_count = (SLICE_SIZE + 63) / 64;
    let mut allowed = vec![0u64; word_count];
    let mut allowed_count = 0u64;
    let mut invariant_distribution: BTreeMap<String, u64> = BTreeMap::new();

    for value in 1..SLICE_SIZE {
        let (er, fr, ar, ir, forced, kd) = invariants(value as u32);
        if forced <= 7 {
            set_bit(&mut allowed, value);
            allowed_count += 1;
            *invariant_distribution
                .entry(format!("{},{},{},{},{},{}", er, fr, ar, ir, forced, kd))
                .or_default() += 1;
        }
    }
    eprintln!(
        "allowed normalized tensors: {} ({:.3}s)",
        allowed_count,
        started.elapsed().as_secs_f64()
    );

    let actions = stabilizer_generators();
    let mut seen = vec![0u64; word_count];
    let mut orbit_id = vec![u32::MAX; SLICE_SIZE];
    let mut orbits = Vec::new();
    let mut queue = VecDeque::new();

    for seed in 1..SLICE_SIZE {
        if !bit_is_set(&allowed, seed) || bit_is_set(&seen, seed) {
            continue;
        }
        let id = orbits.len() as u32;
        set_bit(&mut seen, seed);
        orbit_id[seed] = id;
        queue.push_back(seed as u32);
        let mut size = 0u32;
        while let Some(current) = queue.pop_front() {
            size += 1;
            for action in &actions {
                let image = action.apply(current);
                let image_index = image as usize;
                assert!(bit_is_set(&allowed, image_index));
                if !bit_is_set(&seen, image_index) {
                    set_bit(&mut seen, image_index);
                    orbit_id[image_index] = id;
                    queue.push_back(image);
                }
            }
        }
        let (er, fr, ar, ir, forced, kd) = invariants(seed as u32);
        orbits.push(Orbit {
            representative: seed as u32,
            size,
            e_rank: er,
            f_rank: fr,
            e_a_rank: ar,
            intersection_rank: ir,
            forced_rank: forced,
            kernel_dimension: kd,
        });
    }
    eprintln!(
        "enhanced orbits: {} ({:.3}s)",
        orbits.len(),
        started.elapsed().as_secs_f64()
    );
    assert_eq!(
        orbits.iter().map(|orbit| orbit.size as u64).sum::<u64>(),
        allowed_count
    );

    let gl4 = all_gl4();
    let mut normalizers = [[0u8; 4]; 16];
    for matrix in &gl4 {
        let row = first_row(matrix) as usize;
        if row != 0 && normalizers[row] == [0; 4] {
            normalizers[row] = *matrix;
        }
    }
    assert!(normalizers[1..].iter().all(|matrix| *matrix != [0; 4]));

    let identity_u = [1u8, 2u8];
    let normalizer_actions: Vec<[u32; 32]> = normalizers
        .iter()
        .map(|&gv| {
            if gv == [0; 4] {
                [0u32; 32]
            } else {
                action_columns(identity_u, gv)
            }
        })
        .collect();

    let mut union_find = UnionFind::new(orbits.len());
    for (id, orbit) in orbits.iter().enumerate() {
        let q = orbit.representative << 8;
        let rows = rows_from_slice(orbit.representative);
        for kernel in kernel_vectors(&rows) {
            let image = apply_columns(&normalizer_actions[kernel as usize], q);
            assert_eq!(image & 255, 0);
            let image_slice = (image >> 8) as usize;
            assert!(bit_is_set(&allowed, image_slice));
            let target = orbit_id[image_slice];
            assert_ne!(target, u32::MAX);
            union_find.union(id, target as usize);
        }
    }

    let mut components: HashMap<usize, Vec<usize>> = HashMap::new();
    for id in 0..orbits.len() {
        let root = union_find.find(id);
        components.entry(root).or_default().push(id);
    }

    let mut q_rows = Vec::new();
    let mut q_orbit_size_distribution: BTreeMap<String, u64> = BTreeMap::new();
    let mut q_type_distribution: BTreeMap<String, u64> = BTreeMap::new();
    let mut total_q = 0u64;
    for ids in components.values() {
        let first = &orbits[ids[0]];
        assert!(ids.iter().all(|&id| {
            let orbit = &orbits[id];
            orbit.e_rank == first.e_rank
                && orbit.f_rank == first.f_rank
                && orbit.e_a_rank == first.e_a_rank
                && orbit.intersection_rank == first.intersection_rank
                && orbit.forced_rank == first.forced_rank
                && orbit.kernel_dimension == first.kernel_dimension
        }));
        let enhanced_sum: u64 = ids.iter().map(|&id| orbits[id].size as u64).sum();
        let kernel_lines = (1u64 << first.kernel_dimension) - 1;
        let numerator = 15 * enhanced_sum;
        assert_eq!(numerator % kernel_lines, 0);
        let q_orbit_size = numerator / kernel_lines;
        assert_eq!(40320 % q_orbit_size, 0);
        total_q += q_orbit_size;
        *q_orbit_size_distribution
            .entry(q_orbit_size.to_string())
            .or_default() += 1;
        let signature = format!(
            "{},{},{},{},{}",
            first.e_rank, first.f_rank, first.e_a_rank, first.intersection_rank, first.forced_rank
        );
        *q_type_distribution.entry(signature.clone()).or_default() += 1;
        let representative = ids
            .iter()
            .map(|&id| orbits[id].representative)
            .min()
            .unwrap();
        q_rows.push((
            representative,
            q_orbit_size,
            ids.len(),
            enhanced_sum,
            first.clone(),
        ));
    }
    q_rows.sort_by_key(|row| row.0);
    eprintln!(
        "q orbits: {}, total allowed q: {} ({:.3}s)",
        q_rows.len(),
        total_q,
        started.elapsed().as_secs_f64()
    );

    let output_arg = std::env::args()
        .nth(1)
        .expect("usage: cubic_types OUTPUT.json");
    let output_path = std::path::Path::new(&output_arg);
    let file = File::create(output_path).unwrap();
    let mut output = BufWriter::new(file);
    writeln!(output, "{{").unwrap();
    writeln!(
        output,
        "  \"schema\": \"rank2-d31-profile-d-cubic-orbits-v1\","
    )
    .unwrap();
    writeln!(output, "  \"status\": \"verified-computationally\",").unwrap();
    writeln!(output, "  \"field\": \"GF(2)\",").unwrap();
    writeln!(output, "  \"fixed_a\": 1,").unwrap();
    writeln!(output, "  \"normalized_slice_size\": {},", SLICE_SIZE - 1).unwrap();
    writeln!(
        output,
        "  \"allowed_normalized_tensors\": {},",
        allowed_count
    )
    .unwrap();
    writeln!(output, "  \"enhanced_orbits\": {},", orbits.len()).unwrap();
    writeln!(output, "  \"q_orbits\": {},", q_rows.len()).unwrap();
    writeln!(output, "  \"allowed_q\": {},", total_q).unwrap();
    writeln!(
        output,
        "  \"runtime_seconds\": {:.6},",
        started.elapsed().as_secs_f64()
    )
    .unwrap();
    writeln!(output, "  \"normalized_invariant_distribution\": {{").unwrap();
    writeln!(output, "{}", json_map(&invariant_distribution)).unwrap();
    writeln!(output, "  }},").unwrap();
    writeln!(output, "  \"q_orbit_size_distribution\": {{").unwrap();
    writeln!(output, "{}", json_map(&q_orbit_size_distribution)).unwrap();
    writeln!(output, "  }},").unwrap();
    writeln!(output, "  \"q_type_orbit_distribution\": {{").unwrap();
    writeln!(output, "{}", json_map(&q_type_distribution)).unwrap();
    writeln!(output, "  }},").unwrap();
    writeln!(output, "  \"representatives\": [").unwrap();
    for (index, (representative, orbit_size, enhanced_count, enhanced_sum, orbit)) in
        q_rows.iter().enumerate()
    {
        writeln!(output, "    {{").unwrap();
        writeln!(output, "      \"q\": {},", representative << 8).unwrap();
        writeln!(output, "      \"normalized_q\": {},", representative).unwrap();
        writeln!(output, "      \"orbit_size\": {},", orbit_size).unwrap();
        writeln!(
            output,
            "      \"enhanced_component_orbits\": {},",
            enhanced_count
        )
        .unwrap();
        writeln!(output, "      \"enhanced_slice_size\": {},", enhanced_sum).unwrap();
        writeln!(output, "      \"e_rank\": {},", orbit.e_rank).unwrap();
        writeln!(output, "      \"f_rank\": {},", orbit.f_rank).unwrap();
        writeln!(output, "      \"e_a_rank\": {},", orbit.e_a_rank).unwrap();
        writeln!(
            output,
            "      \"intersection_rank\": {},",
            orbit.intersection_rank
        )
        .unwrap();
        writeln!(output, "      \"forced_p_rank\": {}", orbit.forced_rank).unwrap();
        writeln!(
            output,
            "    }}{}",
            if index + 1 == q_rows.len() { "" } else { "," }
        )
        .unwrap();
    }
    writeln!(output, "  ]").unwrap();
    writeln!(output, "}}").unwrap();
    output.flush().unwrap();
}
