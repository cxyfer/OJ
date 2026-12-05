#include <bits/stdc++.h>
using namespace std;
using MinHeap = priority_queue<pair<int, int>, vector<pair<int, int>>,
                               greater<pair<int, int>>>;
#define endl '\n'

void solve() {
    int n, m, u, v;
    cin >> n >> m;

    vector<MinHeap> g(n);
    vector<int> in_deg(n, 0);
    for (int eid = 0; eid < m; eid++) {
        cin >> u >> v;
        u--, v--;
        g[u].emplace(v, eid);
        in_deg[v]++;
    }

    int st = 0;
    for (int u = 0; u < n; u++) {
        if ((int)g[u].size() == in_deg[u] + 1) {  // Semi-Eulerian graph
            st = u;
            break;
        }
    }

    // cnt[diff + 1] 統計 diff ∈ {-1, 0, 1} 的節點數
    array<int, 3> cnt = {0, 0, 0};
    for (int u = 0; u < n; u++) {
        int diff = (int)g[u].size() - in_deg[u];
        if (diff < -1 || diff > 1) {
            cout << "No" << endl;
            return;
        }
        cnt[diff + 1]++;
    }

    bool ok = (cnt[1] == n && cnt[2] == 0 && cnt[0] == 0) ||
              (cnt[1] == n - 2 && cnt[2] == 1 && cnt[0] == 1);
    if (!ok) {
        cout << "No" << endl;
        return;
    }

    // Hierholzer's Algorithm 找 Eulerian Path
    vector<int> path;
    // 有向圖可以省略 used[eid]，因為每條邊只會被使用一次
    // vector<bool> used(m);  // used[eid] 表示第 eid 條邊是否已經使用過
    auto dfs = [&](this auto&& dfs, int u) -> void {
        while (!g[u].empty()) {
            auto [v, eid] = g[u].top();
            g[u].pop();
            // if (used[eid]) continue;
            // used[eid] = true;
            dfs(v);
        }
        path.push_back(u);  // 保存節點
    };
    dfs(st);

    if ((int)path.size() == m + 1) {
        reverse(path.begin(), path.end());
        for (int i = 0; i < (int)path.size(); i++) {
            cout << path[i] + 1 << (i != (int)path.size() - 1 ? ' ' : endl);
        }
    } else {
        cout << "No" << endl;
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    solve();
    return 0;
}
