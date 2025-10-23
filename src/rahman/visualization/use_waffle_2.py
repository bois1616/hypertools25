import matplotlib
from pywaffle import Waffle

matplotlib.use("QtAgg")

import matplotlib.pyplot as plt

fig = plt.figure(
    FigureClass=Waffle,
    rows=5,
    values={"A": 47, "B": 30, "C": 20, "D": 10},
    figsize=(6, 4),
)
plt.show()
