import streamlit as st
import pandas as pd

# Đọc dữ liệu từ Google Sheets (thay URL bằng URL CSV của bạn)
sheet_url = "https://docs.google.com/spreadsheets/d/1hhjQWUuF2o9CmquDQEIXQOd69wo_My5zKib4awBKtJs/export?format=csvv"
df = pd.read_csv(sheet_url)

# Tiêu đề trang web
st.title('Tra cứu giá sản phẩm Amway')

# Lựa chọn cách tìm: Nhập text hoặc dropdown
search_type = st.radio("Chọn cách tra cứu:", ("Nhập tên sản phẩm", "Chọn từ danh sách"))

if search_type == "Nhập tên sản phẩm":
    # Ô nhập text để tìm kiếm
    search_query = st.text_input('Nhập tên sản phẩm (có thể tìm gần đúng):')
    
    if search_query:
        # Tìm kiếm gần đúng (không phân biệt hoa/thường)
        results = df[df['TenSanPham'].str.contains(search_query, case=False, na=False)]
else:
    # Dropdown để chọn sản phẩm
    product_list = df['TenSanPham'].tolist()
    selected_product = st.selectbox('Chọn sản phẩm:', product_list)
    
    # Lấy kết quả dựa trên lựa chọn
    results = df[df['TenSanPham'] == selected_product]

# Hiển thị kết quả nếu có
if not results.empty:
    for index, row in results.iterrows():
        st.subheader(row['TenSanPham'])
        st.write(f"**Giá khách hàng:** {row['GiaKhachHang']}")
        st.write(f"**Giá có thẻ:** {row['GiaCoThe']}")
        st.write(f"**Link mua hàng:** [Nhấn để xem]({row['Linkmuahang']})")
        st.markdown("---")  # Dòng phân cách giữa các kết quả
else:
    st.write("Không tìm thấy sản phẩm phù hợp.")
