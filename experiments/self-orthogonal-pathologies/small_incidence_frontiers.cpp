// Enumerate marked bounded crowns and test the posets extending them.
// The mathematical implications of the tests are in the accompanying result.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint32_t;
using Rows = std::array<Mask, 32>;
using Counts = std::map<std::string, std::uint64_t>;

Mask bit(int vertex) { return Mask{1} << vertex; }
Mask initial(int size) { return bit(size) - 1; }
int first(Mask set) { return std::countr_zero(set); }
int size_of(Mask set) { return std::popcount(set); }

struct Poset {
    int size = 0;
    int intervals = 0;
    Rows below{};
    Rows above{};
};

Mask union_of_rows(const Rows& rows, Mask vertices) {
    Mask result = 0;
    for (; vertices; vertices &= vertices - 1)
        result |= rows[first(vertices)];
    return result;
}

Mask minimal(const Rows& below, Mask vertices) {
    Mask result = 0;
    for (Mask scan = vertices; scan; scan &= scan - 1) {
        int i = first(scan);
        if (!(below[i] & vertices))
            result |= bit(i);
    }
    return result;
}

bool has_common_upper(const Rows& below, const Rows& above, int vertex) {
    Mask covers = minimal(below, above[vertex]);
    Mask seen = 0;
    for (; covers; covers &= covers - 1) {
        Mask successors = above[first(covers)];
        if (seen & successors)
            return true;
        seen |= successors;
    }
    return false;
}

// Kleiner's three possible critical patterns through seven points.
bool finite_subspace_type(const Poset& p, Mask vertices) {
    if (size_of(vertices) < 4)
        return true;
    if (size_of(vertices) > 7)
        return false;
    for (Mask subset = vertices; subset; subset = (subset - 1) & vertices) {
        int n = size_of(subset);
        if (n != 4 && n != 6 && n != 7)
            continue;
        std::array<int, 8> chains{};
        bool disjoint_chains = true;
        for (Mask remaining = subset; remaining && disjoint_chains;) {
            int i = first(remaining);
            Mask component = (p.below[i] | p.above[i] | bit(i)) & subset;
            for (Mask scan = component; scan; scan &= scan - 1) {
                int j = first(scan);
                if (((p.below[j] | p.above[j] | bit(j)) & subset) != component) {
                    disjoint_chains = false;
                    break;
                }
            }
            chains[size_of(component)]++;
            remaining &= ~component;
        }
        if (disjoint_chains && (chains[1] == 4 || chains[2] == 3 ||
                               (chains[1] == 1 && chains[3] == 2)))
            return false;
    }
    return true;
}

bool dynkin_forest(const Poset& p, Mask vertices) {
    Rows adjacent{};
    for (Mask scan = vertices; scan; scan &= scan - 1) {
        int i = first(scan);
        adjacent[i] = minimal(p.below, p.above[i] & vertices) |
                      minimal(p.above, p.below[i] & vertices);
    }
    for (Mask remaining = vertices; remaining;) {
        Mask component = bit(first(remaining));
        while (true) {
            Mask larger = component | union_of_rows(adjacent, component);
            if (larger == component)
                break;
            component = larger;
        }
        remaining &= ~component;
        int total_degrees = 0;
        int branch = -1;
        for (Mask scan = component; scan; scan &= scan - 1) {
            int i = first(scan);
            int degree = size_of(adjacent[i]);
            total_degrees += degree;
            if (degree > 2) {
                if (degree != 3 || branch >= 0)
                    return false;
                branch = i;
            }
        }
        if (total_degrees != 2 * (size_of(component) - 1))
            return false;
        if (branch < 0)
            continue;
        std::vector<int> arms;
        for (Mask neighbors = adjacent[branch]; neighbors; neighbors &= neighbors - 1) {
            int previous = branch, current = first(neighbors), length = 1;
            while (Mask next = adjacent[current] & ~bit(previous)) {
                previous = current;
                current = first(next);
                ++length;
            }
            arms.push_back(length);
        }
        std::sort(arms.begin(), arms.end());
        if (!(arms[0] == 1 && (arms[1] == 1 || (arms[1] == 2 && arms[2] <= 4))))
            return false;
    }
    return true;
}

bool has_two_orders(const Poset& p, Mask used, const std::vector<int>& second) {
    if (size_of(used) == p.size)
        return true;
    for (Mask scan = initial(p.size) & ~used; scan; scan &= scan - 1) {
        int i = first(scan);
        if (p.below[i] & ~used)
            continue;
        int cut = size_of(p.below[i]);
        bool prefix = std::all_of(second.begin(), second.begin() + cut,
                                  [&](int j) { return bool(p.below[i] & bit(j)); });
        if (!prefix)
            continue;
        std::vector<int> extended(second);
        extended.insert(extended.begin() + cut, i);
        if (has_two_orders(p, used | bit(i), extended))
            return true;
    }
    return false;
}

Poset small_grid() {
    Poset grid;
    grid.size = 30;
    for (int x = 0; x < grid.size; x++) {
        for (int y = 0; y < grid.size; y++) {
            if (x != y && x / 15 <= y / 15 && x / 5 % 3 <= y / 5 % 3 && x % 5 <= y % 5) {
                grid.below[y] |= bit(x);
                grid.above[x] |= bit(y);
            }
        }
    }
    return grid;
}

bool embeds_in_grid(const Poset& p, const Poset& grid, Mask remaining, const Rows& choices) {
    if (!remaining)
        return true;
    int x = first(remaining);
    for (Mask scan = remaining; scan; scan &= scan - 1) {
        int j = first(scan);
        if (size_of(choices[j]) < size_of(choices[x]))
            x = j;
    }
    remaining &= ~bit(x);
    for (Mask candidates = choices[x]; candidates; candidates &= candidates - 1) {
        int y = first(candidates);
        Rows next(choices);
        bool feasible = true;
        for (Mask scan = remaining; scan; scan &= scan - 1) {
            int j = first(scan);
            if (p.below[x] & bit(j))
                next[j] &= grid.below[y];
            else if (p.above[x] & bit(j))
                next[j] &= grid.above[y];
            else
                next[j] &= ~(grid.below[y] | grid.above[y] | bit(y));
            if (!next[j]) {
                feasible = false;
                break;
            }
        }
        if (feasible && embeds_in_grid(p, grid, remaining, next))
            return true;
    }
    return false;
}

std::string classify(const Poset& p) {
    Mask all = initial(p.size);
    Mask reached = 1;
    while (true) {
        Mask next = reached | union_of_rows(p.above, reached) | union_of_rows(p.below, reached);
        if (next == reached)
            break;
        reached = next;
    }
    if (reached != all)
        return "disconnected";
    for (int i = 0; i < p.size; i++) {
        bool upper_fork = has_common_upper(p.below, p.above, i);
        bool lower_fork = has_common_upper(p.above, p.below, i);
        if (!upper_fork && !lower_fork)
            return "projective_reinsertion";
        if (!upper_fork || !lower_fork) {
            for (int j = 0; j < i; j++) {
                if (p.below[j] == p.below[i] && p.above[j] == p.above[i])
                    return "twins";
            }
        }
    }
    Mask minima = minimal(p.below, all), maxima = minimal(p.above, all);
    Mask from_bottom = all & ~minima, from_top = all & ~maxima;
    from_bottom &= ~minimal(p.below, from_bottom);
    from_top &= ~minimal(p.above, from_top);
    if (finite_subspace_type(p, from_bottom) || finite_subspace_type(p, from_top))
        return "finite_subspace_after_two_layers";
    if (dynkin_forest(p, from_bottom) || dynkin_forest(p, from_top))
        return "dynkin_after_two_layers";
    Mask middle = all & ~minima & ~maxima;
    if (dynkin_forest(p, middle))
        return "dynkin_middle";
    // In this case every source radical in the middle is an upset
    // subrepresentation of the thin constant regular module on the cycle.
    // Height one rules out any two distinct directed paths with the same ends.
    if (middle) {
        bool cycle = true;
        for (Mask scan = middle; scan; scan &= scan - 1) {
            int i = first(scan);
            Mask lower = p.below[i] & middle, upper = p.above[i] & middle;
            if ((lower && upper) || size_of(lower | upper) != 2) {
                cycle = false;
                break;
            }
        }
        if (cycle)
            return "euclidean_cycle_middle";
    }
    if (size_of(minima) == 1 && size_of(maxima) == 1) {
        Mask inner = all & ~minima & ~maxima;
        Mask atoms = minimal(p.below, inner), coatoms = minimal(p.above, inner);
        if (finite_subspace_type(p, inner & ~atoms) || finite_subspace_type(p, inner & ~coatoms))
            return "bounded_subspace";
        if ((atoms | coatoms) == inner &&
            std::min(size_of(atoms & ~coatoms), size_of(coatoms & ~atoms)) <= 4) {
            // Assign any isolated interior points to the larger antichain.
            // A standard example contributes 39 intervals on ten vertices.
            if (p.intervals < 39 || (p.size > 10 && p.intervals <= 40))
                return "four_coatoms";
            if (p.size == 10) {
                bool standard = size_of(atoms) == 4 && size_of(coatoms) == 4 && !(atoms & coatoms);
                Mask seen = 0;
                for (Mask scan = atoms; standard && scan; scan &= scan - 1) {
                    Mask missing = coatoms & ~p.above[first(scan)];
                    standard = size_of(missing) == 1 && !(seen & missing);
                    seen |= missing;
                }
                return standard ? "standard_example" : "four_coatoms";
            }
        }
    }
    if (has_two_orders(p, 0, {}))
        return "two_linear_orders";
    static const Poset grid = small_grid();
    Rows choices;
    choices.fill(initial(grid.size));
    if (embeds_in_grid(p, grid, all, choices))
        return "two_by_three_by_five";
    return "unclassified";
}

std::string digraph6(const Poset& p);

void enumerate(const Poset& p, int core_size, int target, int budget, bool require_fork,
               Counts& counts, std::ostream* residual) {
    int future = target - p.size;
    int free_pairs = budget - p.intervals - future;
    // In a minimum counterexample every point has comparability degree at least three.
    // All corrections to deficiencies of old points use old-new pairs.
    int deficit = 0;
    for (int i = 0; i < p.size; i++) {
        int below = size_of(p.below[i]), above = size_of(p.above[i]);
        int required = 3;
        if (require_fork) {
            // A point that can never be reinserted must have two covers on
            // one side with a common bound. All predecessors of an appended
            // point have already been placed.
            if (below && above)
                required = 4;
            if (i >= core_size && !has_common_upper(p.above, p.below, i)) {
                if (above + future < 3)
                    return;
                required = std::max(required, below + 3);
            }
        }
        deficit += std::max(0, required - below - above);
    }
    if (free_pairs < std::max(deficit, (3 * future + deficit + 1) / 2))
        return;
    if (p.size == target) {
        auto label = classify(p);
        counts[label]++;
        if (label == "unclassified") {
            counts["unclassified_at_" + std::to_string(p.intervals)]++;
            if (residual) {
                *residual << digraph6(p) << '\n';
            } else if (counts[label] == 1) {
                std::cerr << "First undecided order, predecessor masks";
                for (int j = 0; j < p.size; j++)
                    std::cerr << ' ' << p.below[j];
                std::cerr << '\n';
            }
        }
        return;
    }
    std::vector<Mask> filters;
    for (Mask above = 0; above < bit(core_size); above++) {
        if (!(union_of_rows(p.above, above) & ~above))
            filters.push_back(above);
    }
    for (Mask below = 0; below < bit(p.size); below++) {
        if (size_of(below) > free_pairs || (union_of_rows(p.below, below) & ~below))
            continue;
        for (Mask above : filters) {
            int new_pairs = size_of(above) + size_of(below);
            if (new_pairs > free_pairs)
                continue;
            bool allowed = true;
            for (Mask scan = above; scan; scan &= scan - 1) {
                if (below & ~p.below[first(scan)]) {
                    allowed = false;
                    break;
                }
            }
            if (!allowed)
                continue;
            Poset next(p);
            int v = p.size;
            next.size++;
            next.intervals += new_pairs + 1;
            next.below[v] = below;
            next.above[v] = above;
            for (Mask scan = below; scan; scan &= scan - 1)
                next.above[first(scan)] |= bit(v);
            for (Mask scan = above; scan; scan &= scan - 1)
                next.below[first(scan)] |= bit(v);
            enumerate(next, core_size, target, budget, require_fork, counts, residual);
        }
    }
}

// The optional input stream contains one strict order or Hasse diagram per line
// in nauty digraph6 format. Emit the full strict relations of the residual orders.
Poset read_digraph6(const std::string& line) {
    Poset p;
    p.size = line.at(1) - 63;
    if (p.size < 1 || p.size > 15 ||
        line.size() != 2 + static_cast<size_t>((p.size * p.size + 5) / 6))
        throw std::invalid_argument("expected a small digraph6 order");
    for (int i = 0; i < p.size; i++) {
        for (int j = 0; j < p.size; j++) {
            int k = i * p.size + j;
            if ((line[2 + k / 6] - 63) & (1 << (5 - k % 6)))
                p.above[i] |= bit(j);
        }
    }
    for (int j = 0; j < p.size; j++) {
        for (int i = 0; i < p.size; i++) {
            if (p.above[i] & bit(j))
                p.above[i] |= p.above[j];
        }
    }
    p.intervals = p.size;
    for (int i = 0; i < p.size; i++) {
        if (p.above[i] & bit(i))
            throw std::invalid_argument("strict order contains a cycle");
        for (Mask scan = p.above[i]; scan; scan &= scan - 1) {
            p.below[first(scan)] |= bit(i);
            p.intervals++;
        }
    }
    return p;
}

std::string digraph6(const Poset& p) {
    std::string code = "&";
    code += static_cast<char>(63 + p.size);
    int value = 0, occupied = 0;
    for (int i = 0; i < p.size; i++) {
        for (int j = 0; j < p.size; j++) {
            value = 2 * value + bool(p.above[i] & bit(j));
            if (++occupied == 6) {
                code += static_cast<char>(63 + value);
                value = occupied = 0;
            }
        }
    }
    if (occupied)
        code += static_cast<char>(63 + (value << (6 - occupied)));
    return code;
}

bool nonchordal_interval(const Poset& p) {
    for (int x = 0; x < p.size; x++) {
        for (Mask ends = p.above[x]; ends; ends &= ends - 1) {
            Mask vertices = p.above[x] & p.below[first(ends)];
            while (size_of(vertices) >= 4) {
                int removable = -1;
                for (Mask scan = vertices; scan; scan &= scan - 1) {
                    int i = first(scan);
                    Mask adjacent = vertices & (p.above[i] | p.below[i]);
                    bool clique = true;
                    for (Mask neighbors = adjacent; neighbors; neighbors &= neighbors - 1) {
                        int j = first(neighbors);
                        if (adjacent & ~(p.above[j] | p.below[j] | bit(j))) {
                            clique = false;
                            break;
                        }
                    }
                    if (clique) {
                        removable = i;
                        break;
                    }
                }
                if (removable < 0)
                    return true;
                vertices &= ~bit(removable);
            }
        }
    }
    return false;
}

int scan_orders(const std::string& output) {
    std::ofstream residual(output);
    if (!residual)
        return 2;
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    Counts counts;
    std::string line;
    while (std::getline(std::cin, line)) {
        if (line.empty() || line[0] != '&')
            continue;
        Poset p = read_digraph6(line);
        bool small_degree = false;
        for (int i = 0; i < p.size; i++) {
            if (size_of(p.above[i] | p.below[i]) < 3) {
                small_degree = true;
                break;
            }
        }
        std::string label;
        if (small_degree)
            label = "degree";
        else if (!nonchordal_interval(p))
            label = "chordal_intervals";
        else
            label = classify(p);
        counts[label]++;
        if (label == "unclassified" || label == "standard_example")
            residual << digraph6(p) << '\n';
    }
    std::uint64_t total = 0;
    for (const auto& [label, count] : counts) {
        std::cout << label << ' ' << count << '\n';
        total += count;
    }
    std::cout << "total " << total << '\n';
    return residual ? 0 : 2;
}

int main(int argc, char** argv) {
    if (argc == 3 && std::string(argv[1]) == "--scan")
        return scan_orders(argv[2]);
    bool require_fork = argc >= 5 && std::string(argv[4]) == "--require-fork";
    bool emit = argc == 6 && require_fork;
    if (argc != 4 && !(argc == 5 && require_fork) && !emit) {
        std::cerr << "Usage: posets NUMBER_OF_POINTS INTERVAL_BUDGET CROWN_HALF_SIZE [--require-fork [RESIDUAL_DIGRAPH6]]\n";
        return 2;
    }
    int target = std::atoi(argv[1]), budget = std::atoi(argv[2]), half = std::atoi(argv[3]);
    Poset crown;
    crown.size = 2 * half + 2;
    crown.intervals = 8 * half + 3;
    if (half < 2 || target < crown.size || target > 17 || budget < crown.intervals)
        return 2;
    for (int j = 0; j < half; j++) {
        crown.below[1 + j] = 1;
        crown.below[1 + half + j] = 1 | bit(1 + j) | bit(1 + (j + 1) % half);
    }
    crown.below[crown.size - 1] = initial(crown.size - 1);
    for (int i = 0; i < crown.size; i++) {
        for (Mask scan = crown.below[i]; scan; scan &= scan - 1)
            crown.above[first(scan)] |= bit(i);
    }
    Counts counts;
    std::ofstream residual;
    if (emit) {
        residual.open(argv[5]);
        if (!residual) {
            std::cerr << "Cannot write " << argv[5] << '\n';
            return 2;
        }
    }
    enumerate(crown, crown.size, target, budget, require_fork, counts, emit ? &residual : nullptr);
    std::cout << "{\"points\":" << target << ",\"interval_budget\":" << budget
              << ",\"crown_half_size\":" << half << ",\"counters\":{";
    bool written = false;
    for (const auto& [label, value] : counts) {
        if (written)
            std::cout << ',';
        std::cout << '"' << label << "\":" << value;
        written = true;
    }
    std::cout << "}}\n";
}
