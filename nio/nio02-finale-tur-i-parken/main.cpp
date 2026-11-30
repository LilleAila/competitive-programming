#include <bits/stdc++.h>
using namespace std;

struct DSU {
  vector<int> parent, size;

  DSU (int n) {
    size.assign(n, 1);
    parent.resize(n);
    iota(parent.begin(), parent.end(), 0);
  }

  int find(int n) {
    if (n == parent[n]) return n;
    return parent[n] = find(parent[n]);
  }

  void join(int u, int v) {
    int ru = find(u);
    int rv = find(v);
    if (ru == rv) return;
    if (size[rv] > size[ru]) swap(ru, rv);
    parent[rv] = ru;
    size[ru] += size[rv];
  }
};

int main() {
  cin.tie(0)->sync_with_stdio(0);
  cin.exceptions(cin.failbit);

  int m, n;
  cin >> m >> n;

  DSU dsu(m);

  for (int i = 0; i < n; ++i) {
    int l, u;
    cin >> l >> u;
    while(--l) {
      int v;
      cin >> v;
      dsu.join(u, v);
    }
  }

  if (dsu.size[dsu.find(0)] == m) {
    cout << "Alt er fint." << "\n";
  }
}
