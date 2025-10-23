# mingusgraph existierft nicht in PyPi


from mingusgraph import Graph

edges = [
    ('Input', 'Transform'),
    ('Transform', 'Model'),
    ('Model', 'Predict'),
    ('Predict', 'Output')
]

Graph(edges).show()
