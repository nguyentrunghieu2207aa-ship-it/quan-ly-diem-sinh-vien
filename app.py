import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="📚", layout="wide")

# DỮ LIỆU MẪU: thay bằng dữ liệu thật của nhóm nếu cần
data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha",
               "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [7, 8, 9, 8, 7, 8, 9, 8, 7, 9],
    "Cuoi_ky": [8, 9, 8, 9, 8, 7, 9, 8, 9, 10]
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

st.subheader("1. Bảng điểm sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

st.subheader("2. Thống kê kết quả")
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5).sum())

c1, c2, c3 = st.columns(3)
c1.metric("Điểm trung bình lớp", f"{df['Tong_ket'].mean():.2f}")
c2.metric("Số sinh viên đạt", so_dat)
c3.metric("Tổng số sinh viên", len(df))

st.write(f"**Sinh viên có điểm cao nhất:** {sv_max['Ho_ten']} – {sv_max['Tong_ket']:.2f}")
st.write(f"**Sinh viên có điểm thấp nhất:** {sv_min['Ho_ten']} – {sv_min['Tong_ket']:.2f}")

st.subheader("3. Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn một sinh viên", df["Ho_ten"].tolist())
sv = df.loc[df["Ho_ten"] == ten_sv].iloc[0]

a, b, c = st.columns(3)
a.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
b.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
st.write(f"**Điểm tổng kết:** {sv['Tong_ket']:.2f}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")

st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.35)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()
st.caption("Người tạo ứng dụng: [Điền họ và tên]")
st.caption("MSSV: [Điền mã số sinh viên]")
