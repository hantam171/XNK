# === [AUTO-UPDATED SHEET 03 DATA: HẢI QUAN 11T/2026 THỰC TẾ] ===
SHEET_03_REAL_DATA = [
    ("Điện tử, máy tính và linh kiện", 61.84, 0.32),
    ("Máy móc, thiết bị và phụ tùng", 29.69, 0.38),
    ("Dệt may", 16.77, 0.48),
    ("Điện thoại và linh kiện", 10.73, 0.35),
    ("Giày dép các loại", 8.65, 0.50),
    ("Gỗ và sản phẩm gỗ", 8.46, 0.68),
    ("Dây điện và dây cáp điện", 2.17, 0.40),
    ("Thủy sản", 1.79, 0.78),
    ("Sắt thép các loại", 1.07, 0.42),
    ("Các ngành khác", 37.86, 0.55),
]
# Tổng XK sang Mỹ = 179.03 tỷ USD | DVAshare BQ = 42.7% | ΔFX_net (±10%) = ±7.649 tỷ USD

# === [AUTO-UPDATED SHEET 03 DATA: HẢI QUAN 11T/2026 THỰC TẾ] ===
SHEET_03_SIMULATION_DATA = [
    ("Điện tử, máy tính và linh kiện", 61.84, 0.32),
    ("Máy móc, thiết bị và phụ tùng", 29.69, 0.38),
    ("Dệt may", 16.77, 0.48),
    ("Điện thoại và linh kiện", 10.73, 0.35),
    ("Giày dép các loại", 8.65, 0.50),
    ("Gỗ và sản phẩm gỗ", 8.46, 0.68),
    ("Dây điện và dây cáp điện", 2.17, 0.40),
    ("Thủy sản", 1.79, 0.78),
    ("Sắt thép các loại", 1.07, 0.42),
    ("Các ngành khác", 37.86, 0.55),
]
# Tổng XK sang Mỹ = 179.03 tỷ USD | DVAshare BQ = 42.7% | ΔFX_net (±10%) = ±7.649 tỷ USD

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import os
import sys
if __name__ == "__main__" and not os.environ.get("STREAMLIT_RUNNING"):
    os.environ["STREAMLIT_RUNNING"] = "1"
    os.execvp(sys.executable, [sys.executable, "-m", "streamlit", "run", __file__])
st.set_page_config(
    page_title="Dashboard DVA/FVA & Tỷ giá USD/VND",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==============================================================================
# 1. DỮ LIỆU TỪ BÁO CÁO (11T/2026 & MÔ PHỎNG)
# ==============================================================================
MACRO_DATA = {
    "export_11m": 564.68,       # Tỷ USD
    "export_yoy": 31.0,         # %
    "import_11m": 572.49,       # Tỷ USD
    "import_yoy": 39.5,         # %
    "trade_balance": -7.81,     # Tỷ USD (Nhập siêu)
    "export_us": 179.03,        # Tỷ USD
    "import_cn": 240.05,        # Tỷ USD
    "fdi_export": 461.02,       # Tỷ USD (81.6%)
    "dom_export": 103.66,       # Tỷ USD (18.4%)
    "fdi_surplus": 34.90,       # Tỷ USD
    "dom_deficit": -42.71,      # Tỷ USD
    "manufacturing_share": 91.0,
    "prod_input_import": 538.71, # 94.1% nhập khẩu
    "base_er": 25376.5,         # Tỷ giá kỳ gốc VND/USD
}

# Bảng dữ liệu ngành (Kết hợp Bảng mục 3.4.3, Biểu đồ 1 & Biểu đồ 2)
SECTOR_DF = pd.DataFrame([
    {"Nganh": "Điện tử, máy tính và linh kiện", "XK_US_11T": 61.84, "DVA_share": 0.32, "FVA_share": 0.68, "XK_2026E": 78.5, "FDI_2026E": 75.5, "Dom_2026E": 3.0, "US_share": 34},
    {"Nganh": "Các ngành khác (túi xách, nhựa, nông sản...)", "XK_US_11T": 37.86, "DVA_share": 0.55, "FVA_share": 0.45, "XK_2026E": 107.0, "FDI_2026E": 52.6, "Dom_2026E": 54.4, "US_share": 22},
    {"Nganh": "Điện thoại và linh kiện", "XK_US_11T": 10.73, "DVA_share": 0.35, "FVA_share": 0.65, "XK_2026E": 62.0, "FDI_2026E": 60.8, "Dom_2026E": 1.2, "US_share": 24},
    {"Nganh": "Máy móc, thiết bị và phụ tùng", "XK_US_11T": 29.69, "DVA_share": 0.38, "FVA_share": 0.62, "XK_2026E": 51.0, "FDI_2026E": 46.5, "Dom_2026E": 4.5, "US_share": 39},
    {"Nganh": "Dệt may", "XK_US_11T": 16.77, "DVA_share": 0.48, "FVA_share": 0.52, "XK_2026E": 41.2, "FDI_2026E": 25.5, "Dom_2026E": 15.7, "US_share": 43},
    {"Nganh": "Giày dép các loại", "XK_US_11T": 8.65, "DVA_share": 0.50, "FVA_share": 0.50, "XK_2026E": 26.8, "FDI_2026E": 21.5, "Dom_2026E": 5.3, "US_share": 38},
    {"Nganh": "Gỗ và sản phẩm gỗ", "XK_US_11T": 8.46, "DVA_share": 0.68, "FVA_share": 0.32, "XK_2026E": 17.5, "FDI_2026E": 8.4, "Dom_2026E": 9.1, "US_share": 55},
    {"Nganh": "Sắt thép các loại", "XK_US_11T": 1.07, "DVA_share": 0.42, "FVA_share": 0.58, "XK_2026E": 14.8, "FDI_2026E": 8.1, "Dom_2026E": 6.7, "US_share": 18},
    {"Nganh": "Dây điện và dây cáp điện", "XK_US_11T": 2.17, "DVA_share": 0.40, "FVA_share": 0.60, "XK_2026E": 12.6, "FDI_2026E": 9.8, "Dom_2026E": 2.8, "US_share": 32},
    {"Nganh": "Thủy sản", "XK_US_11T": 1.79, "DVA_share": 0.78, "FVA_share": 0.22, "XK_2026E": 11.2, "FDI_2026E": 1.4, "Dom_2026E": 9.8, "US_share": 20},
])

# Bảng kết quả hồi quy ARDL(1,1) (Mục 5.3)
REGRESSION_DF = pd.DataFrame([
    {"Bien": "Δln(ER_{t-1})", "He_so": 0.2112, "HAC_SE": 0.0370, "z_stat": 5.72, "p_val": 0.000, "Y_nghia": "Tính quán tính điều hành tỷ giá của NHNN"},
    {"Bien": "ΔDVA_{US,t}", "He_so": -0.00314, "HAC_SE": 0.0006, "z_stat": -5.67, "p_val": 0.000, "Y_nghia": "Tăng DVA sang Mỹ giúp giảm áp lực mất giá VND tức thời"},
    {"Bien": "ΔDVA_{US,t-1}", "He_so": -0.00164, "HAC_SE": 0.0005, "z_stat": -3.56, "p_val": 0.000, "Y_nghia": "Tác động trễ qua chu kỳ thanh toán và kết hối ngoại tệ"},
    {"Bien": "ΔIRD_t", "He_so": -0.0004, "HAC_SE": 0.0001, "z_stat": -3.50, "p_val": 0.000, "Y_nghia": "Nới rộng chênh lệch lãi suất VN–Mỹ giúp hỗ trợ VND"},
    {"Bien": "ΔDXY_t", "He_so": 0.0008, "HAC_SE": 0.0001, "z_stat": 9.94, "p_val": 0.000, "Y_nghia": "Đồng USD quốc tế mạnh lên tạo áp lực tăng tỷ giá USD/VND"},
    {"Bien": "ΔFXR_t", "He_so": -0.0004, "HAC_SE": 0.0001, "z_stat": -4.31, "p_val": 0.000, "Y_nghia": "Dự trữ ngoại hối tăng củng cố bộ đệm ổn định tỷ giá"},
    {"Bien": "ΔM2_t", "He_so": 4.92e-6, "HAC_SE": 1.40e-6, "z_stat": 3.52, "p_val": 0.000, "Y_nghia": "Mở rộng cung tiền tạo áp lực giảm giá nhẹ lên VND"},
    {"Bien": "ΔCPI_t", "He_so": 0.0012, "HAC_SE": 0.0002, "z_stat": 5.07, "p_val": 0.000, "Y_nghia": "Lạm phát trong nước tăng làm giảm sức mua tương đối của VND"},
])

# ==============================================================================
# 2. SIDEBAR - THAM SỐ MÔ PHỎNG KỊCH BẢN
# ==============================================================================
st.sidebar.header("⚙️ Tham số Mô phỏng Thuế quan")
shock_pct = st.sidebar.slider(
    "Biến động xuất khẩu sang Hoa Kỳ (%)",
    min_value=-30.0,
    max_value=30.0,
    value=-10.0,
    step=1.0,
    help="Mặc định theo Kịch bản 1 của báo cáo là -10% (Kịch bản 2 là +10%).",
)

base_er = st.sidebar.number_input(
    "Tỷ giá kỳ gốc ER₀ (VND/USD)",
    min_value=20000.0,
    max_value=30000.0,
    value=MACRO_DATA["base_er"],
    step=10.0,
)

selected_sectors = st.sidebar.multiselect(
    "Lọc nhóm ngành phân tích",
    options=SECTOR_DF["Nganh"].tolist(),
    default=SECTOR_DF["Nganh"].tolist(),
)

st.sidebar.markdown("---")
st.sidebar.caption(
    "**Nguồn dữ liệu:** Báo cáo tổng hợp ngày 16/12/2026 (Số liệu thương mại 11T/2026 & hệ số cấu trúc OECD TiVA 2026 Edition)."
)


# ==============================================================================
# 3. TÍNH TOÁN MÔ PHỎNG THEO CÔNG THỨC PHỤ LỤC A & B
# ==============================================================================
df_sim = SECTOR_DF[SECTOR_DF["Nganh"].isin(selected_sectors)].copy()
g = shock_pct / 100.0

df_sim["Delta_GE_US"] = df_sim["XK_US_11T"] * g
df_sim["Delta_DVA_NetFX"] = df_sim["Delta_GE_US"] * df_sim["DVA_share"]
df_sim["Delta_FVA_ImportSave"] = df_sim["Delta_GE_US"] * df_sim["FVA_share"]

# Chỉ số sàng lọc SEI = (X_i,US / X) * FVA_share_i
total_export_11m = MACRO_DATA["export_11m"]
df_sim["National_Exp_Exposure"] = (df_sim["XK_US_11T"] / total_export_11m) * 100
df_sim["SEI_Index"] = (df_sim["XK_US_11T"] / total_export_11m) * df_sim["FVA_share"] * 100

# Tính tác động tỷ giá từ mô hình ARDL(1,1) (Phụ lục B)
rho = 0.2112
beta_0 = -0.00314
beta_1 = -0.00164
theta_lr = (beta_0 + beta_1) / (1 - rho)  # ~ -0.00606

total_delta_dva_year = df_sim["Delta_DVA_NetFX"].sum()
dm_month = total_delta_dva_year / 12.0

dln_er_sr = beta_0 * dm_month
pct_er_sr = (np.exp(dln_er_sr) - 1) * 100

dln_er_lr = theta_lr * dm_month
pct_er_lr = (np.exp(dln_er_lr) - 1) * 100
projected_er = base_er * np.exp(dln_er_lr)
delta_vnd = projected_er - base_er

# ==============================================================================
# 4. HEADER & KPI TỔNG QUAN
# ==============================================================================
st.title("📊 Cơ cấu Xuất khẩu, DVA/FVA & Sức chịu đựng Tỷ giá USD/VND")
st.markdown(
    "Đánh giá tác động của phụ thuộc đầu vào nhập khẩu và cú sốc thuế quan Hoa Kỳ đến dòng ngoại tệ *(Dữ liệu 11T/2026)*"
)

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Xuất khẩu 11T/2026", f"{MACRO_DATA['export_11m']:.2f} tỷ USD", f"+{MACRO_DATA['export_yoy']}% YoY")
k2.metric("Nhập khẩu 11T/2026", f"{MACRO_DATA['import_11m']:.2f} tỷ USD", f"+{MACRO_DATA['import_yoy']}% YoY")
k3.metric("Cán cân hàng hóa", f"{MACRO_DATA['trade_balance']:.2f} tỷ USD", "Nhập siêu lũy kế", delta_color="inverse")
k4.metric("Tỷ trọng FDI xuất khẩu", "81.6%", f"{MACRO_DATA['fdi_export']:.2f} tỷ USD")
k5.metric(
    f"ΔNetFX (Kịch bản {shock_pct:+.0f}%)",
    f"{total_delta_dva_year:+.3f} tỷ USD",
    f"Tỷ giá dự kiến: {projected_er:,.0f} VND",
    delta_color="normal" if total_delta_dva_year >= 0 else "inverse",
)

st.markdown("---")

# ==============================================================================
# 5. CÁC TAB PHÂN TÍCH CHI TIẾT
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "1️⃣ Cơ cấu Thương mại & FDI",
    "2️⃣ Phân rã DVA / FVA (TiVA)",
    "3️⃣ Mô phỏng Thuế quan & NetFX",
    "4️⃣ Mô hình Hồi quy Tỷ giá ARDL",
])

# --- TAB 1: CƠ CẤU THƯƠNG MẠI & FDI ---
with tab1:
    # Hàng 1: Tỷ trọng đầy đủ các đối tác Xuất khẩu & Nhập khẩu 11T/2026 + Cán cân khu vực
    col_p1, col_p2, col_b2 = st.columns([1.15, 1.15, 1])

    partner_colors = {
        "Hoa Kỳ": "#1b365d",
        "Trung Quốc": "#d9534f",
        "EU": "#2980b9",
        "ASEAN": "#27ae60",
        "Hàn Quốc": "#8e44ad",
        "Nhật Bản": "#e67e22",
        "Khác": "#bdc3c7",
    }

    with col_p1:
        exp_labels = ["Hoa Kỳ", "Trung Quốc", "EU", "ASEAN", "Hàn Quốc", "Nhật Bản", "Khác"]
        exp_values = [179.03, 90.52, 63.51, 43.60, 31.30, 29.01, 127.71]
        fig_pie_exp = go.Figure(data=[go.Pie(
            labels=exp_labels,
            values=exp_values,
            hole=0.38,
            marker_colors=[partner_colors[k] for k in exp_labels],
            textinfo="label+percent",
            textposition="inside",
            insidetextorientation="radial",
            hovertemplate="<b>%{label}</b><br>Kim ngạch: %{value:.2f} tỷ USD<br>Tỷ trọng: %{percent}<extra></extra>",
        )])
        fig_pie_exp.update_layout(
            title=dict(
                text="1. Cơ cấu Đối tác Xuất khẩu 11T/2026<br><sup>Tổng kim ngạch: 564,68 tỷ USD</sup>",
                x=0.5, xanchor="center", font=dict(size=14)
            ),
            showlegend=False,
            height=400,
            margin=dict(t=75, b=20, l=10, r=10),
        )
        st.plotly_chart(fig_pie_exp, use_container_width=True)

    with col_p2:
        imp_labels = ["Trung Quốc", "Hàn Quốc", "ASEAN", "Nhật Bản", "Hoa Kỳ", "EU", "Khác"]
        imp_values = [240.05, 85.68, 62.19, 25.20, 21.36, 18.44, 119.57]
        fig_pie_imp = go.Figure(data=[go.Pie(
            labels=imp_labels,
            values=imp_values,
            hole=0.38,
            marker_colors=[partner_colors[k] for k in imp_labels],
            textinfo="label+percent",
            textposition="inside",
            insidetextorientation="radial",
            hovertemplate="<b>%{label}</b><br>Kim ngạch: %{value:.2f} tỷ USD<br>Tỷ trọng: %{percent}<extra></extra>",
        )])
        fig_pie_imp.update_layout(
            title=dict(
                text="2. Cơ cấu Đối tác Nhập khẩu 11T/2026<br><sup>Tổng kim ngạch: 572,49 tỷ USD</sup>",
                x=0.5, xanchor="center", font=dict(size=14)
            ),
            showlegend=False,
            height=400,
            margin=dict(t=75, b=20, l=10, r=10),
        )
        st.plotly_chart(fig_pie_imp, use_container_width=True)

    with col_b2:
        fig_bal = go.Figure(data=[
            go.Bar(
                name="Cán cân thương mại 11T/2026",
                x=["Khu vực FDI", "Trong nước", "Toàn nền KT"],
                y=[MACRO_DATA["fdi_surplus"], MACRO_DATA["dom_deficit"], MACRO_DATA["trade_balance"]],
                marker_color=["#2e8b57", "#d9534f", "#f0ad4e"],
                text=[f"+{MACRO_DATA['fdi_surplus']}B", f"{MACRO_DATA['dom_deficit']}B", f"{MACRO_DATA['trade_balance']}B"],
                textposition="outside",
            )
        ])
        fig_bal.update_layout(
            title=dict(
                text="3. Cán cân Hàng hóa Khu vực<br><sup>Đơn vị: Tỷ USD (11T/2026)</sup>",
                x=0.5, xanchor="center", font=dict(size=14)
            ),
            yaxis_title="Tỷ USD",
            yaxis_range=[-55, 48],
            height=400,
            margin=dict(t=75, b=20, l=10, r=10),
        )
        st.plotly_chart(fig_bal, use_container_width=True)

    st.markdown("---")

    # Hàng 2: Biểu đồ 1 trong báo cáo (Cơ cấu XK 2026E theo khu vực & Tỷ trọng thị trường Mỹ)
    order_chart1 = [
        "Điện tử, máy tính và linh kiện",
        "Các ngành khác (túi xách, nhựa, nông sản...)",
        "Điện thoại và linh kiện",
        "Máy móc, thiết bị và phụ tùng",
        "Dệt may",
        "Giày dép các loại",
        "Gỗ và sản phẩm gỗ",
        "Sắt thép các loại",
        "Dây điện và dây cáp điện",
        "Thủy sản",
    ]
    df_c1 = df_sim.set_index("Nganh").reindex([n for n in order_chart1 if n in df_sim["Nganh"].values]).reset_index()
    df_c1_plot = df_c1.iloc[::-1]  # Đảo ngược để ngành đầu tiên nằm trên cùng

    col1, col2 = st.columns([1.45, 1])
    with col1:
        fig_fdi = go.Figure()
        fig_fdi.add_trace(go.Bar(
            y=df_c1_plot["Nganh"], x=df_c1_plot["FDI_2026E"],
            name="Khu vực FDI (Tỷ USD)", orientation="h", marker_color="#1b365d"
        ))
        fig_fdi.add_trace(go.Bar(
            y=df_c1_plot["Nganh"], x=df_c1_plot["Dom_2026E"],
            name="Doanh nghiệp Trong nước (Tỷ USD)", orientation="h", marker_color="#7cb9e8",
            text=[f" {tot:.1f}B (Mỹ: {us}%)" for tot, us in zip(df_c1_plot["XK_2026E"], df_c1_plot["US_share"])],
            textposition="outside",
        ))
        fig_fdi.update_layout(
            barmode="stack",
            title=dict(text="4. Biểu đồ 1: Cơ cấu Xuất khẩu 2026E theo Khu vực & Tỷ trọng Mỹ", font=dict(size=14)),
            xaxis_title="Kim ngạch Xuất khẩu 2026E (Tỷ USD)",
            xaxis_range=[0, 102],
            height=520,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(fig_fdi, use_container_width=True)

    with col2:
        fig_us = go.Figure(go.Bar(
            y=df_c1_plot["Nganh"],
            x=df_c1_plot["US_share"],
            orientation="h",
            marker_color="#2980b9",
            text=[f"{v}%" for v in df_c1_plot["US_share"]],
            textposition="outside",
        ))
        fig_us.update_layout(
            title=dict(text="5. Tỷ trọng Thị trường Mỹ theo Ngành (%)", font=dict(size=14)),
            xaxis_title="Tỷ trọng thị trường Mỹ (%)",
            xaxis_range=[0, 65],
            height=520,
        )
        st.plotly_chart(fig_us, use_container_width=True)

# --- TAB 2: PHÂN RÃ DVA / FVA ---
with tab2:
    order_chart2 = [
        "Thủy sản",
        "Gỗ và sản phẩm gỗ",
        "Các ngành khác (túi xách, nhựa, nông sản...)",
        "Giày dép các loại",
        "Dệt may",
        "Sắt thép các loại",
        "Dây điện và dây cáp điện",
        "Máy móc, thiết bị và phụ tùng",
        "Điện thoại và linh kiện",
        "Điện tử, máy tính và linh kiện",
    ]
    df_c2 = df_sim.set_index("Nganh").reindex([n for n in order_chart2 if n in df_sim["Nganh"].values]).reset_index()
    df_c2_plot = df_c2.iloc[::-1]  # Nông sản trên cùng, Điện tử dưới cùng giống Biểu đồ 2

    fig_tiva = go.Figure()
    fig_tiva.add_trace(go.Bar(
        y=df_c2_plot["Nganh"], x=df_c2_plot["DVA_share"] * 100,
        name="DVA - Giá trị gia tăng nội địa (%)", orientation="h",
        marker_color="#009e60",
        text=(df_c2_plot["DVA_share"] * 100).round(0).astype(int).astype(str) + "%",
        textposition="inside"
    ))
    fig_tiva.add_trace(go.Bar(
        y=df_c2_plot["Nganh"], x=df_c2_plot["FVA_share"] * 100,
        name="FVA - Giá trị gia tăng nước ngoài (%)", orientation="h",
        marker_color="#d62728",
        text=(df_c2_plot["FVA_share"] * 100).round(0).astype(int).astype(str) + "%",
        textposition="inside"
    ))
    fig_tiva.update_layout(
        barmode="stack",
        title="Biểu đồ 2: Phân rã DVA và FVA theo Ngành (OECD TiVA 2026 Edition)",
        xaxis_title="Tỷ trọng trong mỗi 100 USD Xuất khẩu (%)",
        height=520,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    st.plotly_chart(fig_tiva, use_container_width=True)

# --- TAB 3: MÔ PHỎNG THUẾ QUAN & NETFX ---
with tab3:
    st.subheader(f"Kết quả Mô phỏng Kịch bản: Xuất khẩu sang Hoa Kỳ {shock_pct:+.1f}%")

    c1, c2, c3 = st.columns(3)
    total_ge_change = df_sim["Delta_GE_US"].sum()
    total_fva_change = df_sim["Delta_FVA_ImportSave"].sum()

    c1.metric("1. Biến động kim ngạch XK Mỹ (ΔGE)", f"{total_ge_change:+.3f} tỷ USD")
    c2.metric("2. Bù trừ giảm nhập khẩu đầu vào (ΔFVA)", f"{total_fva_change:+.3f} tỷ USD", "Cơ chế tự điều chỉnh")
    c3.metric("3. Tác động dòng ngoại tệ ròng (ΔNetFX = ΔDVA)", f"{total_delta_dva_year:+.3f} tỷ USD")

    # Dòng kết luận động diễn giải rõ đóng góp tăng và đóng góp giảm
    if shock_pct < 0:
        st.info(
            f"**Kết luận cơ chế truyền dẫn:** Khi xuất khẩu sang Hoa Kỳ giảm **{abs(shock_pct):.0f}%**, "
            f"kênh doanh thu xuất khẩu (ΔGE) làm **giảm {abs(total_ge_change):.2f} tỷ USD** nguồn cung ngoại tệ, "
            f"nhưng kênh giảm nhập khẩu đầu vào (-ΔFVA) lại làm **tăng bù đắp +{abs(total_fva_change):.2f} tỷ USD** "
            f"(nhờ tiết kiệm chi ngoại tệ nhập linh kiện). Do đó, nguồn cung ngoại tệ ròng (ΔNetFX) chỉ thực sự **giảm {abs(total_delta_dva_year):.2f} tỷ USD**."
        )
    elif shock_pct > 0:
        st.info(
            f"**Kết luận cơ chế truyền dẫn:** Khi xuất khẩu sang Hoa Kỳ tăng **{abs(shock_pct):.0f}%**, "
            f"kênh doanh thu xuất khẩu (ΔGE) làm **tăng +{abs(total_ge_change):.2f} tỷ USD** nguồn cung ngoại tệ, "
            f"nhưng kênh tăng nhập khẩu đầu vào (-ΔFVA) lại làm **giảm khấu trừ -{abs(total_fva_change):.2f} tỷ USD** "
            f"(do tăng chi ngoại tệ nhập linh kiện). Do đó, nguồn cung ngoại tệ ròng (ΔNetFX) thực sự **tăng +{abs(total_delta_dva_year):.2f} tỷ USD**."
        )
    else:
        st.info("**Kết luận cơ chế truyền dẫn:** Kịch bản cơ sở (0%) — không phát sinh biến động dòng ngoại tệ từ cú sốc thuế quan.")

    # --- BIỂU ĐỒ THỂ HIỆN RÕ CHIỀU TÁC ĐỘNG TĂNG / GIẢM DÒNG NGOẠI TỆ RÒNG ---
    col_abs1, col_abs2 = st.columns([1, 1.4])

    with col_abs1:
        fx_inflow_effect = total_ge_change
        fx_outflow_saving = -total_fva_change
        fx_net_effect = total_delta_dva_year

        fig_decomp = go.Figure(go.Waterfall(
            orientation="v",
            measure=["relative", "relative", "total"],
            x=[
                "1. Thu Xuất khẩu<br>(ΔGE)",
                "2. Chi NK Đầu vào<br>(-ΔFVA)",
                "3. Ngoại tệ Ròng<br>(ΔNetFX)"
            ],
            y=[fx_inflow_effect, fx_outflow_saving, fx_net_effect],
            connector={"line": {"color": "#7f8c8d", "width": 1.5, "dash": "dot"}},
            decreasing={"marker": {"color": "#d9534f"}},
            increasing={"marker": {"color": "#2e8b57"}},
            totals={"marker": {"color": "#1b365d"}},
            text=[
                f"<b>{fx_inflow_effect:+.2f}B</b><br>({'Giảm cung' if fx_inflow_effect < 0 else 'Tăng cung'})",
                f"<b>{fx_outflow_saving:+.2f}B</b><br>({'Bù đắp tăng' if fx_outflow_saving > 0 else 'Khấu trừ giảm'})",
                f"<b>{fx_net_effect:+.2f}B</b><br>(Ròng)"
            ],
            textposition="outside",
            cliponaxis=False,
        ))

        max_abs_y = max(abs(fx_inflow_effect), abs(fx_outflow_saving), abs(fx_net_effect), 1.0) * 1.48
        fig_decomp.update_layout(
            title=dict(
                text="1. Cơ chế Tác động Tăng / Giảm Dòng Ngoại tệ<br><sup>Trên 0 (Xanh): Làm tăng cung USD | Dưới 0 (Đỏ): Làm giảm cung USD</sup>",
                font=dict(size=14),
            ),
            yaxis_title="Biến động cung ngoại tệ ròng (Tỷ USD)",
            yaxis_range=[-max_abs_y, max_abs_y],
            height=460,
            margin=dict(t=85, b=45, l=25, r=25),
            showlegend=False,
        )
        fig_decomp.add_hline(y=0, line_color="black", line_width=1.5)
        st.plotly_chart(fig_decomp, use_container_width=True)

    with col_abs2:
        df_sec_abs = df_sim.sort_values("Delta_DVA_NetFX", ascending=True if shock_pct <= 0 else False)
        sec_inflow = df_sec_abs["Delta_GE_US"]
        sec_saving = -df_sec_abs["Delta_FVA_ImportSave"]

        fig_sec_abs = go.Figure()
        fig_sec_abs.add_trace(go.Bar(
            y=df_sec_abs["Nganh"],
            x=sec_inflow,
            name="Kênh Thu Xuất khẩu (ΔGE)",
            orientation="h",
            marker_color="#d9534f" if shock_pct <= 0 else "#2e8b57",
            text=[f" {v:+.2f}B " for v in sec_inflow],
            textposition="outside",
            cliponaxis=False,
        ))
        fig_sec_abs.add_trace(go.Bar(
            y=df_sec_abs["Nganh"],
            x=sec_saving,
            name="Kênh Chi NK Đầu vào (-ΔFVA)",
            orientation="h",
            marker_color="#2e8b57" if shock_pct <= 0 else "#d9534f",
            text=[f" {v:+.2f}B " for v in sec_saving],
            textposition="outside",
            cliponaxis=False,
        ))
        fig_sec_abs.add_trace(go.Scatter(
            y=df_sec_abs["Nganh"],
            x=df_sec_abs["Delta_DVA_NetFX"],
            mode="markers",
            name="Tác động ròng (ΔNetFX)",
            marker=dict(color="#1b365d", size=10, symbol="diamond"),
            hovertemplate="<b>%{y}</b><br>ΔNetFX ròng: %{x:+.3f} tỷ USD<extra></extra>",
        ))

        max_abs_x = max(abs(sec_inflow).max(), abs(sec_saving).max(), 0.5) * 1.45
        fig_sec_abs.update_layout(
            barmode="overlay",
            title=dict(
                text="2. Chiều Tác động Hai phía theo Ngành (Tỷ USD)<br><sup>Thanh trái (Giảm) vs. Thanh phải (Tăng bù trừ) • Thoi xanh: Kết quả ròng ΔNetFX</sup>",
                font=dict(size=14),
            ),
            xaxis_title="Tác động lên dòng ngoại tệ (Tỷ USD)",
            xaxis_range=[-max_abs_x, max_abs_x],
            height=460,
            margin=dict(t=85, b=45, l=25, r=35),
            legend=dict(orientation="h", yanchor="top", y=-0.16, xanchor="center", x=0.5),
        )
        fig_sec_abs.add_vline(x=0, line_color="black", line_width=1.5)
        st.plotly_chart(fig_sec_abs, use_container_width=True)

    # --- BẢNG SỐ LIỆU CHI TIẾT CÓ DÒNG TỔNG CỘNG ---
    order_t343 = [
        "Điện tử, máy tính và linh kiện",
        "Máy móc, thiết bị và phụ tùng",
        "Dệt may",
        "Điện thoại và linh kiện",
        "Giày dép các loại",
        "Gỗ và sản phẩm gỗ",
        "Dây điện và dây cáp điện",
        "Thủy sản",
        "Sắt thép các loại",
        "Các ngành khác (túi xách, nhựa, nông sản...)",
    ]
    df_t3 = df_sim.set_index("Nganh").reindex([n for n in order_t343 if n in df_sim["Nganh"].values]).reset_index()

    # Tính dòng Tổng cộng khớp 100% với tổng các cột
    sum_xk_us = df_t3["XK_US_11T"].sum()
    sum_ge = df_t3["Delta_GE_US"].sum()
    sum_fva = df_t3["Delta_FVA_ImportSave"].sum()
    sum_netfx = df_t3["Delta_DVA_NetFX"].sum()
    sum_sei = df_t3["SEI_Index"].sum()
    weighted_dva = (df_t3["XK_US_11T"] * df_t3["DVA_share"]).sum() / sum_xk_us if sum_xk_us > 0 else 0.0

    total_row = pd.DataFrame([{
        "Nganh": "Tổng cộng",
        "XK_US_11T": sum_xk_us,
        "DVA_share": weighted_dva,
        "Delta_GE_US": sum_ge,
        "Delta_FVA_ImportSave": sum_fva,
        "Delta_DVA_NetFX": sum_netfx,
        "SEI_Index": sum_sei,
    }])

    display_df = pd.concat(
        [df_t3[["Nganh", "XK_US_11T", "DVA_share", "Delta_GE_US", "Delta_FVA_ImportSave", "Delta_DVA_NetFX", "SEI_Index"]], total_row],
        ignore_index=True,
    )
    display_df.columns = [
        "Ngành hàng", "XK sang Mỹ (Tỷ USD)", "Tỷ trọng DVA",
        "ΔGE Mỹ (Tỷ USD)", "ΔFVA Đầu vào (Tỷ USD)", "ΔNetFX / ΔDVA (Tỷ USD)", "Chỉ số SEI (%)"
    ]

    def highlight_total(row):
        if row["Ngành hàng"] == "Tổng cộng":
            return ["font-weight: bold; background-color: #f0f2f6; border-top: 2px solid #1b365d"] * len(row)
        return [""] * len(row)

    st.dataframe(
        display_df.style.apply(highlight_total, axis=1).format({
            "XK sang Mỹ (Tỷ USD)": "{:.2f}",
            "Tỷ trọng DVA": "{:.1%}",
            "ΔGE Mỹ (Tỷ USD)": "{:+.3f}",
            "ΔFVA Đầu vào (Tỷ USD)": "{:+.3f}",
            "ΔNetFX / ΔDVA (Tỷ USD)": "{:+.3f}",
            "Chỉ số SEI (%)": "{:.2f}%",
        }),
        use_container_width=True,
        hide_index=True,
    )

# --- TAB 4: MÔ HÌNH HỒI QUY TỶ GIÁ ARDL ---
with tab4:
    st.subheader("Truyền dẫn Ngược chiều từ Biến động DVA sang Tỷ giá USD/VND")

    # 1. 4 thẻ kết quả tác động tỷ giá theo kịch bản thanh trượt
    er_sr_val = base_er * np.exp(dln_er_sr)
    delta_vnd_sr = er_sr_val - base_er

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Cú sốc bình quân tháng (dm)", f"{dm_month:+.4f} tỷ USD/tháng", f"Từ ΔDVA {total_delta_dva_year:+.2f}B/năm")
    m2.metric("Tác động Ngắn hạn (Tháng 1)", f"{pct_er_sr:+.2f}%", f"{delta_vnd_sr:+.1f} VND", delta_color="inverse")
    m3.metric("Tác động Dài hạn (Cân bằng)", f"{pct_er_lr:+.2f}%", f"{delta_vnd:+.1f} VND", delta_color="inverse")
    m4.metric("Tỷ giá USD/VND Dự kiến", f"{projected_er:,.1f} VND", f"Kỳ gốc: {base_er:,.1f} VND", delta_color="off")

    # 2. Diễn giải bằng ngôn ngữ đời thường cho người không chuyên kinh tế lượng
    direction_text = "tăng (VND mất giá nhẹ)" if delta_vnd > 0 else ("giảm (VND lên giá nhẹ)" if delta_vnd < 0 else "không đổi")
    st.info(
        f"**Diễn giải trực quan kết quả mô phỏng:**\n"
        f"- **Quan hệ ngược chiều (Đường dốc xuống):** Giá trị gia tăng nội địa (DVA) phản ánh lượng ngoại tệ thực chất giữ lại được trong nước. Khi DVA từ xuất khẩu sang Mỹ **giảm** (càng sang trái), nguồn cung USD trong nước hụt đi khiến tỷ giá USD/VND **{direction_text}**.\n"
        f"- **Tác động Ngắn hạn ({pct_er_sr:+.2f}%) vs. Dài hạn ({pct_er_lr:+.2f}%):** Ngay trong **tháng đầu tiên**, tỷ giá phản ứng tức thời ở mức ngắn hạn (**{delta_vnd_sr:+.1f} VND**). Sau 6–12 tháng, khi các hợp đồng cũ hoàn tất chu kỳ thanh toán/kết hối và thị trường cộng dồn quán tính điều hành, tỷ giá dịch chuyển về mức cân bằng dài hạn (**{delta_vnd:+.1f} VND**)."
    )

    # 3. 2 Biểu đồ trực quan hóa quan hệ ngược chiều & quỹ đạo điều chỉnh
    c_er1, c_er2 = st.columns(2)

    with c_er1:
        shock_grid = np.linspace(-30, 30, 61)
        base_dva_total = (df_sim["XK_US_11T"] * df_sim["DVA_share"]).sum()
        dva_grid = base_dva_total * (shock_grid / 100.0)
        dm_grid = dva_grid / 12.0

        er_sr_grid = base_er * np.exp(beta_0 * dm_grid)
        er_lr_grid = base_er * np.exp(theta_lr * dm_grid)

        fig_rel = go.Figure()
        fig_rel.add_trace(go.Scatter(
            x=dva_grid, y=er_sr_grid,
            mode="lines", name="Tác động Ngắn hạn (Tháng 1)",
            line=dict(color="#7cb9e8", width=2, dash="dash"),
        ))
        fig_rel.add_trace(go.Scatter(
            x=dva_grid, y=er_lr_grid,
            mode="lines", name="Tác động Dài hạn (Cân bằng)",
            line=dict(color="#1b365d", width=3),
        ))
        fig_rel.add_trace(go.Scatter(
            x=[total_delta_dva_year], y=[projected_er],
            mode="markers+text",
            name=f"Kịch bản hiện tại ({shock_pct:+.0f}%)",
            marker=dict(color="#d9534f", size=13, line=dict(color="white", width=2)),
            text=[f"  ΔDVA: {total_delta_dva_year:+.2f}B<br>  ER: {projected_er:,.0f} ({pct_er_lr:+.2f}%)"],
            textposition="top right" if total_delta_dva_year <= 0 else "bottom left",
        ))
        fig_rel.add_hline(y=base_er, line_dash="dot", line_color="gray", annotation_text=f"Gốc: {base_er:,.1f}")
        fig_rel.add_vline(x=0, line_dash="dot", line_color="gray")

        fig_rel.update_layout(
            title=dict(
                text="1. Quan hệ Ngược chiều: Biến động DVA vs. Tỷ giá USD/VND<br><sup>Đường dốc xuống: DVA giảm (trái) → Tỷ giá tăng; DVA tăng (phải) → Tỷ giá giảm</sup>",
                font=dict(size=14)
            ),
            xaxis_title="Biến động ΔDVA hàng năm (Tỷ USD)",
            yaxis_title="Tỷ giá USD/VND Dự kiến (VND)",
            height=430,
            margin=dict(t=80, b=40, l=20, r=20),
            legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5),
        )
        st.plotly_chart(fig_rel, use_container_width=True)

    with c_er2:
        months = list(range(0, 13))
        er_path = [base_er]
        cum_dln = 0.0
        prev_dln = 0.0

        for t in range(1, 13):
            dva_term = beta_0 * dm_month if t == 1 else (beta_0 + beta_1) * dm_month
            dln_t = rho * prev_dln + dva_term
            cum_dln += dln_t
            er_path.append(base_er * np.exp(cum_dln))
            prev_dln = dln_t

        line_color = "#d9534f" if delta_vnd >= 0 else "#2e8b57"

        fig_path = go.Figure()
        fig_path.add_trace(go.Scatter(
            x=months, y=er_path,
            mode="lines+markers",
            name="Quỹ đạo USD/VND",
            line=dict(color=line_color, width=3),
            marker=dict(size=7),
            hovertemplate="Tháng t+%{x}<br>Tỷ giá: %{y:,.1f} VND<extra></extra>",
        ))
        fig_path.add_hline(y=base_er, line_dash="dot", line_color="gray", annotation_text=f"Kỳ gốc: {base_er:,.1f}")
        fig_path.add_annotation(
            x=1, y=er_sr_val,
            text=f"Ngắn hạn: {er_sr_val:,.0f} ({pct_er_sr:+.2f}%)",
            showarrow=True, arrowhead=2, ax=45, ay=-25 if delta_vnd >= 0 else 25,
        )
        fig_path.add_annotation(
            x=12, y=er_path[-1],
            text=f"Dài hạn: {projected_er:,.0f} ({pct_er_lr:+.2f}%)",
            showarrow=True, arrowhead=2, ax=-45, ay=-25 if delta_vnd >= 0 else 25,
        )

        fig_path.update_layout(
            title=dict(
                text=f"2. Quỹ đạo Phản ứng Tỷ giá qua 12 Tháng (Kịch bản {shock_pct:+.0f}%)<br><sup>Lan tỏa từ tác động tức thời sang cân bằng dài hạn ({delta_vnd:+.1f} VND)</sup>",
                font=dict(size=14)
            ),
            xaxis_title="Thời gian sau cú sốc (Tháng)",
            yaxis_title="Tỷ giá USD/VND (VND)",
            height=430,
            margin=dict(t=80, b=40, l=20, r=20),
            showlegend=False,
        )
        st.plotly_chart(fig_path, use_container_width=True)

    # 4. Đưa đầy đủ Kết quả Mô hình Hồi quy Động ARDL(1,1) vào Dashboard
    st.markdown("---")
    st.markdown("#### 📋 Kết quả Ước lượng Mô hình Hồi quy Động Tỷ giá ARDL(1,1) (Mục 5.3)")

    st.latex(
        r"\Delta \ln(ER_t) = \alpha + 0.2112\,\Delta \ln(ER_{t-1}) - 0.00314\,\Delta DVA_{US,t} - 0.00164\,\Delta DVA_{US,t-1} - 0.0004\,\Delta IRD_t + 0.0008\,\Delta DXY_t - 0.0004\,\Delta FXR_t + 4.92\times 10^{-6}\,\Delta M2_t + 0.0012\,\Delta CPI_t + \varepsilon_t"
    )

    s1, s2, s3, s4 = st.columns(4)
    s1.metric("Mẫu quan sát (OLS)", "N = 200 tháng", "Giai đoạn 2010M01–2026M10")
    s2.metric("Nhân tử Dài hạn (θ_LR)", f"{theta_lr:.5f}", "Có ý nghĩa thống kê 1%")
    s3.metric("Kiểm định Durbin-Watson", "2.067", "Không tự tương quan")
    s4.metric("Kiểm định Jarque-Bera", "p = 0.775", "Phần dư phân phối chuẩn")

    reg_display = REGRESSION_DF.copy()
    reg_display["He_so_str"] = reg_display["He_so"].apply(
        lambda x: f"{x:+.4f}***" if abs(x) >= 0.0001 else f"{x:+.2e}***"
    )
    reg_show = reg_display[["Bien", "He_so_str", "HAC_SE", "z_stat", "p_val", "Y_nghia"]].copy()
    reg_show.columns = [
        "Biến giải thích", "Hệ số ước lượng (β)", "Sai số chuẩn (HAC)",
        "Thống kê z", "Giá trị p", "Ý nghĩa kinh tế"
    ]

    st.dataframe(
        reg_show.style.format({"Sai số chuẩn (HAC)": "{:.6f}", "Thống kê z": "{:+.2f}", "Giá trị p": "{:.3f}"}),
        use_container_width=True,
        hide_index=True,
    )
    st.caption("Ghi chú: *** biểu thị mức ý nghĩa thống kê tại ngưỡng 1%; sai số chuẩn vững HAC (Newey-West).")

    with st.expander("📐 Xem chi tiết công thức quy đổi 3 bước từ Hệ số Hồi quy sang % Biến động Tỷ giá (Phụ lục B)"):
        st.markdown(
            f"1. **Chia mức biến động năm về bình quân tháng ($d_m$):**  \n"
            f"   $$d_m = \\frac{{\\Delta DVA_{{US,\\text{{năm}}}}}}{{12}} = \\frac{{{total_delta_dva_year:+.3f}}}{{12}} = {dm_month:+.4f}\\text{{ tỷ USD/tháng}}$$\n"
            f"2. **Tính Tác động Ngắn hạn (Tháng 1):** Nhân $d_m$ với hệ số tác động tức thời $\\beta_0 = -0,00314$:  \n"
            f"   $$\\Delta\\ln(ER_{{SR}}) = (-0,00314) \\times ({dm_month:+.4f}) = {dln_er_sr:+.5f} \\implies \\%\\Delta ER_{{SR}} = (e^{{{dln_er_sr:+.5f}}} - 1) \\times 100\\% = \\mathbf{{{pct_er_sr:+.2f}\\%}}$$\n"
            f"3. **Tính Tác động Dài hạn (Tích lũy qua độ trễ & quán tính):** Cộng thêm tác động trễ tháng sau ($\\beta_1 = -0,00164$) và chia cho hệ số quán tính tỷ giá ($1 - \\rho = 1 - 0,2112 = 0,7888$) để ra nhân tử dài hạn $\\theta_{{LR}} = -0,00606$:  \n"
            f"   $$\\Delta\\ln(ER_{{LR}}) = (-0,00606) \\times ({dm_month:+.4f}) = {dln_er_lr:+.5f} \\implies \\%\\Delta ER_{{LR}} = (e^{{{dln_er_lr:+.5f}}} - 1) \\times 100\\% = \\mathbf{{{pct_er_lr:+.2f}\\%}}$$"
        )

    st.info(
        "**Hàm ý điều hành từ mô hình:** Kết quả ước lượng phản ánh tính hai mặt của cấu trúc chuỗi cung ứng hiện tại. "
        "Về mặt hấp thụ cú sốc, việc giảm nhập khẩu đầu vào đi kèm khi xuất khẩu sụt giảm giúp thu hẹp mức suy giảm dòng ngoại tệ ròng, "
        "qua đó khiến tác động trực tiếp từ cú sốc thương mại đơn thuần (-10% XK sang Mỹ) lên tỷ giá USD/VND ở mức vừa phải (**+0,20%** trong ngắn hạn và **+0,39%**, tương đương ~100 VND/USD trong dài hạn). "
        "Tuy nhiên, tỷ trọng DVA bình quân thấp cũng đồng nghĩa với biên độ tạo nguồn cung ngoại tệ nội sinh trong nước còn mỏng; "
        "do đó, áp lực tỷ giá có thể gia tăng đáng kể nếu suy giảm xuất khẩu diễn ra đồng thời với đà tăng của chỉ số **DXY** ($z = +9,94$), thu hẹp chênh lệch lãi suất VND–USD hoặc độ trễ điều chỉnh thanh toán nhập khẩu."
    )
