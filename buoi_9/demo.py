import streamlit as st
import pandas as pd

st.title("Đây là tiêu để") #Tạo title

st.header("Đây là đầu mục")# Tạo đầu mục

st.text("Đây là Text") #Tạo Text

quoc_tich = st.selectbox("Bạn là người nước nào ?", options = ["Chọn một quốc gia","Việt Nam","Thái Lan","Singapore"])#Tạo ra các ô checkbox
#print(quoc_tich) #Hiện ra trên màn hình Terminal

if quoc_tich != "Chọn một quốc gia" :
    st.text(f"Tôi là người {quoc_tich}")

#Tạo ra các ô checkbox (cho chọn nhiều option)
mat_hang = st.multiselect("Chọn các mặt hàng muốn mua",options = ["Máy tính","Điện thoại","Túi xách","Tay nghe","Giày"])
st.text(f"Bạn đã chọn mua các mặt hàng : {mat_hang}")

#Đưa dữ liệu từ file vào streamlit

# data = pd.read_csv("D:/new laptop/Hoc Tap/Python/CyberSoft/CS_Data-18/buoi_9/data/Sample-Superstore.csv")
data = pd.read_csv(r"D:\new laptop\Hoc Tap\Python\CyberSoft\CS_Data-18\buoi_9\data\Sample-Superstore.csv")
st.dataframe(data)
