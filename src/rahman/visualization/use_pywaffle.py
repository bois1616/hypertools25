"""Visualization of programming language usage with pywaffle and matplotlib."""

import matplotlib.pyplot as plt
from pywaffle import Waffle

data = {"Python": 48, "JavaScript": 26, "C++": 15, "Other": 11}

fig = plt.figure(
    FigureClass=Waffle,
    plots={
        "111": {
            "values": data,
            "labels": [f"{k} ({v}%)" for k, v in data.items()],
            "legend": {"loc": "upper left", "bbox_to_anchor": (1, 1)},
        }
    },
    rows=5,
    title={"label": "Programming Language Usage", "loc": "center"},
    figsize=(8, 6),
)

plt.show()
