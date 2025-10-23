import numpy as np
import holoviews as hv
hv.extension('bokeh')

xs = np.linspace(0, np.pi*4, 100)
ys = np.sin(xs)
graph = hv.Curve((xs, ys)).opts(title="Sine Wave", color="orange", width=600)

hv.save(graph, 'sine_wave.html', backend='bokeh')
