import random


class SafeSet:
    """Randomized hash set immune to deterministic hash-collision hacks."""

    _MISSING = object()
    _MASK = (1 << 64) - 1
    __slots__ = ("_seed", "_d", "_len")

    def __init__(self, iterable=()):
        self._seed = random.getrandbits(64)
        self._d = {}
        self._len = 0
        for x in iterable:
            self.add(x)

    def _hash(self, x) -> int:
        # SplitMix64 mixing prevents low-bit collisions (e.g. multiples of 2^k) in CPython/PyPy.
        h = (hash(x) + self._seed) & self._MASK
        h = ((h ^ (h >> 30)) * 0xBF58476D1CE4E5B9) & self._MASK
        h = ((h ^ (h >> 27)) * 0x94D049BB133111EB) & self._MASK
        return h ^ (h >> 31)

    def add(self, x) -> None:
        h = self._hash(x)
        cur = self._d.get(h, self._MISSING)
        if cur is self._MISSING:
            self._d[h] = x
            self._len += 1
        elif type(cur) is list:
            if x not in cur:
                cur.append(x)
                self._len += 1
        elif cur != x:
            self._d[h] = [cur, x]
            self._len += 1

    def discard(self, x) -> None:
        h = self._hash(x)
        cur = self._d.get(h, self._MISSING)
        if cur is self._MISSING:
            return
        if type(cur) is list:
            if x in cur:
                cur.remove(x)
                self._len -= 1
                if len(cur) == 1:
                    self._d[h] = cur[0]
        elif cur == x:
            del self._d[h]
            self._len -= 1

    def remove(self, x) -> None:
        prev_len = self._len
        self.discard(x)
        if self._len == prev_len:
            raise KeyError(x)

    def clear(self) -> None:
        self._d.clear()
        self._len = 0

    def __contains__(self, x) -> bool:
        h = self._hash(x)
        cur = self._d.get(h, self._MISSING)
        if cur is self._MISSING:
            return False
        if type(cur) is list:
            return x in cur
        return cur == x

    def __len__(self) -> int:
        return self._len

    def __iter__(self):
        for cur in self._d.values():
            if type(cur) is list:
                yield from cur
            else:
                yield cur

    def __repr__(self) -> str:
        return f"SafeSet({list(self)!r})"
