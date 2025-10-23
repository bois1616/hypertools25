# Nur in Jupiter Notebook nutzbar

import pandas as pd
import lux
from pathlib import Path

data: Path = Path("/mnt/c") /"Users/micro/Downloads/etoro/etoro Money.xlsx"
df = pd.read_excel(data)
print(df)
