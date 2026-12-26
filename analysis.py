import pandas as pd
df=pd.read_csv("data/shipments.csv")
print(df.groupby("hub").apply(lambda g:(g.actual_hours<=g.promise_hours).mean()*100).round(1))
