/*
 * @lc app=leetcode.cn id=3500 lang=cpp
 * @lcpr version=30204
 *
 * [3500] 将数组分割为子数组的最小代价
 */

// @lcpr-template-start
#include <bits/stdc++.h>
using namespace std;
// @lcpr-template-end
// @lc code=start
using i64 = long long;
const i64 INF = LLONG_MAX / 2;

template <class T>
struct Vec {
    T x, y;

    Vec() = default;
    Vec(T x, T y) : x(x), y(y) {}

    Vec operator+(const Vec& b) const {
        return Vec(x + b.x, y + b.y);
    }

    Vec operator-(const Vec& b) const {
        return Vec(x - b.x, y - b.y);
    }

    T det(const Vec& b) const {
        return x * b.y - y * b.x;
    }

    T dot(const Vec& b) const {
        return x * b.x + y * b.y;
    }
};

template <class T>
class ConvexHull {
public:
    enum class Mode { Min, Max };

    explicit ConvexHull(Mode mode = Mode::Min) : mode(mode) {}

    void add(const Vec<T>& v) {
        if (!hull.empty() && hull.back().x == v.x) {
            if (mode == Mode::Min) {
                if (hull.back().y <= v.y) return;
            } else {
                if (hull.back().y >= v.y) return;
            }
            hull.pop_back();
        }

        while (hull.size() >= 2 && bad(hull[hull.size() - 2], hull.back(), v)) {
            hull.pop_back();
        }

        hull.push_back(v);
    }

    T query(const Vec<T>& p) const {
        int left = 0;
        int right = (int)hull.size() - 2;

        while (left <= right) {
            int mid = (left + right) / 2;

            T curr = p.dot(hull[mid]);
            T next = p.dot(hull[mid + 1]);

            if (mode == Mode::Min) {
                if (curr >= next) {
                    left = mid + 1;
                } else {
                    right = mid - 1;
                }
            } else {
                if (curr <= next) {
                    left = mid + 1;
                } else {
                    right = mid - 1;
                }
            }
        }

        return p.dot(hull[left]);
    }

private:
    Mode mode;
    vector<Vec<T>> hull;

    bool bad(const Vec<T>& a, const Vec<T>& b, const Vec<T>& c) const {
        T cross = (b - a).det(c - b);

        if (mode == Mode::Min) {
            return cross <= 0;
        } else {
            return cross >= 0;
        }
    }
};

template <class T>
class ConvexHullMono {
public:
    enum class Mode { Min, Max };

    explicit ConvexHullMono(Mode mode = Mode::Min) : mode(mode) {}

    bool empty() const {
        return hull.empty();
    }

    void add(const Vec<T>& v) {
        if (!hull.empty() && hull.back().x == v.x) {
            if (mode == Mode::Min) {
                if (hull.back().y <= v.y) return;
            } else {
                if (hull.back().y >= v.y) return;
            }
            hull.pop_back();
        }

        while (hull.size() >= 2 && bad(hull[hull.size() - 2], hull.back(), v)) {
            hull.pop_back();
        }

        hull.push_back(v);
    }

    T query(const Vec<T>& p) {
        while (hull.size() >= 2 && shouldPopFront(p, hull[0], hull[1])) {
            hull.pop_front();
        }

        return p.dot(hull.front());
    }

private:
    Mode mode;
    deque<Vec<T>> hull;

    bool bad(const Vec<T>& a, const Vec<T>& b, const Vec<T>& c) const {
        T cross = (b - a).det(c - b);

        if (mode == Mode::Min) {
            return cross <= 0;
        } else {
            return cross >= 0;
        }
    }

    bool shouldPopFront(const Vec<T>& p, const Vec<T>& a,
                        const Vec<T>& b) const {
        T va = p.dot(a);
        T vb = p.dot(b);

        if (mode == Mode::Min) {
            return va >= vb;
        } else {
            return va <= vb;
        }
    }
};


class Solution1 {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size();

        vector<i64> sumNum(n + 1, 0);
        vector<i64> sumCost(n + 1, 0);

        for (int i = 1; i <= n; i++) {
            sumNum[i] = sumNum[i - 1] + nums[i - 1];
            sumCost[i] = sumCost[i - 1] + cost[i - 1];
        }

        vector<i64> f(n + 1, INF), nf(n + 1, INF);
        f[0] = 0;

        i64 ans = INF;
        for (int K = 1; K <= n; K++) {
            fill(nf.begin(), nf.end(), INF);
            // ConvexHull<i64> cht(ConvexHull<i64>::Mode::Min);  // O(log n) query
            ConvexHullMono<i64> cht(ConvexHullMono<i64>::Mode::Min);  // O(1) query
            if (f[K - 1] < INF) {
                cht.add(Vec<i64>(sumCost[K - 1], f[K - 1]));
            }
            for (int i = K; i <= n; i++) {
                i64 x = sumNum[i] + (i64)k * K;
                Vec<i64> p(-x, 1);

                i64 best = cht.query(p);
                nf[i] = x * sumCost[i] + best;

                if (i < n && f[i] < INF) {
                    cht.add(Vec<i64>(sumCost[i], f[i]));
                }
            }
            ans = min(ans, nf[n]);
            swap(f, nf);
        }
        return ans;
    }
};

class Solution3 {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size();

        vector<i64> sumNum(n + 1, 0);
        vector<i64> sumCost(n + 1, 0);
        for (int i = 1; i <= n; i++) {
            sumNum[i] = sumNum[i - 1] + nums[i - 1];
            sumCost[i] = sumCost[i - 1] + cost[i - 1];
        }
        i64 totalCost = sumCost[n];

        ConvexHullMono<i64> cht(ConvexHullMono<i64>::Mode::Min);
        cht.add(Vec<i64>(0, 0));

        i64 f = 0;
        for (int i = 1; i <= n; i++) {
            i64 x = sumNum[i] + k;
            i64 best = cht.query(Vec<i64>(-x, 1));
            f = sumNum[i] * sumCost[i] + (i64)k * totalCost + best;
            cht.add(Vec<i64>(sumCost[i], f));
        }

        return f;
    }
};

class Solution4 {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size();
        vector<long long> s1(n + 1), s2(n + 1);
        for (int i = 0; i < n; i++) {
            s1[i + 1] = s1[i] + nums[i];
            s2[i + 1] = s2[i] + cost[i];
        }
        vector<long long> f(n + 1, LLONG_MAX / 2), nf(n + 1, LLONG_MAX / 2);
        f[0] = 0;

        auto w = [&](int l, int r, int i) -> long long {
            return (s1[r] + k * i) * (s2[r] - s2[l]);
        };
        auto dfs = [&](this auto&& dfs, int l, int r, int opt_l, int opt_r,
                       int i) -> void {
            if (l > r) return;
            int mid = l + (r - l) / 2;
            long long best_val = LLONG_MAX / 2;
            int opt = -1;
            for (int p = opt_l; p <= min(opt_r, mid - 1); p++) {
                long long v = f[p] + w(p, mid, i);
                if (v < best_val) {
                    best_val = v;
                    opt = p;
                }
            }
            nf[mid] = best_val;
            dfs(l, mid - 1, opt_l, opt, i);
            dfs(mid + 1, r, opt, opt_r, i);
            return;
        };
        long long ans = LLONG_MAX / 2;
        for (int i = 1; i <= n; i++) {
            dfs(i, n, i - 1, n - 1, i);
            f = nf;
            ans = min(ans, f[n]);
        }
        return ans;
    }
};

// using Solution = Solution1;
using Solution = Solution3;
// using Solution = Solution4;
// @lc code=end

/*
// @lcpr case=start
// [3,1,4]\n[4,6,6]\n1\n
// @lcpr case=end

// @lcpr case=start
// [4,8,5,1,14,2,2,12,1]\n[7,2,8,4,2,2,1,1,2]\n7\n
// @lcpr case=end

 */
