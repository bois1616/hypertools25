_hooks = {}

def on(event):
    def decorator(fn):
        _hooks.setdefault(event, []).append(fn)
        return fn
    return decorator

def emit(event, *args, **kwargs):
    for fn in _hooks.get(event, []):
        fn(*args, **kwargs)

@on("user_created")
def greet(user):
    print(f"Welcome, {user}!")

emit("user_created", "Alice")
