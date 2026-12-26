import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(page_title="Superstore", page_icon=":bar_chart:", layout="wide")

st.title(":bar_chart: Sample Superstore EDA")

# Read data from csv file
data = pd.read_csv(r"D:\new laptop\Hoc Tap\Python\CyberSoft\CS_Data-18\buoi_9\data\Sample-Superstore.csv")
# data = pd.read_csv("D:/new laptop/Hoc Tap/Python/CyberSoft/CS_Data-18/buoi_9/data/Sample-Superstore.csv")

# Create side bar
st.sidebar.header("chon filter dữ liệu") #Header của sidebar,  header của dữ liệu st.header("")


# Create your Region
region = st.sidebar.multiselect("Chọn vùng", data["Region"].unique())

if not region:
    data2 = data.copy()
else:
    # Create separate dataset for region
    data2 = data[data["Region"].isin(region)]

# Sidebar chọn state
state = st.sidebar.multiselect("Chọn bang",options = data2["State"].unique())
if state:
    data2 = data2[data2["State"].isin(state)]

# Sidebar chọn city
city = st.sidebar.multiselect("Chọn bang",options = data2["City"].unique())

if city:
    data2 = data2[data2["City"].isin(city)]


col1, col2 = st.columns((2))

# Column chart
with col1:
    st.subheader("Doanh thu theo Category")
    revenue_by_category = data2.groupby(by =["Category"],as_index=False)["Sales"].sum()
    
    fig,ax = plt.subplots() #Tạo ra tấm bạt để vẽ biểu đồ trên Streamlit
    # plt.bar(revenue_by_category.index, revenue_by_category,ax = ax)
    plt.bar(revenue_by_category["Category"],revenue_by_category["Sales"])
    st.pyplot(fig)
    
with col2:
    st.subheader("Phần trăm sales theo vùng")
    revenue_by_region = data2.groupby(by = ["Region"], as_index = False)["Sales"].sum()
    
    fig,ax = plt.subplots()
    
    ax.pie(revenue_by_region["Sales"],labels = revenue_by_region["Region"],autopct="%1.1f%%")
    
    st.pyplot(fig)

st.text(revenue_by_category)

# st.divider()
# st.subheader("Top 10 theo doanh thu (Sales)")

# # Đổi "City" thành "Sub-Category" hoặc "Product Name" nếu muốn xếp hạng mục khác
# target_col = "City"

# if not state:
#     # 1. Không chọn bang: Top 10 của toàn bộ dữ liệu đang lọc
#     top_all = (
#         data2.groupby(target_col, as_index=False)["Sales"]
#         .sum()
#         .sort_values("Sales", ascending=False)
#         .head(10)
#     )
#     st.caption("Đang hiển thị: Top 10 chung (chưa chọn bang cụ thể)")
#     st.dataframe(top_all, use_container_width=True)

#     fig, ax = plt.subplots(figsize=(8, 4))
#     ax.barh(top_all[target_col][::-1], top_all["Sales"][::-1])
#     ax.set_xlabel("Sales")
#     ax.set_title(f"Top 10 {target_col} (Tất cả)")
#     st.pyplot(fig)

# elif len(state) == 1:
#     # 2. Chọn 1 bang: Top 10 của riêng bang đó
#     selected_state = state[0]
#     df_state = data2[data2["State"] == selected_state]
#     top_one = (
#         df_state.groupby(target_col, as_index=False)["Sales"]
#         .sum()
#         .sort_values("Sales", ascending=False)
#         .head(10)
#     )
#     st.caption(f"Đang hiển thị: Top 10 của bang {selected_state}")
#     st.dataframe(top_one, use_container_width=True)

#     fig, ax = plt.subplots(figsize=(8, 4))
#     ax.barh(top_one[target_col][::-1], top_one["Sales"][::-1])
#     ax.set_xlabel("Sales")
#     ax.set_title(f"Top 10 {target_col} - {selected_state}")
#     st.pyplot(fig)

# else:
#     # 3. Chọn >= 2 bang: Vừa so sánh Top 10 từng bang, vừa xem Top 10 gộp chung các bang đã chọn
#     st.caption(f"Đang so sánh các bang: {', '.join(state)}")

#     # A. Top 10 gộp trong danh sách các bang đã chọn
#     top_combined = (
#         data2.groupby(target_col, as_index=False)["Sales"]
#         .sum()
#         .sort_values("Sales", ascending=False)
#         .head(10)
#     )
#     st.markdown("**Top 10 gộp chung trong các bang đã chọn**")
#     st.dataframe(top_combined, use_container_width=True)

#     # B. Top 10 của từng bang đặt cạnh nhau để so sánh
#     st.markdown("**So sánh Top 10 của từng bang**")
#     state_cols = st.columns(len(state))
#     for idx, st_name in enumerate(state):
#         with state_cols[idx]:
#             df_st = data2[data2["State"] == st_name]
#             top_st = (
#                 df_st.groupby(target_col, as_index=False)["Sales"]
#                 .sum()
#                 .sort_values("Sales", ascending=False)
#                 .head(10)
#             )
#             st.write(f"**{st_name}**")
#             st.dataframe(top_st, use_container_width=True)

