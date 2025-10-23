commands = {}

def command(name):
    def wrapper(fn):
        commands[name] = fn
        return fn
    return wrapper

@command("start")
def start():
    print("Server started")

@command("stop")
def stop():
    print("Server stopped")
def run(cmd):
    commands.get(cmd, lambda: print("Unknown command"))()

run("start")
