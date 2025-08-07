import  pandas as pd
import  matplotlib.pyplot as plt
import seaborn as sns
import scipy
import os
import pandas as pd
from matplotlib.pyplot import scatter, xlabel

# Выберите один из вариантов выше
csv_path = r"C:\Users\mazda\Downloads\archive (3)\winequality-red.csv"

# Загрузка данных
df = pd.read_csv(csv_path)

print(os.path.exists(csv_path))
print(df.head())
print(df["alcohol"].corr(df["quality"]))
df.plot.scatter(
    x="alcohol",
    y="quality")
plt.show()

# df_filtered_by_product=df[df["Product"].isin(["SPF 50 Sunscreen"])]
# df_filtered=df_filtered_by_product[df["Country"].isin(["Canada"])]
# df_spftotime=df_filtered.groupby(["Date","Product"])["Amount ($)"].sum().unstack()
# df_spftotime.plot(
#     kind='line',
#     figsize=(10,5),
#     title="Продажи за год SPF ",
#     xlabel="Data",
#     ylabel="spf_sum_of_Amount",
#     marker= 'o'
# )
# print(df.head())
# plt.grid(True)
# plt.show()