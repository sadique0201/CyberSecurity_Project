import pandas as pd
import matplotlib.pyplot as plt

data = {"IP": ["192.168.1.10", "192.168.1.20"], "Attempts": [7, 3]}
df = pd.DataFrame(data)

df.plot(kind="bar", x="IP", y="Attempts")
plt.show()
