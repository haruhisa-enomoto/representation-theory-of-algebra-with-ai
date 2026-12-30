#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <vector>

using Mask = std::uint32_t;
using Matrix = std::array<std::array<std::int64_t, 5>, 5>;
using Permutation = std::array<int, 5>;
constexpr Mask bit(int i, int j) {
    return Mask(1) << (5 * i + j);
}
int weight(Mask m) {
    return __builtin_popcount(m);
}
const Matrix inverse = {{{-1, 1, 1, 1, 1},
                         {1, 0, -1, -1, -1},
                         {1, -1, 0, -1, -1},
                         {1, -1, -1, 0, -1},
                         {1, -1, -1, -1, 0}}};
const Mask diagonal = bit(0, 0) | bit(1, 1) | bit(2, 2) | bit(3, 3) | bit(4, 4);
const Mask center_arms = 30 | bit(1, 0) | bit(2, 0) | bit(3, 0) | bit(4, 0);
const Mask all = (Mask(1) << 25) - 1;

Matrix euler(Mask k) {
    Matrix n{};
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            if (k & bit(i, j)) {
                for (int h = 0; h < 5; h++) {
                    n[i][h] += inverse[j][h];
                }
            }
        }
    }
    return n;
}
Matrix multiply(const Matrix &a, const Matrix &b) {
    Matrix c{};
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            if (a[i][j]) {
                for (int h = 0; h < 5; h++) {
                    c[i][h] += a[i][j] * b[j][h];
                }
            }
        }
    }
    return c;
}
bool zero(const Matrix &a) {
    for (const auto &row : a) {
        for (auto v : row) {
            if (v) {
                return false;
            }
        }
    }
    return true;
}
bool nilpotent(const Matrix &n) {
    std::int64_t tr2 = 0;
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            tr2 += n[i][j] * n[j][i];
        }
    }
    if (tr2) {
        return false;
    }
    auto n2 = multiply(n, n);
    auto n4 = multiply(n2, n2);
    return zero(multiply(n4, n));
}
bool short_words_die(const std::vector<Matrix> &gs, const Matrix &p, int len) {
    if (zero(p)) {
        return true;
    }
    if (len == 5) {
        return false;
    }
    for (const auto &g : gs) {
        if (!short_words_die(gs, multiply(g, p), len + 1)) {
            return false;
        }
    }
    return true;
}
bool jointly_nilpotent(const std::vector<Mask> &parts) {
    if (parts.size() <= 1) {
        return true; // total K already tested
    }
    std::vector<Matrix> gs;
    for (auto p : parts) {
        auto g = euler(p);
        if (!nilpotent(g)) {
            return false;
        }
        gs.push_back(g);
    }
    for (const auto &g : gs) {
        if (!short_words_die(gs, g, 1)) {
            return false;
        }
    }
    return true;
}
Mask transpose(Mask m) {
    Mask r = 0;
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            if (m & bit(i, j)) {
                r |= bit(j, i);
            }
        }
    }
    return r;
}
Mask rename(Mask m, const Permutation &p) {
    Mask r = 0;
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            if (m & bit(i, j)) {
                r |= bit(p[i], p[j]);
            }
        }
    }
    return r;
}
std::set<Mask> orbit(Mask m) {
    std::set<Mask> result;
    Permutation p = {0, 1, 2, 3, 4};
    do {
        auto k = rename(m, p);
        result.insert(k);
        result.insert(transpose(k));
    } while (std::next_permutation(p.begin() + 1, p.end()));
    return result;
}
Mask closure(Mask m) {
    for (int h = 0; h < 5; h++) {
        for (int i = 0; i < 5; i++) {
            if (m & bit(i, h)) {
                m |= ((m >> (5 * h)) & 31) << (5 * i);
            }
        }
    }
    return m;
}
bool cyclic(Mask m) {
    return closure(m) & diagonal;
}

// Directions a->b are directions of actions on the respective thin coefficient.
struct Conditions {
    Mask k, d, u = 0, w = 0;
    explicit Conditions(Mask m) : k(m), d(m | center_arms | diagonal) {
        auto tr = transpose(k);
        for (int a = 0; a < 5; a++) {
            for (int b = 0; b < 5; b++) {
                if (a != b) {
                    int ra = (k >> (5 * a)) & 31, rb = (k >> (5 * b)) & 31;
                    int ca = (tr >> (5 * a)) & 31, cb = (tr >> (5 * b)) & 31;
                    if (ra && !(ra & ~rb) && (d & bit(b, a))) {
                        u |= bit(a, b);
                    }
                    if (ca && !(ca & ~cb) && (d & bit(a, b))) {
                        w |= bit(a, b);
                    }
                }
            }
        }
    }
    // One column represents a choice of d in D_ij with the opposite cell K_ji.
    // Any commutator column is supported on the displayed endpoints. Matching
    // in this relaxed incidence matrix is an upper bound on the actual rank.
    bool diagonal_covered(Mask left, Mask right) const {
        std::array<bool, 32> covered{};
        covered[0] = true;
        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) {
                if (i != j && (k & bit(j, i)) && (d & bit(i, j))) {
                    int endpoints = 0;
                    if (left & bit(j, i)) {
                        endpoints |= 1 << i;
                    }
                    if (right & bit(i, j)) {
                        endpoints |= 1 << j;
                    }
                    if (!endpoints) {
                        continue;
                    }
                    int dimension = ((i == 0 || j == 0) ? 1 : 0) + bool(k & bit(i, j));
                    for (int copy = 0; copy < dimension; copy++) {
                        for (int s = 31; s >= 0; s--) {
                            if (covered[s]) {
                                for (int v = endpoints & ~s; v; v &= v - 1) {
                                    covered[s | (v & -v)] = true;
                                }
                            }
                        }
                    }
                }
            }
        }
        int goal = 0;
        for (int i = 0; i < 5; i++) {
            if (k & bit(i, i)) {
                goal |= 1 << i;
            }
        }
        return covered[goal];
    }
    std::vector<Mask> components(Mask left, Mask right, Mask &top) const {
        std::array<int, 25> labels{};
        for (int i = 0; i < 25; i++) {
            labels[i] = i;
        }
        auto root = [&](int a) {
            while (labels[a] != a) {
                a = labels[a];
            }
            return a;
        };
        top = k;
        for (int a = 0; a < 5; a++) {
            for (int b = 0; b < 5; b++) {
                for (int j = 0; j < 5; j++) {
                    if ((left & bit(a, b)) && (k & bit(a, j))) {
                        labels[root(5 * b + j)] = root(5 * a + j);
                        top &= ~bit(b, j);
                    }
                    if ((right & bit(a, b)) && (k & bit(j, a))) {
                        labels[root(5 * j + b)] = root(5 * j + a);
                        top &= ~bit(j, b);
                    }
                }
            }
        }
        std::array<Mask, 25> parts{};
        for (int i = 0; i < 25; i++) {
            if (k & (Mask(1) << i)) {
                parts[root(i)] |= Mask(1) << i;
            }
        }
        std::vector<Mask> result;
        for (auto p : parts) {
            if (p) {
                result.push_back(p);
            }
        }
        return result;
    }
};

// Enumerate all labelled strict partial orders of five sites; restricting a
// genuine action to sites with nonempty K rows/columns preserves transitivity.
std::vector<Mask> all_orders() {
    std::set<Mask> seen;
    Permutation p = {0, 1, 2, 3, 4};
    do {
        Mask chain = 0;
        for (int i = 0; i < 5; i++) {
            for (int j = i + 1; j < 5; j++) {
                chain |= bit(p[i], p[j]);
            }
        }
        for (Mask sub = chain;; sub = (sub - 1) & chain) {
            if (closure(sub) == sub) {
                seen.insert(sub);
            }
            if (!sub) {
                break;
            }
        }
    } while (std::next_permutation(p.begin(), p.end()));
    assert(seen.size() == 4231);
    std::vector<Mask> result(seen.begin(), seen.end());
    std::sort(result.begin(), result.end(), [](Mask a, Mask b) {
        return weight(a) != weight(b) ? weight(a) > weight(b) : a < b;
    });
    return result;
}
std::vector<Mask> maximal_orders(Mask allowed, const std::vector<Mask> &orders) {
    std::vector<Mask> out;
    for (auto o : orders) {
        if (!(o & ~allowed) &&
            std::none_of(out.begin(), out.end(), [&](Mask h) { return !(o & ~h); })) {
            out.push_back(o);
        }
    }
    return out;
}

struct Stage {
    std::int64_t raw = 0, orbits = 0;
};
int main() {
    const auto orders = all_orders();
    std::map<Mask, std::vector<Mask>> cached_orders;
    auto for_mask = [&](Mask a) -> const std::vector<Mask> & {
        if (!cached_orders.count(a)) {
            cached_orders[a] = maximal_orders(a, orders);
        }
        return cached_orders.at(a);
    };
    std::array<Stage, 7> stages{};
    std::map<Mask, int> pooled;
    for (Mask k = 0; k <= all; k++) {
        if (weight(k & center_arms) !=
            weight(k & ((all & ~(center_arms | diagonal)) | bit(0, 0)))) {
            continue;
        }
        if (!nilpotent(euler(k))) {
            continue;
        }
        if (pooled.count(k)) {
            continue;
        }
        auto images = orbit(k);
        for (auto rep : images) {
            pooled.emplace(rep, k);
        }
        int n = images.size();
        auto count = [&](int s) {
            stages[s].raw += n;
            stages[s].orbits++;
        };
        count(0);
        if (!cyclic(k & ~(center_arms | bit(0, 0)))) {
            continue;
        }
        count(1);
        Conditions c(k);
        if (!c.diagonal_covered(c.u, c.w)) {
            continue;
        }
        count(2);
        Mask top;
        auto parts = c.components(c.u, c.w, top);
        if (!jointly_nilpotent(parts)) {
            continue;
        }
        count(3);
        if (cyclic(top)) {
            continue;
        }
        count(4);
        bool passed_without_top = false, passed_with_top = false;
        Mask witness_u = 0, witness_w = 0, witness_top = 0;
        int witness_parts = 0;
        for (auto u : for_mask(c.u)) {
            for (auto w : for_mask(c.w)) {
                if (!c.diagonal_covered(u, w)) {
                    continue;
                }
                auto split = c.components(u, w, top);
                if (!jointly_nilpotent(split)) {
                    continue;
                }
                passed_without_top = true;
                if (cyclic(top)) {
                    continue;
                }
                witness_u = u;
                witness_w = w;
                witness_top = top;
                witness_parts = split.size();
                passed_with_top = true;
                break;
            }
            if (passed_with_top) {
                break;
            }
        }
        if (passed_without_top) {
            count(5);
        }
        if (passed_with_top) {
            count(6);
            std::cout << "[" << k << "," << n << "," << witness_u << "," << witness_w << ","
                      << witness_top << "," << witness_parts << "],\n";
        }
    }
    const char *names[] = {
        "pencil",           "leaf_cycle",  "projected_commutator_matching",
        "joint_nilpotence", "top_acyclic", "poset_without_top_after_relaxed_top",
        "poset_with_top"};
    std::cerr << "{\"all_masks\":33554432,\"stages\":{\n";
    for (int i = 0; i < 7; i++) {
        std::cerr << "\"" << names[i] << "\": {\"raw\":" << stages[i].raw
                  << ",\"orbits\":" << stages[i].orbits << "}" << (i < 6 ? ",\n" : "\n");
    }
    std::cerr << "}}\n";
}
