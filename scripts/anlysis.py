import pandas as pd
from statsmodels.stats.proportion import  confint_proportions_2indep, proportions_ztest
import sqlite3 as sql

"""
A/B testing for the cookie cat game to find is the new version worth the changes
uses retention_1 and retention_7 as the metrics to compare the two versions of the game

"""

df = pd.read_csv("data/cookie_cats.csv")

print("Rows, Columns",df.shape)
print("Missing values",df.isnull().sum().sum())
print("Duplicate player ",df["userid"].duplicated().sum())
print("\nplayers per group\n",df["version"].value_counts())
print("\nGame rounds summary:\n", df["sum_gamerounds"].describe())



#check whether retention differs between the  b/w gate_30 and gate_40


for colm in["retention_1", "retention_7"]:
    g_version = df.groupby("version")[colm].agg(["sum","count"],)
    old,new =g_version.loc["gate_30"],g_version.loc["gate_40"]
    rate_old ,rate_new = old["sum"]/old["count"], new["sum"]/new["count"]

    #finding the pvalue
    _,pvalue = proportions_ztest([new["sum"], old["sum"]], [new["count"], old["count"]])

    #finding the confidence interval
    low ,high = confint_proportions_2indep( new["sum"], new["count"], old["sum"], old["count"], compare="diff")
    print(f"\n{colm}")
    print(f"  gate_30: {rate_old:.2%}   gate_40: {rate_new:.2%}")
    print(f"  difference: {(rate_new - rate_old) * 100:.2f} percentage points")
    print(f"  95% confidence interval: {low * 100:.2f} to {high * 100:.2f} points")
    print(f"  p-value: {pvalue:.4f}")

#sql connector

connect = sql.connect("sql/cookie_cats.db")
df.to_sql("cookie_cats", connect, if_exists="replace", index=False)
connect.close()
print("\n saved to sql/cookie_cats.db")