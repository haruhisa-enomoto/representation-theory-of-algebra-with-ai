// Finite enumeration for the three-middle-level theorem.
// Each outer vertex is encoded by its three-bit set of middle neighbours.
// A product table lists the chosen middle (1,2,3) or zero at each reachable
// outer pair.
#include <algorithm>
#include <array>
#include <iostream>
#include <string>
#include <utility>
#include <vector>
using namespace std;
// ADE recognition on a finite simple graph.
struct Graph {
  int n;
  int a[20] = {};
  Graph(int n) : n(n) {}
  void edge(int x, int y) {
    a[x] |= 1 << y;
    a[y] |= 1 << x;
  }
  bool dynkin() {
    int seen = 0;
    for (int i = 0; i < n; ++i)
      if (!(seen >> i & 1)) {
        int comp = 1 << i, fr = comp, E = 0, fork = -1;
        while (fr) {
          int v = __builtin_ctz(fr);
          fr ^= 1 << v;
          int d = __builtin_popcount(a[v]);
          E += d;
          if (d > 3 || (d == 3 && fork >= 0))
            return false;
          if (d == 3)
            fork = v;
          int nx = a[v] & ~comp;
          fr |= nx;
          comp |= nx;
        }
        seen |= comp;
        if (E != 2 * (__builtin_popcount(comp) - 1))
          return false;
        if (fork >= 0) {
          vector<int> arms;
          int f = a[fork];
          while (f) {
            int v = __builtin_ctz(f);
            f ^= 1 << v;
            int p = fork, t = 1;
            while (a[v] & ~(1 << p)) {
              int w = __builtin_ctz(a[v] & ~(1 << p));
              p = v;
              v = w;
              t++;
            }
            arms.push_back(t + 1);
          }
          sort(arms.begin(), arms.end());
          if (arms[0] != 2 || !(arms[1] == 2 || (arms[1] == 3 && arms[2] <= 5)))
            return false;
        }
      }
    return true;
  }
};
// Each adjacent Dynkin core is a path on the three middles. Enumerate the
// pendant leaves.
vector<vector<int>> sides(int c) {
  int u = (c + 1) % 3, v = (c + 2) % 3;
  vector<vector<int>> ans;
  for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
      for (int k = 0; k < 3; k++) {
        if (i + j + k < 1)
          continue;
        vector<int> s = {1 << c | 1 << u, 1 << c | 1 << v};
        for (int a = 0; a < i; a++)
          s.push_back(1);
        for (int a = 0; a < j; a++)
          s.push_back(2);
        for (int a = 0; a < k; a++)
          s.push_back(4);
        Graph g(3 + s.size());
        for (int a = 0; a < s.size(); a++)
          for (int m = 0; m < 3; m++)
            if (s[a] >> m & 1)
              g.edge(m, 3 + a);
        if (g.dynkin())
          ans.push_back(s);
      }
  return ans;
}
// Pigeonhole, faithfulness at the middle, and the 27 signed corner subgraphs.
struct Case {
  vector<int> s, t;
  int ns, nt, n;
  vector<pair<int, int>> pairs;
  vector<int> vals;
  vector<array<int, 3>> modes;
  unsigned long long tot = 0, corner = 0, faith = 0;
  Case(vector<int> S, vector<int> T)
      : s(S), t(T), ns(s.size()), nt(t.size()), n(ns + nt + 3) {
    for (int i = 0; i < ns; i++)
      for (int j = 0; j < nt; j++)
        if (s[i] & t[j])
          pairs.push_back({i, j});
    vals.resize(pairs.size(), 0);
    for (int i = 0; i < 3; i++)
      for (int j = 0; j < 3; j++)
        for (int k = 0; k < 3; k++)
          modes.push_back({i, j, k});
  }
  void process() {
    ++tot;
    for (int m = 0; m < 3; m++) {
      int sr = 0, tr = 0;
      for (int k = 0; k < pairs.size(); k++)
        if (vals[k] == m + 1) {
          sr |= 1 << pairs[k].first;
          tr |= 1 << pairs[k].second;
        }
      bool ds = false, dt = false;
      for (int i = 0; i < ns; i++)
        if ((s[i] >> m & 1) && !(sr >> i & 1))
          ds = true;
      for (int j = 0; j < nt; j++)
        if ((t[j] >> m & 1) && !(tr >> j & 1))
          dt = true;
      if (ds && dt)
        return;
    }
    ++faith;
    for (auto a : modes) {
      Graph g(n);
      for (int k = 0; k < pairs.size(); k++)
        if (vals[k] && !a[vals[k] - 1])
          g.edge(pairs[k].first, ns + pairs[k].second);
      for (int m = 0; m < 3; m++)
        if (a[m] == 1) {
          for (int i = 0; i < ns; i++)
            if (s[i] >> m & 1)
              g.edge(i, ns + nt + m);
        } else if (a[m] == 2) {
          for (int j = 0; j < nt; j++)
            if (t[j] >> m & 1)
              g.edge(ns + j, ns + nt + m);
        }
      if (!g.dynkin())
        return;
    }
    ++corner;
    for (int x : s)
      cout << x;
    cout << " ";
    for (int x : t)
      cout << x;
    cout << " ";
    for (int x : vals)
      cout << x;
    cout << "\n";
  }
  void run(int k) {
    if (k == pairs.size()) {
      process();
      return;
    }
    auto [i, j] = pairs[k];
    for (int v = 0; v <= 3; v++)
      if (!v || (s[i] & t[j]) >> (v - 1) & 1) {
        vals[k] = v;
        run(k + 1);
      }
  }
};
// Relation-free arrow quotients, thin injective-projective intersections and
// string type.
struct Filter : Case {
  Filter(vector<int> s, vector<int> t) : Case(s, t) {}
  vector<array<int, 3>> edge, cells;
  array<int, 4> witness{};

  void prepare(string st) {
    for (int k = 0; k < st.size(); k++)
      vals[k] = st[k] - '0';
    for (int i = 0; i < ns; i++)
      for (int m = 0; m < 3; m++)
        if (s[i] >> m & 1)
          edge.push_back({i, ns + nt + m, m});
    for (int j = 0; j < nt; j++)
      for (int m = 0; m < 3; m++)
        if (t[j] >> m & 1)
          edge.push_back({ns + nt + m, ns + j, m});
    for (int k = 0; k < pairs.size(); k++)
      if (vals[k])
        cells.push_back(
            {pairs[k].first, ns + pairs[k].second, ns + nt + vals[k] - 1});
  }
  bool hereditary() {
    vector<vector<int>> lists(3);
    for (int m = 0; m < 3; m++) {
      vector<int> masks;
      int incident = 0;
      for (int e = 0; e < edge.size(); e++)
        if (edge[e][2] == m)
          incident |= 1 << e;
      int sub = incident;
      while (1) {
        bool ok = true;
        for (int k = 0; k < pairs.size(); k++)
          if (vals[k] != m + 1 &&
              (s[pairs[k].first] & t[pairs[k].second] & (1 << m))) {
            int i, j;
            for (int e = 0; e < edge.size(); e++)
              if (edge[e][2] == m && edge[e][0] == pairs[k].first)
                i = e;
              else if (edge[e][2] == m && edge[e][1] == ns + pairs[k].second)
                j = e;
            if ((sub >> i & 1) && (sub >> j & 1)) {
              ok = false;
              break;
            }
          }
        if (ok) {
          bool dominant = false;
          for (int b : lists[m])
            if ((b & sub) == sub)
              dominant = true;
          if (!dominant)
            lists[m].push_back(sub);
        }
        if (!sub)
          break;
        sub = (sub - 1) & incident;
      }
    }
    for (int a : lists[0])
      for (int b : lists[1])
        for (int c : lists[2]) {
          int e = a | b | c;
          Graph g(n);
          while (e) {
            int i = __builtin_ctz(e);
            e &= e - 1;
            g.edge(edge[i][0], edge[i][1]);
          }
          if (!g.dynkin())
            return false;
        }
    return true;
  }
  struct Thin {
    int sup = 0, edges = 0;
  };
  bool injproj() {
    vector<Thin> p(n), j(n);
    for (int i = 0; i < n; i++)
      p[i].sup = j[i].sup = 1 << i;
    for (int e = 0; e < edge.size(); e++) {
      auto [a, b, m] = edge[e];
      p[a].sup |= 1 << b;
      p[a].edges |= 1 << e;
      j[b].sup |= 1 << a;
      j[b].edges |= 1 << e;
    }
    for (auto [a, b, m] : cells) {
      p[a].sup |= 1 << b;
      j[b].sup |= 1 << a;
      for (int e = 0; e < edge.size(); e++) {
        if (edge[e][0] == m && edge[e][1] == b)
          p[a].edges |= 1 << e;
        if (edge[e][0] == a && edge[e][1] == m)
          j[b].edges |= 1 << e;
      }
    }
    for (int ix = 0; ix < n; ix++)
      for (int px = 0; px < n; px++) {
        auto I = j[ix];
        auto P = p[px];
        int common = I.sup & P.sup, zero = 0;
        int adj[20] = {};
        for (int e = 0; e < edge.size(); e++) {
          bool pi = P.edges >> e & 1, ii = I.edges >> e & 1;
          int a = edge[e][0], b = edge[e][1];
          if (pi && ii) {
            adj[a] |= 1 << b;
            adj[b] |= 1 << a;
          } else if (pi)
            zero |= 1 << a;
          else if (ii)
            zero |= 1 << b;
        }
        int fr = common & zero;
        while (fr) {
          int i = __builtin_ctz(fr);
          fr &= fr - 1;
          int add = adj[i] & ~zero;
          zero |= add;
          fr |= add;
        }
        if (common & ~zero) {
          witness = {I.sup, I.edges, P.sup, P.edges};
          return false;
        }
      }
    return true;
  }
  bool stringAlg() {
    vector<int> in(n), out(n), r(edge.size()), l(edge.size());
    for (auto [a, b, m] : edge) {
      if (++out[a] > 2 || ++in[b] > 2)
        return false;
    }
    for (auto [a, b, m] : cells)
      for (int e = 0; e < edge.size(); e++) {
        if (edge[e][0] == a && edge[e][1] == m && ++r[e] > 1)
          return false;
        if (edge[e][0] == m && edge[e][1] == b && ++l[e] > 1)
          return false;
      }
    return true;
  }
};
// Connected thin outer supports and all their pairwise Hom-orthogonal sublists.
struct Roots : Filter {
  using Filter::Filter;
  vector<int> roots;
  vector<array<int, 2>> masks;
  vector<vector<unsigned char>> orth;
  int da[16] = {};
  int vk[3] = {}, vc[3] = {};
  bool hom(int u, int v) {
    int w = u & v;
    if (!w)
      return false;
    for (auto [a, b, m] : cells) {
      if ((w >> b & 1) && (u >> a & 1) && !(v >> a & 1))
        return false;
      if ((w >> a & 1) && (v >> b & 1) && !(u >> b & 1))
        return false;
    }
    return true;
  }
  bool match(int u, int m, int *seen, int *owner) {
    int tg = da[u] & vc[m];
    while (tg) {
      int t = __builtin_ctz(tg);
      tg &= tg - 1;
      if (*seen >> t & 1)
        continue;
      bool allowed = false;
      for (auto [a, b, w] : cells)
        if (a == u && b == t && w == ns + nt + m)
          allowed = true;
      if (!allowed)
        continue;
      *seen |= 1 << t;
      if (owner[t] < 0 || match(owner[t], m, seen, owner)) {
        owner[t] = u;
        return true;
      }
    }
    return false;
  }
  bool build() {
    for (auto [s, t, m] : cells) {
      da[s] |= 1 << t;
      da[t] |= 1 << s;
    }
    for (int v = 1; v < (1 << (ns + nt)); v++) {
      int reach = v & -v, todo = reach;
      while (todo) {
        int x = __builtin_ctz(todo);
        todo &= todo - 1;
        int f = da[x] & v & ~reach;
        reach |= f;
        todo |= f;
      }
      if (reach != v)
        continue;
      int km = 0, cm = 0;
      for (int m = 0; m < 3; m++) {
        vk[m] = vc[m] = 0;
        for (int i = 0; i < ns; i++)
          if ((v >> i & 1) && (s[i] >> m & 1))
            vk[m] |= 1 << i;
        for (int i = 0; i < nt; i++)
          if ((v >> (ns + i) & 1) && (t[i] >> m & 1))
            vc[m] |= 1 << (ns + i);
        int own[16];
        fill(own, own + 16, -1);
        int rank = 0;
        for (int a = 0; a < ns; a++)
          if (vk[m] >> a & 1) {
            int seen = 0;
            if (match(a, m, &seen, own))
              rank++;
          }
        int k = __builtin_popcount(vk[m]) - rank,
            c = __builtin_popcount(vc[m]) - rank;
        if (k > 1 || c > 1)
          return false;
        if (k)
          km |= 1 << m;
        if (c)
          cm |= 1 << m;
      }
      if (km || cm) {
        roots.push_back(v);
        masks.push_back({km, cm});
      }
    }
    int n = roots.size();
    orth.assign(n, vector<unsigned char>(n));
    for (int i = 0; i < n; i++)
      for (int j = 0; j < i; j++)
        orth[i][j] = orth[j][i] =
            !hom(roots[i], roots[j]) && !hom(roots[j], roots[i]);
    return true;
  }
  vector<int> signmask, selected;
  bool test(vector<int> const &can) {
    for (int h = 0; h < can.size(); h++) {
      int x = can[h];
      selected.push_back(x);
      Graph g(3 + selected.size());
      for (int i = 0; i < selected.size(); i++)
        for (int m = 0; m < 3; m++)
          if (signmask[selected[i]] >> m & 1)
            g.edge(m, 3 + i);
      if (!g.dynkin())
        return false;
      vector<int> next;
      for (int i = h + 1; i < can.size(); i++)
        if (orth[x][can[i]])
          next.push_back(can[i]);
      if (!test(next))
        return false;
      selected.pop_back();
    }
    return true;
  }
  bool rootsTest() {
    if (!build())
      return false;
    signmask.resize(roots.size());
    for (int mask = 0; mask < 8; mask++) {
      vector<int> c;
      for (int r = 0; r < roots.size(); r++) {
        signmask[r] = (masks[r][0] & mask) | (masks[r][1] & ~mask);
        if (signmask[r])
          c.push_back(r);
      }
      if (!test(c))
        return false;
    }
    return true;
  }
};
// Integral graph tests on pairs of thin tree representations of the original
// table.
struct ThinSearch : Filter {
  using Filter::Filter;
  string kind;
  struct Mod {
    int v, e;
  };
  vector<Mod> mods;
  vector<pair<int, int>> forbidden;
  void modules() {
    int E = edge.size();
    for (int i = 0; i < n; i++)
      mods.push_back({1 << i, 0});
    for (int i = 0; i < E; i++)
      for (int j = 0; j < E; j++)
        if (edge[i][1] == edge[j][0]) {
          bool allow = false;
          for (auto [a, b, m] : cells)
            if (a == edge[i][0] && b == edge[j][1] && m == edge[i][1])
              allow = true;
          if (!allow)
            forbidden.push_back({i, j});
        }
    for (int flag = 1; flag < (1 << E); flag++) {
      bool clean = true;
      for (auto [i, j] : forbidden)
        if ((flag >> i & 1) && (flag >> j & 1)) {
          clean = false;
          break;
        }
      if (!clean)
        continue;
      int v = 0, adj[20] = {};
      for (int i = 0; i < E; i++)
        if (flag >> i & 1) {
          auto [a, b, m] = edge[i];
          v |= 1 << a | 1 << b;
          adj[a] |= 1 << b;
          adj[b] |= 1 << a;
        }
      if (__builtin_popcount(v) != __builtin_popcount(flag) + 1)
        continue;
      int reach = v & -v, fr = reach;
      while (fr) {
        int a = __builtin_ctz(fr);
        fr &= fr - 1;
        int ns = adj[a] & ~reach;
        reach |= ns;
        fr |= ns;
      }
      if (reach == v)
        mods.push_back({v, flag});
    }
  }
  bool homX(Mod x, Mod y) {
    int common = x.v & y.v, zero = 0, adj[20] = {};
    for (int i = 0; i < edge.size(); i++) {
      auto [a, b, m] = edge[i];
      bool xx = x.e >> i & 1, yy = y.e >> i & 1;
      if (xx && yy) {
        adj[a] |= 1 << b;
        adj[b] |= 1 << a;
      } else if (xx)
        zero |= 1 << b;
      else if (yy)
        zero |= 1 << a;
    }
    int fr = zero & common;
    while (fr) {
      int v = __builtin_ctz(fr);
      fr &= fr - 1;
      int t = adj[v] & ~zero;
      zero |= t;
      fr |= t;
    }
    return common & ~zero;
  }
  int ext(Mod x, Mod y) {
    int vars = 0, eq = 0;
    for (int e = 0; e < edge.size(); e++) {
      auto [a, b, m] = edge[e];
      if ((x.v >> a & 1) && (y.v >> b & 1))
        vars |= 1 << e;
    }
    // In a three-level monomial quiver all two-term rows link one first-level
    // arrow to one second-level arrow. Multiplying all variables on one level
    // by -1 makes their rows incidence differences, so the rank is independent
    // of characteristic.
    int piv[20] = {};
    for (auto [i, j] : forbidden) {
      int z = 0;
      if (y.e >> j & 1)
        z |= 1 << i;
      if (x.e >> i & 1)
        z |= 1 << j;
      z &= vars;
      while (z) {
        int h = __builtin_ctz(z);
        if (!piv[h]) {
          piv[h] = z;
          eq++;
          break;
        }
        z ^= piv[h];
      }
    }
    return __builtin_popcount(vars) - eq - __builtin_popcount(x.v & y.v);
  }
  bool findpair() {
    modules();
    for (int i = 0; i < mods.size(); i++)
      for (int j = 0; j < i; j++) {
        auto x = mods[i], y = mods[j];
        bool h = homX(x, y), g = homX(y, x);
        if ((x.v == y.v) && (!h || !g)) {
          if (h)
            swap(x, y);
          witness = {x.v, x.e, y.v, y.e};
          kind = "equal";
          return true;
        }
        if (h || g)
          continue;
        if (ext(x, y) >= 2 || ext(y, x) >= 2) {
          if (ext(x, y) < 2)
            swap(x, y);
          witness = {x.v, x.e, y.v, y.e};
          kind = "ext";
          return true;
        }
      }
    return false;
  }
};

int main(int argc, char **argv) {
  if (argc != 2) {
    cerr << "Expected generate, reduce, roots, or extensions" << endl;
    return 2;
  }
  string mode = argv[1];
  if (mode == "generate") {
    unsigned long long total = 0, faith = 0, corner = 0;
    for (int center : {0, 1})
      for (auto s : sides(0))
        for (auto t : sides(center)) {
          Case c(s, t);
          c.run(0);
          total += c.tot;
          faith += c.faith;
          corner += c.corner;
        }
    cerr << "counts " << total << " " << faith << " " << corner << endl;
    return 0;
  }
  string sa, ta, v, modes;
  int her = 0, ip = 0, remain = 0;
  while (cin >> sa >> ta >> v) {
    vector<int> s, t;
    for (char a : sa)
      s.push_back(a - '0');
    for (char a : ta)
      t.push_back(a - '0');
    if (mode == "reduce") {
      Filter f(s, t);
      f.prepare(v);
      if (!f.hereditary())
        continue;
      her++;
      if (!f.injproj()) {
        cerr << "ip " << sa << " " << ta << " " << v;
        for (int a : f.witness)
          cerr << " " << a;
        cerr << endl;
        continue;
      }
      ip++;
      if (f.stringAlg())
        continue;
    } else if (mode == "roots") {
      Roots f(s, t);
      f.prepare(v);
      if (!f.rootsTest())
        continue;
    } else if (mode == "extensions") {
      cin >> modes;
      ThinSearch f(s, t);
      f.prepare(v);
      if (f.findpair()) {
        cerr << f.kind << " " << sa << " " << ta << " " << v;
        for (int a : f.witness)
          cerr << " " << a;
        cerr << endl;
        continue;
      }
    } else {
      return 2;
    }
    remain++;
    cout << sa << " " << ta << " " << v;
    if (mode == "extensions")
      cout << " " << modes;
    cout << endl;
  }
  if (mode == "reduce")
    cerr << "counts " << her << " " << ip << " " << remain << endl;
  else
    cerr << "counts " << remain << endl;
}
