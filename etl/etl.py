"""ETL: load shipments CSV into SQLite, compute hub KPIs."""
import sqlite3, pandas as pd
df = pd.read_csv("data/shipments.csv")
df["on_time"] = (df.actual_hours <= df.promise_hours).map({True:"Yes",False:"No"})
con = sqlite3.connect("logistics.db")
df.to_sql("shipments", con, if_exists="replace", index=False)
kpi = pd.read_sql("""SELECT hub, COUNT(*) shipments,
 ROUND(100.0*SUM(on_time='Yes')/COUNT(*),1) on_time_pct,
 ROUND(AVG(actual_hours),1) avg_hours, ROUND(AVG(cost_inr)) avg_cost
 FROM shipments GROUP BY hub ORDER BY on_time_pct DESC""", con)
kpi.to_sql("hub_kpis", con, if_exists="replace", index=False)
print(kpi); con.close()
