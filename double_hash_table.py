_EMPTY = object()

class DoubleHashTable:
    MIN_CAPACITY = 8
    MAX_LOAD = 0.5

    def __init__(self, hash1, hash2, eq=None, capacity=MIN_CAPACITY, on_event=None):
        if capacity < 2 or capacity & (capacity - 1):
            raise ValueError("ёмкость должна быть степенью двойки >= 2")
        self._h1, self._h2 = hash1, hash2
        self._eq = eq or (lambda a, b: a == b)
        self._on_event = on_event or (lambda msg: None)
        self._keys = [_EMPTY] * capacity
        self._values = [None] * capacity
        self._size = 0
        self.probes = 0

    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return len(self._keys)

    def _probe(self, key):
        mask = len(self._keys) - 1
        i = self._h1(key) & mask
        step = (self._h2(key) & mask) | 1
        for _ in range(len(self._keys)):
            self.probes += 1
            k = self._keys[i]
            if k is _EMPTY:
                return i, False
            if self._eq(k, key):
                return i, True
            i = (i + step) & mask
        raise RuntimeError("таблица переполнена")

    def get(self, key, default=None):
        i, found = self._probe(key)
        return self._values[i] if found else default

    def __contains__(self, key):
        return self._probe(key)[1]

    def put(self, key, value):
        i, found = self._probe(key)
        if found:
            self._values[i] = value
            return False
        if (self._size + 1) > len(self._keys) * self.MAX_LOAD:
            self._grow()
            i, _ = self._probe(key)
        self._keys[i], self._values[i] = key, value
        self._size += 1
        return True

    def _grow(self):
        old_keys, old_values = self._keys, self._values
        new_cap = len(old_keys) * 2
        self._on_event(f"расширение таблицы: {len(old_keys)} -> {new_cap}")
        self._keys = [_EMPTY] * new_cap
        self._values = [None] * new_cap
        for k, v in zip(old_keys, old_values):
            if k is not _EMPTY:
                i, _ = self._probe(k)
                self._keys[i], self._values[i] = k, v


def fnv1a(s: str) -> int:
    h = 2166136261
    for b in s.encode("utf-8"):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return h


def djb2(s: str) -> int:
    h = 5381
    for b in s.encode("utf-8"):
        h = ((h * 33) ^ b) & 0xFFFFFFFF
    return h
