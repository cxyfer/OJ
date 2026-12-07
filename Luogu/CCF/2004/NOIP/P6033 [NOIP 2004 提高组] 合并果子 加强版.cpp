#include <bits/stdc++.h>
using namespace std;
using i64 = long long;
const int MX = 1e5 + 5;
#define endl '\n'

/*
注意到本題中 n 的範圍是 1e7，因此用 Heap 的 O(n log n) 的時間複雜度會超時。

不過不難發現，每次合併後的值，一定比先前合併的值大，因此可以改成用兩個 Queue
來維護。 第一個 Queue 維護尚未合併的值，為此我們需要對 A_i 排序， 注意到本題中
A_i 的範圍是 1e5，因此可以用計數排序，時間複雜度為 O(D)，其中 D 是 A_i 的範圍。
第二個 Queue
維護已經合併的值，每次合併後的值一定比先前合併的值大，因此可以將合併後的值插入到第二個
Queue 中。

取出時，比較兩個 Queue 的頭部，選擇較小的值。
*/

void solve1() {
    i64 n, x;
    if (!(cin >> n)) return;

    vector<i64> cnt(MX);
    for (int i = 0; i < n; i++) {
        cin >> x;
        cnt[x]++;
    }
    queue<i64> q1, q2;
    for (int i = 0; i < MX; i++) {
        for (int j = 0; j < cnt[i]; j++) {
            q1.push(i);
        }
    }

    auto pop = [&]() {
        i64 res = 0;
        if (q2.empty() || (!q1.empty() && q1.front() < q2.front())) {
            res = q1.front();
            q1.pop();
        } else {
            res = q2.front();
            q2.pop();
        }
        return res;
    };

    i64 ans = 0;
    while (q1.size() + q2.size() > 1) {
        i64 x = pop(), y = pop();
        ans += x + y;
        q2.push(x + y);
    }
    cout << ans << endl;
    return;
}

void solve2() {
    int n, x;
    if (!(cin >> n)) return;

    vector<int> cnt(MX, 0);  // 計數排序陣列，直接當作 q1 使用
    for (int k = 0; k < n; k++) {
        cin >> x;
        cnt[x]++;
    }

    i64 ans = 0;
    // q2 以 pair<數值, 堆數> 壓縮儲存（RLE），配合隊首指標 h 手動維護
    vector<pair<i64, int>> q2;
    size_t h = 0;  // q2 隊首指標
    int i = 1;     // q1（cnt）目前掃描到的最小數值指標
    int rem = n;   // 尚未合併完的總堆數

    auto push_q2 = [&](i64 val, int count) {
        if (h < q2.size() && q2.back().first == val) {
            q2.back().second += count;
        } else {
            q2.emplace_back(val, count);
        }
    };

    while (rem > 1) {
        while (i < MX && cnt[i] == 0) i++;

        // 取出全域最小值的整組 (v, c)：比較 q1 隊首 i 與 q2 隊首 q2[h].first
        i64 v;
        int c;
        if (i < MX && (h >= q2.size() || i <= q2[h].first)) {
            v = i;
            c = cnt[i];
            cnt[i] = 0;
        } else {
            tie(v, c) = q2[h++];
        }

        // 批次合併：同值 c 堆兩兩配對，直接產生 c / 2 堆 2v
        if (c >= 2) {
            int k = c >> 1;
            i64 nv = v << 1;
            ans += k * nv;
            rem -= k;
            push_q2(nv, k);
        }

        // 若 c 為奇數，落單的 1 堆 v 與下一個全域最小值 u 合併
        if (c & 1) {
            while (i < MX && cnt[i] == 0) i++;
            i64 u;
            if (i < MX && (h >= q2.size() || i <= q2[h].first)) {
                u = i;
                cnt[i]--;
            } else {
                u = q2[h].first;
                if (--q2[h].second == 0) h++;
            }
            i64 nv = v + u;
            ans += nv;
            rem--;
            push_q2(nv, 1);
        }
    }

    cout << ans << endl;
}

constexpr auto solve = solve2;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    solve();
    return 0;
}