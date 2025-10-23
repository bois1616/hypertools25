class Observable:
    def __init__(self):
        self._observers: set[callable] = set()

    def watch(self, fn):
        self._observers.add(fn)
        return fn  # optional decorator support

    def unwatch(self, fn):
        self._observers.discard(fn)

    def notify(self, *a, **kw):
        for fn in list(self._observers):
            try:
                fn(*a, **kw)
            except Exception as e:
                print(f"Observer {fn} failed: {e}")

class Cache:
    def __init__(self, getter):
        self.data = None
        getter.watch(self.invalidate)
    def invalidate(self, *_):
        print("Cache invalidated")
        self.data = None

getter = Observable()
cache = Cache(getter)
getter.notify()  # cache invalidated automatically
