def pipe_it(value, *funcs):
    for f in funcs:
        value = f(value)
    return value

def normalize(s): return s.strip().lower()
def slugify(s): return s.replace(" ", "-")

pipe = [normalize, slugify]
pipe_anon = [lambda s: s.strip(), lambda s: s.lower(), lambda s: s.replace(" ", "-")]

print(pipe_it("  Hello World  ", *pipe))
print(pipe_it("  Ach, du liebes bisschen!  ", *pipe_anon))
# hello-world
