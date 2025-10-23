import datashader as ds
import pandas as pd
import numpy as np
from datashader import transfer_functions as tf

n = 10_000_000
df = pd.DataFrame({'x': np.random.randn(n), 'y': np.random.randn(n)})
canvas = ds.Canvas(plot_width=600, plot_height=600)

agg = canvas.points(df, 'x', 'y')
img = tf.shade(agg, cmap=["lightblue", "darkblue"])
img.to_pil().save('datashader_output.png')
