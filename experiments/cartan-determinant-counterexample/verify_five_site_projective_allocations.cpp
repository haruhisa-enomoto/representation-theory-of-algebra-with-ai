// Enumerate the zero fourth-degree mixed-cut projectives on repaired opening 6.
// Compile with c++ -O3 -std=c++17, then run with no arguments.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <set>

using Integer = std::int64_t;
using Matrix = std::array<std::array<Integer, 5>, 5>;
using Allocation = std::array<int, 5>;
using Arms = std::array<int, 7>;
using Witness = std::pair<Allocation, Arms>;

const Matrix core = {{{14, 0, 3, 4, 0},
                      {38, 10, 37, 12, 8},
                      {16, 0, 8, 34, 9},
                      {17, 0, 11, 12, 37},
                      {45, 13, 2, 14, 16}}};
const std::array<int, 7> from = {1, 1, 4, 4, 1, 1, 1};
const std::array<int, 7> to = {0, 2, 0, 0, 0, 2, 3};
const Arms capacities = {118, 126, 126, 118, 126, 118, 178};

int ordinary(int i, int j) { return 2 + 3 * (i == j); }

Integer determinant(const Matrix &a) {
    std::array<int, 5> p = {0, 1, 2, 3, 4};
    Integer count = 0;
    do {
        int sign = 1;
        Integer term = 1;
        for (int i = 0; i < 5; ++i) {
            term *= a[i][p[i]];
            for (int j = 0; j < i; ++j)
                if (p[j] > p[i])
                    sign = -sign;
        }
        count += sign * term;
    } while (std::next_permutation(p.begin(), p.end()));
    return count;
}

Integer signed_determinant(const Allocation &q, const Arms &n) {
    Matrix a = core;
    for (int i = 0; i < 5; ++i)
        for (int j = 0; j < 5; ++j)
            a[i][j] = ordinary(i, j) - core[i][j] - (i == j ? q[i] : 0);
    for (int k = 0; k < 7; ++k) {
        int x = from[k], y = to[k];
        assert(core[y][x] == 0);
        if (k < 3)
            for (int j = 0; j < 5; ++j)
                a[x][j] -= n[k] * ordinary(y, j);
        else
            for (int i = 0; i < 5; ++i)
                a[i][y] -= n[k] * ordinary(i, x);
    }
    return determinant(a);
}

// Supply all nonnegative bounded solutions of constant+slope*n=0.
template <class Function>
void roots(Integer constant, Integer slope, int maximum, Function accept) {
    if (slope == 0) {
        if (constant == 0)
            for (int n = 0; n <= maximum; ++n)
                accept(n);
        return;
    }
    if (constant % slope)
        return;
    Integer n = -constant / slope;
    if (n >= 0 && n <= maximum)
        accept(static_cast<int>(n));
}

Integer extended(Integer a, Integer b, Integer &u, Integer &v) {
    if (b == 0) {
        u = 1;
        v = 0;
        return a;
    }
    Integer p, q;
    Integer g = extended(b, a % b, p, q);
    u = q;
    v = p - (a / b) * q;
    return g;
}

bool certified_allocation(const Allocation &q) {
    return q[2] <= 4 && q[1] + q[2] <= 20 && q[2] + q[3] <= 20;
}

void enumerate_arms(const Allocation &q, const Arms &cap, std::set<Witness> &answers) {
    auto add = [&](const Arms &n) {
        assert(signed_determinant(q, n) == -1);
        answers.insert({q, n});
    };
    auto evaluate = [&](std::initializer_list<int> present) {
        Arms n = {};
        for (int k : present)
            n[k] = 1;
        return signed_determinant(q, n);
    };
    const Integer base = evaluate({});
    std::array<Integer, 7> linear;
    std::array<std::array<Integer, 7>, 7> pair = {};
    for (int k = 0; k < 7; ++k)
        linear[k] = evaluate({k}) - base;
    for (int i = 0; i < 7; ++i)
        for (int j = i + 1; j < 7; ++j)
            pair[i][j] = evaluate({i, j}) - base - linear[i] - linear[j];

    // Left-only. The three left summands with v=1 change the same
    // column vector, so the determinant is jointly affine in e,f,g.
    for (int d = 0; d <= cap[3]; ++d) {
        Integer u = 1 + base + d * linear[3];
        Integer w = linear[6] + d * pair[3][6];
        Integer h = linear[5] + d * pair[3][5], egain = linear[4] + d * pair[3][4];
        Integer mod = std::abs(w), inv = 0, unused = 0,
                common = extended(std::abs(h), mod, inv, unused);
        if (h < 0)
            inv = -inv;
        for (int e = 0; e <= cap[4]; ++e) {
            Integer v = u + e * egain;
            if (!w) {
                roots(v, h, cap[5], [&](int f) {
                    for (int g = 0; g <= cap[6]; ++g)
                        add({0, 0, 0, d, e, f, g});
                });
                continue;
            }
            if (v % common)
                continue;
            Integer period = mod / common;
            Integer f = ((-v / common) % period) * (inv % period) % period;
            if (f < 0)
                f += period;
            for (; f <= cap[5]; f += period) {
                Integer g = -(v + h * f) / w;
                if (g >= 0 && g <= cap[6])
                    add({0, 0, 0, d, e, (int)f, (int)g});
            }
        }
    }

    // Right-only or right source 1 and left simple target 3.
    // The two right summands starting at 1 change the same row.
    for (int a = 0; a <= cap[0]; ++a)
        for (int b = 0; b <= cap[1]; ++b) {
            Integer u = 1 + base + a * linear[0] + b * linear[1];
            Integer wc = linear[2] + a * pair[0][2] + b * pair[1][2];
            Integer wg = linear[6] + a * pair[0][6] + b * pair[1][6];
            roots(u, wc, cap[2], [&](int c) { add({a, b, c, 0, 0, 0, 0}); });
            roots(u, wg, cap[6], [&](int g) { add({a, b, 0, 0, 0, 0, g}); });
        }

    // Right source 4 with left simple target 2.
    for (int c = 0; c <= cap[2]; ++c) {
        Integer u = 1 + base + c * linear[2], wf = linear[5] + c * pair[2][5];
        roots(u, wf, cap[5], [&](int f) { add({0, 0, c, 0, 0, f, 0}); });
    }
}

std::set<Witness> census(const Arms &cap) {
    std::set<Witness> answers;
    int allocations = 0;
    int certified = 0;
    for (int q0 = 0; q0 <= 24; ++q0)
        for (int q1 = 0; q1 <= 24 - q0; ++q1)
            for (int q2 = 0; q2 <= 24 - q0 - q1; ++q2)
                for (int q3 = 0; q3 <= 24 - q0 - q1 - q2; ++q3) {
                    Allocation q = {q0, q1, q2, q3, 24 - q0 - q1 - q2 - q3};
                    ++allocations;
                    certified += certified_allocation(q);
                    enumerate_arms(q, cap, answers);
                }
    assert(allocations == 20475 && certified == 11420);
    return answers;
}

int main() {
    const auto witnesses = census(capacities);
    int minimum = std::numeric_limits<int>::max();
    int feasible_count = 0;
    int feasible_minimum = minimum;
    for (const auto &[q, arms] : witnesses) {
        minimum = std::min(minimum, arms[6]);
        if (certified_allocation(q)) {
            ++feasible_count;
            feasible_minimum = std::min(feasible_minimum, arms[6]);
        }
    }
    assert(witnesses.size() == 1584 && minimum == 15);
    assert(feasible_count == 310 && feasible_minimum == 33);
    std::cout << "{\n"
              << "  \"all_allocations\": 20475,\n"
              << "  \"signed_units\": " << witnesses.size() << ",\n"
              << "  \"minimum_L13\": " << minimum << ",\n"
              << "  \"certified_allocations\": 11420,\n"
              << "  \"certified_signed_units\": " << feasible_count << ",\n"
              << "  \"certified_minimum_L13\": " << feasible_minimum << "\n}\n";
}
