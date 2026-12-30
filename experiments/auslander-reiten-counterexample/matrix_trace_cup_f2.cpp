// Parity ranks of subset incidence matrices for the 2 by 2 by 3 tensor.
// Compile with a C++20 compiler and pkg-config --cflags --libs m4ri.
#include <m4ri/m4ri.h>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>

using Mask = unsigned;

// A triangle uses one entry of each of A (2x2), B (2x3) and C (3x2).
std::vector<Mask> triangles() {
    std::vector<Mask> result;
    for (int i = 0; i < 2; ++i)
        for (int j = 0; j < 2; ++j)
            for (int l = 0; l < 3; ++l)
                result.push_back((1u << (2*i+j)) |
                                 (1u << (4+3*j+l)) |
                                 (1u << (10+2*l+i)));
    return result;
}

// Each chosen triangle contributes two edges to the graph in the
// insertion formula. Tree means connected with 2*count+1 vertices.
std::set<Mask> support(const std::vector<Mask>& t) {
    std::set<Mask> odd;
    for (Mask f = 1; f < (1u << t.size()); ++f) {
        Mask vertices = t[std::countr_zero(f)], unseen = f & (f-1);
        while (unseen) {
            Mask next = 0;
            for (Mask g = unseen; g; g &= g-1) {
                if ((t[std::countr_zero(g)] & vertices) != 0) {
                    next = g & -g;
                    break;
                }
            }
            if (next == 0) break;
            unseen ^= next;
            vertices |= t[std::countr_zero(next)];
        }
        if (unseen == 0 && std::popcount(vertices) == 2*std::popcount(f)+1) {
            if (odd.erase(vertices) == 0) odd.insert(vertices);
        }
    }
    return odd;
}

// At a fixed parity of the size, deleting the lowest bit bijects
// all subsets with 15-bit strings. The output has opposite parity.
int incidence_rank(const std::set<Mask>& odd, int cutoff, int parity) {
    auto m = mzd_init(1 << 15, 1 << 15);
    for (Mask w : odd) {
        if (std::popcount(w) > cutoff) continue;
        const Mask complement = 65535u ^ w;
        for (Mask j = complement; ; j = (j-1) & complement) {
            if (std::popcount(j) % 2 == parity)
                mzd_write_bit(m, j >> 1, (j|w) >> 1, 1);
            if (j == 0) break;
        }
    }
    int rank = mzd_echelonize(m, 0);
    mzd_free(m);
    return rank;
}

int main(int argc, char** argv) {
    bool support_only = argc == 2 && std::string(argv[1]) == "--support-only";
    if (argc != 1 && !support_only) return EXIT_FAILURE;
    const auto odd = support(triangles());
    for (Mask w : odd) std::cout << w << ' ';
    std::cout << std::endl;
    if (!support_only)
        for (int cutoff : {3, 5, 15}) {
            int even = incidence_rank(odd, cutoff, 0);
            int odd_rank = incidence_rank(odd, cutoff, 1);
            std::cout << cutoff << ' ' << even << ' ' << odd_rank << std::endl;
        }
}
