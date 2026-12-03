#include <bits/stdc++.h>
using namespace std;
const int N = 1005;
#define endl '\n'

void solve() {
    int n, m;
    cin >> n >> m;

    vector<vector<int>> g(n + 1);
    vector<int> indeg(n + 1, 0);

    for (int i = 0; i < m; ++i) {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        ++indeg[v];
    }

    // Kahn's algorithm
    vector<bitset<N>> vis(n + 1);
    queue<int> q;
    for (int i = 1; i <= n; ++i) {
        if (indeg[i] == 0) {
            q.push(i);
        }
    }

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : g[u]) {
            vis[v].set(u);
            vis[v] |= vis[u];
            if (--indeg[v] == 0) {
                q.push(v);
            }
        }
    }

    for (int i = 1; i <= n; ++i) {
        cout << vis[i].count() << '\n';
    }

    return;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    solve();
    return 0;
}
