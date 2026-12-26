import pandas as pd

data = pd.read_csv(r"D:\new laptop\Hoc Tap\Python\CyberSoft\CS_Data-18\buoi_9\data\Sample-Superstore.csv")

#print(data.info)
print("AI lam")
vung = data["Region"].unique()

# print(vung)
# print(len(vung))

# for vung1 in vung:
#     doanh_thu = data[data["Region"]==vung1,data[Category],"Sales"].sum()
#     print(doanh_thu)
for vung1 in vung:
    dieu_kien = (data["Region"] == vung1) & (data["Category"] == "Technology")
    doanh_thu = data.loc[dieu_kien, "Sales"].sum()
    print(f"{vung1} - Technology: {doanh_thu:,.2f}")

print("Cach cua thay")
data_dashboard = data[data["Region"]=="South"]
technolog_revenue = data_dashboard.groupby("Category")["Sales"].sum()

print(technolog_revenue)