MOD = 998244353


class Modular:
    def __init__(self, val, mod=MOD):
        self.mod = mod
        self.val = val % mod

    def _coerce(self, other):
        if isinstance(other, Modular):
            if self.mod != other.mod:
                raise ValueError(f"Mismatched mod: {self.mod} != {other.mod}")
            return other.val
        if isinstance(other, int):
            return other
        return None

    def __int__(self):
        return self.val

    def __bool__(self):
        return self.val != 0

    def __eq__(self, other):
        if isinstance(other, Modular):
            return self.mod == other.mod and self.val == other.val
        if isinstance(other, int):
            return self.val == other % self.mod
        return NotImplemented

    def __add__(self, other):
        val = self._coerce(other)
        if val is None:
            return NotImplemented
        return Modular(self.val + val, self.mod)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        val = self._coerce(other)
        if val is None:
            return NotImplemented
        return Modular(self.val - val, self.mod)

    def __rsub__(self, other):
        val = self._coerce(other)
        if val is None:
            return NotImplemented
        return Modular(val - self.val, self.mod)

    def __mul__(self, other):
        val = self._coerce(other)
        if val is None:
            return NotImplemented
        return Modular(self.val * val, self.mod)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        val = self._coerce(other)
        if val is None:
            return NotImplemented
        return Modular(self.val * pow(val, -1, self.mod), self.mod)

    def __rtruediv__(self, other):
        val = self._coerce(other)
        if val is None:
            return NotImplemented
        return Modular(val * pow(self.val, -1, self.mod), self.mod)

    def __pow__(self, other):
        if not isinstance(other, int):
            return NotImplemented
        return Modular(pow(self.val, other, self.mod), self.mod)

    def __neg__(self):
        return Modular(-self.val, self.mod)

    def inv(self):
        return Modular(pow(self.val, -1, self.mod), self.mod)

    def __str__(self):
        return str(self.val)

    def __repr__(self):
        return str(self.val)


if __name__ == "__main__":
    Z = lambda x: Modular(val=x, mod=7)
    print(Z(10) - Z(20))
