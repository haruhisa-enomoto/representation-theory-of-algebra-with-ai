#include <bits/stdc++.h>
using namespace std;
using Mask = uint32_t;
constexpr int vertex_count = 32;
Mask upper_cones[vertex_count], lower_cones[vertex_count],
    neighbors[vertex_count];
struct EulerLookup {
  int8_t byte_sums[4][256];
  int get(Mask m) const {
    return byte_sums[0][m & 255] + byte_sums[1][(m >> 8) & 255] +
           byte_sums[2][(m >> 16) & 255] + byte_sums[3][m >> 24];
  }
};
int main(int argc, char **argv) {
  if (argc != 3)
    return 2;
  vector<Mask> supports;
  Mask k;
  ifstream fi(argv[1]);
  while (fi >> k)
    supports.push_back(k);
  if (!fi.eof() || supports.empty())
    return 2;
  int support_count = supports.size();
  vector<EulerLookup> euler(support_count);
  for (int i = 0; i < vertex_count; i++)
    for (int j = 0; j < vertex_count; j++) {
      if ((i & j) == i) {
        upper_cones[i] |= Mask(1) << j;
        lower_cones[j] |= Mask(1) << i;
      }
      if (__builtin_popcount(i ^ j) == 1)
        neighbors[i] |= Mask(1) << j;
    }
  for (int i = 0; i < support_count; i++) {
    int c[vertex_count] = {};
    for (Mask m = supports[i]; m; m &= m - 1) {
      int z = __builtin_ctz(m);
      for (Mask t = upper_cones[z]; t; t &= t - 1) {
        int x = __builtin_ctz(t);
        c[x] += (__builtin_popcount(x ^ z) % 2 ? -1 : 1);
      }
    }
    for (int h = 0; h < 4; h++)
      for (int b = 1; b < 256; b++) {
        int total =
            euler[i].byte_sums[h][b & (b - 1)] + c[h * 8 + __builtin_ctz(b)];
        if (total < INT8_MIN || total > INT8_MAX)
          return 3;
        euler[i].byte_sums[h][b] = total;
      }
  }
  // For any convex A,B, a component of their intersection gives one scalar hom
  // iff there is no lower A-only nor upper B-only relation into that component.
  unordered_map<Mask, vector<Mask>> component_cache;
  auto parts = [&](Mask m) -> const vector<Mask> & {
    auto it = component_cache.find(m);
    if (it != component_cache.end())
      return it->second;
    auto &v = component_cache[m];
    while (m) {
      Mask todo = m & -m, C = 0;
      while (todo) {
        int z = __builtin_ctz(todo);
        Mask b = Mask(1) << z;
        todo ^= b;
        C |= b;
        m &= ~b;
        todo |= neighbors[z] & m;
      }
      v.push_back(C);
    }
    return v;
  };
  auto closure = [&](Mask m, const Mask(*dirs)) {
    Mask r = 0;
    for (; m; m &= m - 1)
      r |= dirs[__builtin_ctz(m)];
    return r;
  };
  auto hom = [&](Mask a, Mask b, const vector<Mask> &cs) {
    Mask bad = closure(a & ~b, upper_cones) | closure(b & ~a, lower_cones);
    int h = 0;
    for (auto c : cs)
      if (!(bad & c))
        h++;
    return h;
  };
  vector<uint8_t> matrix(size_t(support_count) * support_count, 0);
  vector<int> eligible;
  long long edges = 0, both_homs = 0;
  for (int i = 0; i < support_count; i++)
    if (euler[i].get(supports[i]) == 1) {
      eligible.push_back(i);
      matrix[size_t(i) * support_count + i] = 3;
    }
  for (int id = 0; id < (int)eligible.size(); id++)
    for (int jd = id + 1; jd < (int)eligible.size(); jd++) {
      int i = eligible[id], j = eligible[jd];
      Mask a = supports[i], b = supports[j];
      int forward_euler = euler[i].get(b), reverse_euler = euler[j].get(a);
      if (forward_euler < 0 || reverse_euler < 0)
        continue;
      const auto &cs = parts(a & b);
      int h = hom(a, b, cs), r = hom(b, a, cs);
      if (forward_euler != h || reverse_euler != r)
        continue;
      matrix[size_t(i) * support_count + j] = 1 + (h > 0) * 2;
      matrix[size_t(j) * support_count + i] = 1 + (r > 0) * 2;
      edges++;
      if (h && r)
        both_homs++;
    }
  cout << "types " << support_count << " self Euler1 " << eligible.size()
       << " possible compatible edges " << edges << " bidirectional "
       << both_homs << endl;
  ofstream fo(argv[2], ios::binary);
  fo.write(reinterpret_cast<char *>(matrix.data()), matrix.size());
  return fo ? 0 : 2;
}
