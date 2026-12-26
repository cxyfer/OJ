#include <bits/stdc++.h>
using namespace std;
const int INF = 0x3f3f3f3f;
#define endl '\n'

void solve() {
    int n;
    cin >> n;
    vector<vector<int>> g(n);
    for (int i = 1; i < n; ++i) {
        int u, v;
        cin >> u >> v;
        --u, --v;
        g[u].push_back(v);
        g[v].push_back(u);
    }

    auto dfs = [&](auto&& dfs, int u, int fa) -> array<int, 4> {
        array<int, 2> off{0, INF}, on{0, INF};
        for (int v : g[u]) {
            if (v == fa) continue;
            auto [g00, g01, g10, g11] = dfs(dfs, v, u);
            int a = min(g00, g01), b = min(g10, g11) + 1;
            off = {min(off[0] + a, off[1] + b), min(off[1] + a, off[0] + b)};

            a = g00, b = g10 + 1;
            on = {min(on[0] + a, on[1] + b), min(on[1] + a, on[0] + b)};
        }
        return {off[1], on[0], off[0], on[1]};
    };

    auto [f00, f01, f10, f11] = dfs(dfs, 0, -1);
    cout << min(f00, f01) << endl;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    solve();
    return 0;
}