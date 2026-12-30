#include <bits/stdc++.h>
using namespace std;
using Mask = uint32_t;
using Word = uint64_t;
int main(int argc, char **argv) {
  if (argc != 2)
    return 2;
  string base = argv[1];
  vector<Mask> supports;
  Mask v;
  ifstream fi(base + ".txt");
  while (fi >> v)
    supports.push_back(v);
  if (!fi.eof() || supports.empty())
    return 2;
  const int support_count = supports.size();
  vector<uint8_t> adjacency(size_t(support_count) * support_count);
  ifstream fm(base + ".bin", ios::binary);
  if (!fm.read(reinterpret_cast<char *>(adjacency.data()), adjacency.size()))
    return 2;
  vector<vector<int>> coordinate_actions;
  array<int, 5> pi{0, 1, 2, 3, 4};
  unordered_map<Mask, int> index_by_mask;
  for (int i = 0; i < support_count; i++)
    index_by_mask[supports[i]] = i;
  do {
    array<int, 32> pos;
    for (int a = 0; a < 32; a++) {
      auto &z = pos[a];
      z = 0;
      for (int k = 0; k < 5; k++)
        if (a & (1 << k))
          z |= 1 << pi[k];
    }
    vector<int> p(support_count);
    for (int i = 0; i < support_count; i++) {
      Mask o = 0;
      for (Mask b = supports[i]; b; b &= b - 1)
        o |= Mask(1) << pos[__builtin_ctz(b)];
      p[i] = index_by_mask.at(o);
    }
    coordinate_actions.push_back(move(p));
  } while (next_permutation(pi.begin(), pi.end()));
  vector<int> representative(support_count);
  for (int i = 0; i < support_count; i++) {
    representative[i] = i;
    for (auto &g : coordinate_actions)
      representative[i] = min(representative[i], g[i]);
  }
  for (int round = 0; round < 20; round++) {
    int component_count = 0, clock = 0;
    vector<int> discovery(support_count, -1), low_link(support_count),
        component_id(support_count), path;
    vector<bool> open(support_count);
    auto visit = [&](auto &&dfs, int a) -> void {
      discovery[a] = low_link[a] = ++clock;
      open[a] = true;
      path.push_back(a);
      for (int b = 0; b < support_count; b++)
        if (b != a && adjacency[size_t(a) * support_count + b] >= 2) {
          if (discovery[b] < 0) {
            dfs(dfs, b);
            low_link[a] = min(low_link[a], low_link[b]);
          } else if (open[b])
            low_link[a] = min(low_link[a], discovery[b]);
        }
      if (discovery[a] == low_link[a]) {
        for (;;) {
          int x = path.back();
          path.pop_back();
          open[x] = false;
          component_id[x] = component_count;
          if (x == a)
            break;
        }
        component_count++;
      }
    };
    for (int i = 0; i < support_count; i++)
      if (discovery[i] < 0)
        visit(visit, i);
    vector<vector<int>> classes(component_count);
    for (int i = 0; i < support_count; i++) {
      classes[component_id[i]].push_back(i);
    }
    map<int, int> size_counts;
    for (auto &x : classes)
      if (x.size() > 1)
        size_counts[x.size()]++;
    cout << "stage " << round << " SCCs " << component_count << " sizes ";
    for (auto [z, d] : size_counts)
      cout << z << ":" << d << " ";
    cout << endl;
    if (size_counts.empty())
      break;
    vector<pair<int, int>> removed_pairs;
    size_t tested = 0, kept = 0;
    for (auto &component : classes) {
      int n = component.size(), w = (n + 63) / 64;
      if (n <= 1 || none_of(component.begin(), component.end(),
                            [&](int x) { return representative[x] == x; }))
        continue;
      vector<vector<Word>> compatible(n, vector<Word>(w)), arrows = compatible;
      for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
          auto a =
              adjacency[size_t(component[i]) * support_count + component[j]];
          if (a)
            compatible[i][j / 64] |= 1ull << (j % 64);
          if (i != j && a >= 2)
            arrows[i][j / 64] |= 1ull << (j % 64);
        }
      for (int i = 0; i < n; i++) {
        if (representative[component[i]] != component[i])
          continue;
        vector<int> stabilizer;
        for (int l = 0; l < (int)coordinate_actions.size(); l++)
          if (coordinate_actions[l][component[i]] == component[i])
            stabilizer.push_back(l);
        for (int j = 0; j < n; j++)
          if ((arrows[i][j / 64] >> (j % 64)) & 1) {
            if (any_of(stabilizer.begin(), stabilizer.end(), [&](int k) {
                  return coordinate_actions[k][component[j]] < component[j];
                }))
              continue;
            tested++;
            vector<Word> common_neighbors(w), seen(w), todo(w);
            for (int z = 0; z < w; z++)
              common_neighbors[z] = compatible[i][z] & compatible[j][z];
            todo[j / 64] = seen[j / 64] = 1ull << (j % 64);
            bool returns_to_source = false;
            for (;;) {
              vector<Word> fresh(w);
              for (int z = 0; z < w; z++)
                for (auto b = todo[z]; b; b &= b - 1) {
                  int f = 64 * z + __builtin_ctzll(b);
                  for (int q = 0; q < w; q++)
                    fresh[q] |= arrows[f][q];
                }
              if (fresh[i / 64] & (1ull << (i % 64))) {
                returns_to_source = true;
                break;
              }
              bool any = false;
              for (int z = 0; z < w; z++) {
                todo[z] = fresh[z] & common_neighbors[z] & ~seen[z];
                seen[z] |= todo[z];
                any |= (bool)todo[z];
              }
              if (!any)
                break;
            }
            if (returns_to_source)
              kept++;
            else
              removed_pairs.push_back({component[i], component[j]});
          }
      }
    }
    cout << "tested ordered pair orbits " << tested << " kept " << kept << endl;
    // Every arrow outside its directed SCC is already irrelevant to a cycle.
    size_t delta = 0;
    for (int i = 0; i < support_count; i++)
      for (int j = 0; j < support_count; j++)
        if (i != j && adjacency[size_t(i) * support_count + j] >= 2 &&
            component_id[i] != component_id[j]) {
          adjacency[size_t(i) * support_count + j] = 1;
          delta++;
        }
    for (auto [i, j] : removed_pairs)
      for (auto &g : coordinate_actions) {
        auto &v = adjacency[size_t(g[i]) * support_count + g[j]];
        if (v >= 2) {
          v = 1;
          delta++;
        }
      }
    cout << "removed " << delta << endl;
    if (!delta)
      break;
  }
}
