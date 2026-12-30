// List normalized triangular multiplication tables passing the necessary conditions.
// Edge and triangle bits are in lexicographic order on the six ordered vertices.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <utility>
#include <vector>

using Mask = unsigned;
using Edge = std::array<int, 2>;
using Triple = std::array<int, 3>;
using Quad = std::array<int, 4>;
constexpr int vertices = 6;
constexpr int edge_count = 15;
constexpr int triangle_count = 20;

struct Components {
    std::array<int, vertices> parent{};
    Components() { std::iota(parent.begin(), parent.end(), 0); }
    int root(int v) const {
        while (parent[v] != v) v = parent[v];
        return v;
    }
    bool join(int a, int b) {
        a = root(a);
        b = root(b);
        if (a == b) return false;
        parent[a] = b;
        return true;
    }
};

struct WeightBound {
    int diagonal;
    std::array<int, edge_count> coefficients;
};

class Census {
    std::array<Edge, edge_count> edges{};
    std::array<Triple, triangle_count> triangles{};
    std::array<Mask, triangle_count> boundaries{};
    std::array<Mask, edge_count> extendable{};
    std::array<Mask, vertices> incident_edges{}, incident_triangles{};
    int edge_index[vertices][vertices]{};
    int triangle_index[vertices][vertices][vertices]{};
    std::vector<Quad> associativity;
    std::vector<WeightBound> weights;
    std::set<std::pair<Mask, Mask>> answers;
    std::array<std::uint64_t, 7> counts{};

    static Mask bit(int i) { return 1u << i; }
    bool line(Mask edges_mask, int a, int b) const {
        return a < b && (edges_mask & bit(edge_index[a][b]));
    }
    bool face(Mask faces_mask, int a, int b, int c) const {
        return a < b && b < c && (faces_mask & bit(triangle_index[a][b][c]));
    }

    void make_weights(int i, std::array<int, vertices>& w) {
        if (i < vertices) {
            for (int v = -2; v <= 2; ++v) {
                w[i] = v;
                make_weights(i+1, w);
            }
            return;
        }
        if (*std::min_element(w.begin(), w.end()) >= 0 ||
            *std::max_element(w.begin(), w.end()) <= 0) return;
        WeightBound bound{std::inner_product(w.begin(), w.end(), w.begin(), 0), {}};
        for (int j = 0; j < edge_count; ++j) {
            const auto [a,b] = edges[j];
            if (w[a]*w[b] > 0 || (w[a] > 0 && w[b] < 0)) {
                bound.coefficients[j] = w[a]*w[b];
            }
        }
        weights.push_back(bound);
    }

    bool passes_weight_bounds(Mask present) const {
        for (const auto& w : weights) {
            int value = w.diagonal;
            for (Mask m = present; m; m &= m-1) {
                value += w.coefficients[std::countr_zero(m)];
            }
            if (value <= 0) return false;
        }
        return true;
    }

    // First simplicial Betti number over F_2 after deleting one vertex.
    int betti_after_deleting(Mask present, Mask faces, int removed) const {
        present &= ~incident_edges[removed];
        faces &= ~incident_triangles[removed];
        Components graph;
        int cycle_dimension = std::popcount(present);
        for (Mask m = present; m; m &= m-1) {
            const auto [a,b] = edges[std::countr_zero(m)];
            if (graph.join(a,b)) --cycle_dimension;
        }
        std::array<Mask, edge_count> pivots{};
        for (Mask m = faces; m; m &= m-1) {
            Mask boundary = boundaries[std::countr_zero(m)];
            while (boundary) {
                int j = std::countr_zero(boundary);
                if (pivots[j]) boundary ^= pivots[j];
                else {
                    pivots[j] = boundary;
                    --cycle_dimension;
                    break;
                }
            }
        }
        return cycle_dimension;
    }

    bool passes_deletions(Mask present, Mask faces) const {
        for (int z = 0; z < vertices; ++z) {
            if (betti_after_deleting(present, faces, z) == 0) return false;
        }
        return true;
    }

    bool is_associative(Mask faces) const {
        for (const auto [abc, acd, bcd, abd] : associativity) {
            bool left = (faces & bit(abc)) && (faces & bit(acd));
            bool right = (faces & bit(bcd)) && (faces & bit(abd));
            if (left != right) return false;
        }
        return true;
    }

    bool passes_socle_test(Mask present, Mask faces) const {
        Mask starts = 0, ends = 0;
        int lines = 0;
        for (Mask m = present; m; m &= m-1) {
            int j = std::countr_zero(m);
            if (faces & extendable[j]) continue;
            auto [a,b] = edges[j];
            starts |= bit(a);
            ends |= bit(b);
            ++lines;
        }
        return lines >= 3 && std::popcount(starts) >= 2 && std::popcount(ends) >= 2 &&
               !(starts & ends);
    }

    // The projective at p and injective at q have only scalar-or-zero entries.
    bool injective_maps_to_projective(Mask present, Mask faces, int p, int q) const {
        Components equal;
        Mask zero = 0;
        for (const auto [a,b] : edges) {
            bool in_projective = (a == p && line(present,p,b)) || face(faces,p,a,b);
            bool in_injective = (b == q && line(present,a,q)) || face(faces,a,b,q);
            if (in_projective && in_injective) equal.join(a,b);
            if (in_projective && !in_injective) zero |= bit(a);
            if (in_injective && !in_projective) zero |= bit(b);
        }
        Mask common = 0;
        for (int v = 0; v < vertices; ++v) {
            if ((v == p || line(present,p,v)) && (v == q || line(present,v,q))) {
                common |= bit(v);
            }
        }
        Mask killed_components = 0;
        for (Mask m = common & zero; m; m &= m-1) {
            killed_components |= bit(equal.root(std::countr_zero(m)));
        }
        for (Mask m = common; m; m &= m-1) {
            if (!(killed_components & bit(equal.root(std::countr_zero(m))))) return true;
        }
        return false;
    }

    bool passes_injective_projective_test(Mask present, Mask faces) const {
        for (int p = 0; p < vertices; ++p) {
            for (int q = 0; q < vertices; ++q) {
                if (injective_maps_to_projective(present, faces, p, q)) return false;
            }
        }
        return true;
    }

    std::pair<Mask, Mask> canonical(Mask present, Mask faces) const {
        std::pair<Mask, Mask> best{present, faces};
        std::array<int,vertices> permutation{};
        std::iota(permutation.begin(), permutation.end(), 0);
        do {
            bool increasing = true, decreasing = true;
            Mask new_edges = 0, new_faces = 0;
            for (Mask m = present; m; m &= m-1) {
                auto [a,b] = edges[std::countr_zero(m)];
                int x = permutation[a], y = permutation[b];
                if (x > y) increasing = false;
                else decreasing = false;
                new_edges |= bit(edge_index[std::min(x,y)][std::max(x,y)]);
            }
            if (!increasing && !decreasing) continue;
            for (Mask m = faces; m; m &= m-1) {
                auto [a,b,c] = triangles[std::countr_zero(m)];
                int x = permutation[a], y = permutation[b], z = permutation[c];
                if (!increasing) std::swap(x,z);
                new_faces |= bit(triangle_index[x][y][z]);
            }
            best = std::min(best, std::pair{new_edges, new_faces});
        } while (std::next_permutation(permutation.begin(), permutation.end()));
        return best;
    }

public:
    Census() {
        int i = 0;
        for (int a = 0; a < vertices; ++a) for (int b = a+1; b < vertices; ++b) {
            edge_index[a][b] = i;
            edges[i] = {a,b};
            incident_edges[a] |= bit(i);
            incident_edges[b] |= bit(i++);
        }
        i = 0;
        for (int a = 0; a < vertices; ++a) for (int b = a+1; b < vertices; ++b) {
            for (int c = b+1; c < vertices; ++c) {
                triangle_index[a][b][c] = i;
                triangles[i] = {a,b,c};
                int ab = edge_index[a][b], ac = edge_index[a][c], bc = edge_index[b][c];
                boundaries[i] = bit(ab) | bit(ac) | bit(bc);
                extendable[ab] |= bit(i);
                extendable[bc] |= bit(i);
                for (int v : {a,b,c}) incident_triangles[v] |= bit(i);
                ++i;
            }
        }
        for (const auto [a,b,c] : triangles) {
            for (int d = c+1; d < vertices; ++d) {
                associativity.push_back({triangle_index[a][b][c], triangle_index[a][c][d],
                                         triangle_index[b][c][d], triangle_index[a][b][d]});
            }
        }
        std::array<int,vertices> w{};
        make_weights(0, w);
    }

    void run() {
        for (Mask present = 0; present < bit(edge_count); ++present) {
            if (std::any_of(incident_edges.begin(), incident_edges.end(),
                            [present](Mask m) { return !(present & m); })) continue;
            ++counts[0];
            if (!passes_deletions(present, 0)) continue;
            ++counts[1];
            if (!passes_weight_bounds(present)) continue;
            ++counts[2];
            Mask possible = 0;
            for (int i = 0; i < triangle_count; ++i) {
                if ((present & boundaries[i]) == boundaries[i]) possible |= bit(i);
            }
            for (Mask faces = possible;; faces = (faces-1) & possible) {
                if (is_associative(faces)) {
                    ++counts[3];
                    if (passes_socle_test(present, faces)) {
                        ++counts[4];
                        if (passes_deletions(present, faces)) {
                            ++counts[5];
                            if (passes_injective_projective_test(present, faces)) {
                                ++counts[6];
                                answers.insert(canonical(present, faces));
                            }
                        }
                    }
                }
                if (faces == 0) break;
            }
        }
        std::cout << "# stage_counts";
        for (auto count : counts) std::cout << ' ' << count;
        std::cout << '\n';
        for (const auto [present,faces] : answers) std::cout << present << ' ' << faces << '\n';
    }
};

int main() {
    Census().run();
}
