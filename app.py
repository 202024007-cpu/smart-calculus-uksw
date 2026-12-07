import math
import numpy as np
import sympy as sp
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# ==================== KONFIGURASI HALAMAN & IDENTITAS UKSW ====================
st.set_page_config(
    page_title="SMART CALCULUS WITH PYTHON | FKIP UKSW",
    page_icon="∫",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1B365D 0%, #006666 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        color: white;
        margin-bottom: 1.2rem;
    }
    .main-header h1 { margin: 0; font-size: 1.9rem; color: #FFFFFF; }
    .main-header p { margin: 0.3rem 0 0 0; font-size: 0.98rem; color: #E0F2F1; }
    .card-box {
        background-color: #F4F7FA;
        border-left: 5px solid #006666;
        padding: 1rem 1.2rem;
        border-radius: 8px;
        margin-bottom: 0.9rem;
    }
    .stTabs [data-baseweb="tab-list"] { gap: 8px; }
    .stTabs [data-baseweb="tab"] {
        background-color: #F0F4F8;
        border-radius: 6px 6px 0 0;
        padding: 8px 16px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# ==================== SIDEBAR NAVIGASI (15 MENU WAJIB TAS) ====================
with st.sidebar:
    st.markdown("### 🎓 FKIP UKSW SALATIGA")
    st.caption("Program Studi S1 Pendidikan Matematika")
    st.divider()
    menu = st.radio(
        "Navigasi Dashboard (15 Fitur):",
        [
            "1. Home",
            "2. Learning Materials",
            "3. Mathematical Equations",
            "4. Worked Examples",
            "5. Function Explorer",
            "6. Interactive Visualization (2D & 3D)",
            "7. Calculus Simulator",
            "8. Parameter Exploration",
            "9. Numerical Laboratory",
            "10. Python Code",
            "11. Real-Life Applications",
            "12. Practice and Quiz",
            "13. Learning Feedback",
            "14. References",
            "15. About Developer"
        ]
    )
    st.divider()
    st.info("💡 **Alur Belajar:**\nKonsep → Derivasi → Algoritma → Python → Visualisasi → Simulasi → Interpretasi")

# ==================== HELPER SIMBOLIK & NUMERIK ====================
x_sym, y_sym, t_sym = sp.symbols("x y t", real=True)

def safe_lambdify(expr_str, var=x_sym):
    expr = sp.sympify(expr_str)
    fn = sp.lambdify(var, expr, modules=["numpy"])
    return expr, fn

# ==================== MENU 1: HOME ====================
if menu == "1. Home":
    st.markdown("""
    <div class="main-header">
        <h1>∫ SMART CALCULUS WITH PYTHON</h1>
        <p>From Mathematical Theory to Coding, Visualization, and Interactive Learning — S1 Pendidikan Matematika FKIP UKSW</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="card-box"><h4>🧠 Mathematical Thinking</h4><p>Definisi formal, pembuktian teorema, derivasi persamaan analitis, hingga kalkulus peubah banyak dan stokastik.</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card-box"><h4>💻 Computational Thinking</h4><p>Implementasi algoritma dari definisi matematis menggunakan NumPy, SymPy, SciPy, serta analisis galat & konvergensi.</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="card-box"><h4>🏫 Pedagogical Thinking</h4><p>Visualisasi dinamis, simulator interaktif, analisis miskonsepsi siswa, dan evaluasi mandiri untuk calon guru matematika.</p></div>', unsafe_allow_html=True)

    st.subheader("Peta Kurikulum 5 Bagian (30 Bab Terintegrasi)")
    df_kurikulum = pd.DataFrame({
        "Bagian": ["Bagian I", "Bagian II", "Bagian III", "Bagian IV", "Bagian V"],
        "Cakupan Materi": [
            "Fondasi Matematika & Komputasi (Bab 1–5)",
            "Kalkulus Diferensial & Optimasi (Bab 6–11)",
            "Kalkulus Integral & Probabilitas (Bab 12–17)",
            "Kalkulus Lanjut, Multivariabel, Vektor & PDE/Stokastik (Bab 18–25, 30)",
            "Inovasi Pembelajaran, AI & Simulasi Real-Life (Bab 26–29)"
        ],
        "Fokus Komputasi Python": [
            "NumPy, SymPy, Grafik Piecewise, Limit Epsilon-Delta, Diskontinuitas",
            "Garis Sekan-Singgung, Kinematika, Newton-Raphson, Gradient Descent",
            "Jumlah Riemann, Teorema Dasar Kalkulus, Volume Benda Putar, Simpson, PDF/CDF",
            "Deret Taylor, Polar/Batik, Kontur 3D, Gradien/Hessian, Medan Vektor, Black-Scholes",
            "Galeri Visualisasi, Aplikasi Streamlit, Pemodelan Data, Mesin Autograd & Neural Net"
        ]
    })
    st.dataframe(df_kurikulum, use_container_width=True, hide_index=True)

# ==================== MENU 2: LEARNING MATERIALS ====================
elif menu == "2. Learning Materials":
    st.header("📚 Learning Materials (Materi Terstruktur Berdasarkan Topik)")
    bagian = st.selectbox(
        "Pilih Bagian Materi:",
        [
            "Bagian I: Fondasi Matematika & Komputasi (Limit & Kekontinuan)",
            "Bagian II: Kalkulus Diferensial & Optimasi",
            "Bagian III: Kalkulus Integral & Aplikasi",
            "Bagian IV: Kalkulus Lanjut, Multivariabel & Stokastik",
            "Bagian V: Inovasi Pembelajaran & Artificial Intelligence"
        ]
    )
    if "Bagian I" in bagian:
        st.subheader("Limit Fungsi dan Kekontinuan (Bab 1–5)")
        st.write("""
        - **Definisi Formal Limit ($\varepsilon$-$\delta$):** $\lim_{x \\to c} f(x) = L$ jika untuk setiap $\varepsilon > 0$ terdapat $\delta > 0$ sehingga $0 < |x - c| < \delta \implies |f(x) - L| < \varepsilon$.
        - **Syarat Kekontinuan di $x = c$:** (1) $f(c)$ terdefinisi, (2) $\lim_{x \\to c} f(x)$ ada, dan (3) $\lim_{x \\to c} f(x) = f(c)$.
        - **Strategi Pedagogis:** Gunakan grafik dengan titik berlubang (*hollow circle*) untuk membedakan nilai limit dengan nilai fungsi pada diskontinuitas terhapuskan seperti $f(x) = \\frac{\sin x}{x}$ di $x = 0$.
        """)
    elif "Bagian II" in bagian:
        st.subheader("Turunan, Metode Numerik & Optimasi (Bab 6–11)")
        st.write("""
        - **Definisi Turunan:** $f'(x) = \lim_{h \\to 0} \\frac{f(x+h) - f(x)}{h}$ sebagai limit gradien garis sekan menjadi garis singgung.
        - **Metode Newton-Raphson:** Iterasi pencarian akar $x_{n+1} = x_n - \\frac{f(x_n)}{f'(x_n)}$ dengan laju konvergensi kuadratik.
        - **Gradient Descent:** Pembaruan parameter $\\theta_{k+1} = \\theta_k - \eta \\nabla L(\\theta_k)$ menuju minimum fungsi kerugian (*loss function*).
        """)
    elif "Bagian III" in bagian:
        st.subheader("Integral Tentu, Teknik Integrasi & Probabilitas (Bab 12–17)")
        st.write("""
        - **Jumlah Riemann:** $\int_a^b f(x)\,dx = \lim_{n \\to \infty} \sum_{i=1}^n f(x_i^*) \Delta x$ dengan $\Delta x = \\frac{b-a}{n}$.
        - **Teorema Fundamental Kalkulus:** $\int_a^b f(x)\,dx = F(b) - F(a)$ dengan $F'(x) = f(x)$.
        - **Integrasi Numerik & Probabilitas:** Kaidah Trapesium ($O(h^2)$), Kaidah Simpson 1/3 ($O(h^4)$), serta perhitungan peluang $\mathbb{P}(a \le X \le b) = \int_a^b f_X(x)\,dx$.
        """)
    elif "Bagian IV" in bagian:
        st.subheader("Deret Taylor, Multivariabel, Kalkulus Vektor & Stokastik (Bab 18–25, 30)")
        st.write("""
        - **Polinom Taylor:** $P_n(x) = \sum_{k=0}^n \\frac{f^{(k)}(a)}{k!}(x-a)^k$ untuk aproksimasi lokal fungsi transenden.
        - **Kalkulus Peubah Banyak & Vektor:** Vektor gradien $\\nabla f$, matriks Hessian $H_f$, divergensi $\\nabla \cdot \mathbf{F}$, dan rotasi $\\nabla \\times \mathbf{F}$.
        - **Kalkulus Stokastik (Bab 30):** Proses Wiener dengan variasi kuadratik $(dW_t)^2 = dt$, Lemma Itô, serta PDE Black-Scholes untuk penilaian opsi Eropa.
        """)
    else:
        st.subheader("Kalkulus dalam Artificial Intelligence & Pemodelan Nyata (Bab 26–29)")
        st.write("""
        - **Backpropagation & Autograd:** Penerapan Aturan Rantai multivariabel pada graf komputasi untuk melatih jaringan saraf tiruan (*Neural Networks*).
        - **Optimasi Adaptif (Adam):** Kombinasi momentum orde pertama dan adaptasi laju belajar orde kedua untuk melatih model AI modern.
        """)

# ==================== MENU 3: MATHEMATICAL EQUATIONS ====================
elif menu == "3. Mathematical Equations":
    st.header("📐 Mathematical Equations (Katalog Teorema & Persamaan Fundamental)")
    tabs = st.tabs(["Limit & Turunan", "Integral & Deret", "Multivariabel & Vektor", "Stokastik & AI"])

    with tabs[0]:
        st.markdown("**1. Definisi Turunan (Limit Kuosien Diferensi)**")
        st.latex(r"f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}")
        st.markdown("**2. Aturan Rantai (Chain Rule)**")
        st.latex(r"\frac{d}{dx}[f(g(x))] = f'(g(x)) \cdot g'(x)")
        st.markdown("**3. Iterasi Metode Newton-Raphson**")
        st.latex(r"x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}, \quad f'(x_n) \neq 0")

    with tabs[1]:
        st.markdown("**1. Teorema Fundamental Kalkulus Bagian II**")
        st.latex(r"\int_a^b f(x)\,dx = F(b) - F(a), \quad \text{dengan } F'(x) = f(x)")
        st.markdown("**2. Kaidah Integrasi Numerik Simpson 1/3**")
        st.latex(r"\int_a^b f(x)\,dx \approx \frac{h}{3}\left[f(x_0) + 4\sum_{i\text{ ganjil}} f(x_i) + 2\sum_{i\text{ genap}} f(x_i) + f(x_n)\right]")
        st.markdown("**3. Ekspansi Deret Taylor di Sekitar x = a**")
        st.latex(r"f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x - a)^n")

    with tabs[2]:
        st.markdown("**1. Vektor Gradien dan Turunan Berarah**")
        st.latex(r"\nabla f(x,y,z) = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}\right), \quad D_{\mathbf{u}}f = \nabla f \cdot \mathbf{u}")
        st.markdown("**2. Teorema Divergensi Gauss**")
        st.latex(r"\iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E (\nabla \cdot \mathbf{F})\,dV")

    with tabs[3]:
        st.markdown("**1. Lemma Itô (Kalkulus Stokastik)**")
        st.latex(r"df(t, X_t) = \left(\frac{\partial f}{\partial t} + \mu \frac{\partial f}{\partial x} + \frac{1}{2}\sigma^2 \frac{\partial^2 f}{\partial x^2}\right)dt + \sigma \frac{\partial f}{\partial x}\,dW_t")
        st.markdown("**2. Persamaan Diferensial Parsial Black-Scholes**")
        st.latex(r"\frac{\partial V}{\partial t} + \frac{1}{2}\sigma^2 S^2 \frac{\partial^2 V}{\partial S^2} + r S \frac{\partial V}{\partial S} - r V = 0")
        st.markdown("**3. Pembaruan Gradient Descent pada Jaringan Saraf**")
        st.latex(r"\mathbf{w}^{(t+1)} = \mathbf{w}^{(t)} - \eta \nabla_{\mathbf{w}} \mathcal{L}(\mathbf{w}^{(t)})")

# ==================== MENU 4: WORKED EXAMPLES ====================
elif menu == "4. Worked Examples":
    st.header("✍️ Worked Examples (Contoh Soal & Penyelesaian Bertahap)")
    contoh = st.selectbox(
        "Pilih Studi Kasus Penyelesaian Bertahap:",
        [
            "Contoh 1: Optimasi Kotak Tanpa Tutup (Turunan Pertama & Kedua)",
            "Contoh 2: Luas Daerah & Volume Benda Putar (Metode Cakram)",
            "Contoh 3: Optimasi Terkendala Pengali Lagrange (Multivariabel)",
            "Contoh 4: Penilaian Harga Opsi Call Eropa (Black-Scholes Analitis)"
        ]
    )
    if "Contoh 1" in contoh:
        st.markdown("**Soal:** Selembar karton persegi berukuran $12\\text{ cm} \\times 12\\text{ cm}$ dipotong keempat sudutnya sebesar $x \\times x$ lalu dilipat menjadi kotak tanpa tutup. Tentukan nilai $x$ agar volume kotak maksimum.")
        with st.expander("Lihat Langkah 1: Pemodelan Fungsi Volume", expanded=True):
            st.latex(r"V(x) = x(12 - 2x)^2 = 4x^3 - 48x^2 + 144x, \quad x \in (0, 6)")
        with st.expander("Lihat Langkah 2: Titik Kritis (Turunan Pertama = 0)", expanded=True):
            st.latex(r"V'(x) = 12x^2 - 96x + 144 = 12(x - 2)(x - 6) = 0 \implies x = 2\text{ cm}")
        with st.expander("Lihat Langkah 3: Uji Turunan Kedua & Kesimpulan", expanded=True):
            st.latex(r"V''(x) = 24x - 96 \implies V''(2) = -48 < 0 \text{ (Maksimum Lokal)}")
            st.success("Jadi, volume maksimum tercapai saat x = 2 cm dengan V(2) = 2 × 8² = 128 cm³.")

    elif "Contoh 2" in contoh:
        st.markdown("**Soal:** Hitung volume benda putar yang terbentuk jika daerah di bawah kurva $y = \\sqrt{x}$ pada interval $[0, 4]$ diputar mengelilingi sumbu-$x$.")
        with st.expander("Lihat Penyelesaian Integral Metode Cakram", expanded=True):
            st.latex(r"V = \pi \int_0^4 [f(x)]^2\,dx = \pi \int_0^4 (\sqrt{x})^2\,dx = \pi \int_0^4 x\,dx = \pi \left[\frac{1}{2}x^2\right]_0^4 = 8\pi \approx 25,1327\text{ satuan volume}")

    elif "Contoh 3" in contoh:
        st.markdown("**Soal:** Maksimumkan fungsi $f(x, y) = xy$ dengan kendala keliling $g(x, y) = 2x + 2y - 40 = 0$.")
        with st.expander("Lihat Penyelesaian Pengali Lagrange ∇f = λ∇g", expanded=True):
            st.latex(r"\nabla f = (y, x) = \lambda (2, 2) \implies y = 2\lambda \text{ dan } x = 2\lambda \implies x = y")
            st.latex(r"2x + 2x = 40 \implies x = 10, \; y = 10 \implies f_{\max}(10, 10) = 100")

    else:
        st.markdown("**Soal:** Hitung harga opsi Call Eropa dengan $S_0 = 100$, $K = 100$, $T = 1$ tahun, suku bunga bebas risiko $r = 5\%$, dan volatilitas $\sigma = 25\%$.")
        with st.expander("Lihat Penyelesaian Rumus Black-Scholes", expanded=True):
            st.latex(r"d_1 = \frac{\ln(100/100) + (0,05 + 0,5(0,25)^2)(1)}{0,25\sqrt{1}} = 0,3250, \quad d_2 = 0,3250 - 0,25 = 0,0750")
            st.latex(r"C = 100\,\Phi(0,3250) - 100 e^{-0,05}\,\Phi(0,0750) = 100(0,6274) - 95,1229(0,5299) \approx 12,3360")

# ==================== MENU 5: FUNCTION EXPLORER ====================
elif menu == "5. Function Explorer":
    st.header("🔍 Function Explorer (Analisis Simbolik & Grafik Otomatis)")
    col_in1, col_in2, col_in3 = st.columns([2, 1, 1])
    with col_in1:
        expr_input = st.text_input("Masukkan fungsi f(x) (sintaks Python/SymPy):", value="x**3 - 3*x + 1")
    with col_in2:
        xmin = st.number_input("Batas bawah x:", value=-3.0)
    with col_in3:
        xmax = st.number_input("Batas atas x:", value=3.0)

    try:
        expr, fn = safe_lambdify(expr_input, x_sym)
        d1_expr = sp.diff(expr, x_sym)
        d2_expr = sp.diff(expr, x_sym, 2)
        int_expr = sp.integrate(expr, x_sym)

        c1, c2, c3 = st.columns(3)
        c1.info(f"**Turunan Pertama f'(x):**\n\n$${sp.latex(d1_expr)}$$")
        c2.info(f"**Turunan Kedua f''(x):**\n\n$${sp.latex(d2_expr)}$$")
        c3.info(f"**Antiturunan ∫f(x)dx:**\n\n$${sp.latex(int_expr)} + C$$")

        xs = np.linspace(xmin, xmax, 500)
        ys = np.array(fn(xs), dtype=float)
        d1_fn = sp.lambdify(x_sym, d1_expr, "numpy")
        ys_d1 = np.broadcast_to(np.array(d1_fn(xs), dtype=float), xs.shape)

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=xs, y=ys, mode="lines", name="f(x)", line=dict(color="#1B365D", width=3)))
        fig.add_trace(go.Scatter(x=xs, y=ys_d1, mode="lines", name="f'(x)", line=dict(color="#006666", width=2, dash="dash")))
        fig.update_layout(title=f"Visualisasi f(x) = {expr_input} dan Turunannya", xaxis_title="x", yaxis_title="Nilai", height=430, template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Ekspresi fungsi tidak valid: {e}")

# ==================== MENU 6: INTERACTIVE VISUALIZATION (2D & 3D) ====================
elif menu == "6. Interactive Visualization (2D & 3D)":
    st.header("🎨 Interactive Visualization (Grafik 2D Polar/Batik & Permukaan 3D)")
    viz_mode = st.radio("Pilih Mode Visualisasi:", ["Permukaan 3D & Gradien Multivariabel", "Seni Matematika & Motif Batik Polar 2D"], horizontal=True)

    if viz_mode == "Permukaan 3D & Gradien Multivariabel":
        surf_type = st.selectbox("Pilih Fungsi Dua Peubah z = f(x, y):", ["Gelombang Gaussian: sin(x)*cos(y)", "Pelana Kuda (Saddle): x^2 - y^2", "Paraboloid Eliptik: x^2 + y^2"])
        grid_n = st.slider("Resolusi Grid:", 25, 80, 45)
        u = np.linspace(-3, 3, grid_n)
        X, Y = np.meshgrid(u, u)
        if "Gaussian" in surf_type:
            Z = np.sin(X) * np.cos(Y)
        elif "Pelana" in surf_type:
            Z = X**2 - Y**2
        else:
            Z = X**2 + Y**2

        fig3d = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale="Tealgrn")])
        fig3d.update_layout(title=f"Permukaan 3D: {surf_type}", scene=dict(xaxis_title="x", yaxis_title="y", zaxis_title="z"), height=500)
        st.plotly_chart(fig3d, use_container_width=True)
    else:
        col_p1, col_p2, col_p3 = st.columns(3)
        k_petal = col_p1.slider("Jumlah Kelopak (k):", 2, 16, 8)
        amp_mod = col_p2.slider("Modulasi Harmonik:", 0.0, 1.0, 0.35, 0.05)
        rot_deg = col_p3.slider("Sudut Rotasi (derajat):", 0, 180, 0, 5)

        theta = np.linspace(0, 2 * np.pi, 1000)
        r_polar = 1.0 + amp_mod * np.cos(k_petal * (theta + np.radians(rot_deg))) + 0.15 * np.sin(2 * k_petal * theta)
        x_p = r_polar * np.cos(theta)
        y_p = r_polar * np.sin(theta)

        fig_pol = go.Figure()
        fig_pol.add_trace(go.Scatter(x=x_p, y=y_p, mode="lines", fill="toself", fillcolor="rgba(0,102,102,0.18)", line=dict(color="#1B365D", width=2.5)))
        fig_pol.update_layout(title="Generator Motif Batik Geometris Berbasis Persamaan Polar", xaxis=dict(scaleanchor="x", scaleratio=1), height=470, template="plotly_white")
        st.plotly_chart(fig_pol, use_container_width=True)

# ==================== MENU 7: CALCULUS SIMULATOR ====================
elif menu == "7. Calculus Simulator":
    st.header("⚙️ Calculus Simulator (Garis Sekan → Singgung & Jumlah Riemann)")
    sim_tab1, sim_tab2 = st.tabs(["Simulator Turunan (Garis Sekan → Singgung)", "Simulator Integral (Jumlah Riemann)"])

    with sim_tab1:
        x0 = st.slider("Titik Singgung x₀:", -2.0, 2.5, 1.0, 0.1)
        h_val = st.slider("Langkah Jarak h (geser mendekati 0):", 0.01, 2.0, 1.0, 0.01)
        f_tan = lambda v: v**2
        m_sec = (f_tan(x0 + h_val) - f_tan(x0)) / h_val
        m_tan = 2 * x0

        xs = np.linspace(-2.5, 3.5, 300)
        fig_s = go.Figure()
        fig_s.add_trace(go.Scatter(x=xs, y=f_tan(xs), name="f(x) = x²", line=dict(color="#1B365D", width=3)))
        fig_s.add_trace(go.Scatter(x=xs, y=f_tan(x0) + m_tan * (xs - x0), name=f"Garis Singgung (m = {m_tan:.2f})", line=dict(color="#006666", width=2.2)))
        fig_s.add_trace(go.Scatter(x=xs, y=f_tan(x0) + m_sec * (xs - x0), name=f"Garis Sekan (m = {m_sec:.4f})", line=dict(color="#B22222", dash="dash")))
        fig_s.add_trace(go.Scatter(x=[x0, x0 + h_val], y=[f_tan(x0), f_tan(x0 + h_val)], mode="markers", name="Titik Sekan", marker=dict(size=9, color="#B22222")))
        fig_s.update_layout(title=f"Konvergensi Gradien: |m_sekan - m_singgung| = {abs(m_sec - m_tan):.4f}", height=420, template="plotly_white")
        st.plotly_chart(fig_s, use_container_width=True)

    with sim_tab2:
        n_part = st.slider("Jumlah Partisi Persegi Panjang (n):", 4, 100, 12)
        metode_r = st.selectbox("Metode Titik Sampel Riemann:", ["Riemann Kiri", "Riemann Tengah", "Riemann Kanan"])
        a_r, b_r = 0.0, 2.0
        dx_r = (b_r - a_r) / n_part
        x_edges = np.linspace(a_r, b_r, n_part + 1)
        if metode_r == "Riemann Kiri":
            x_pts = x_edges[:-1]
        elif metode_r == "Riemann Kanan":
            x_pts = x_edges[1:]
        else:
            x_pts = 0.5 * (x_edges[:-1] + x_edges[1:])

        heights = x_pts**2
        approx_int = np.sum(heights * dx_r)
        exact_int = 8.0 / 3.0

        fig_r = go.Figure()
        fig_r.add_trace(go.Bar(x=0.5*(x_edges[:-1]+x_edges[1:]), y=heights, width=dx_r, name="Partisi Riemann", marker_color="rgba(0,102,102,0.35)", marker_line_color="#006666", marker_line_width=1.2))
        x_smooth = np.linspace(a_r, b_r, 200)
        fig_r.add_trace(go.Scatter(x=x_smooth, y=x_smooth**2, name="f(x) = x²", line=dict(color="#1B365D", width=3)))
        fig_r.update_layout(title=f"Aproksimasi = {approx_int:.5f} | Eksak = {exact_int:.5f} | Galat = {abs(exact_int - approx_int):.5f}", height=420, template="plotly_white")
        st.plotly_chart(fig_r, use_container_width=True)

# ==================== MENU 8: PARAMETER EXPLORATION ====================
elif menu == "8. Parameter Exploration":
    st.header("🎚️ Parameter Exploration (Polinom Taylor & Sensitivitas Gelombang)")
    st.write("Eksplorasi pengaruh derajat polinom Taylor $P_n(x)$ terhadap ketelitian aproksimasi fungsi $\sin(x)$ di sekitar $a = 0$:")
    deg_n = st.slider("Derajat Polinom Taylor (n):", 1, 15, 5, step=2)
    x_eval = st.slider("Titik Evaluasi x (radian):", -4.0, 4.0, 2.0, 0.1)

    xs = np.linspace(-2 * np.pi, 2 * np.pi, 400)
    y_exact = np.sin(xs)
    y_taylor = np.zeros_like(xs)
    val_taylor_pt = 0.0
    for k in range(deg_n + 1):
        if k % 2 == 1:
            sign = (-1)**((k - 1) // 2)
            term = sign * (xs**k) / math.factorial(k)
            y_taylor += term
            val_taylor_pt += sign * (x_eval**k) / math.factorial(k)

    c1, c2, c3 = st.columns(3)
    c1.metric("Nilai Eksak sin(x)", f"{math.sin(x_eval):.6f}")
    c2.metric(f"Aproksimasi P_{deg_n}(x)", f"{val_taylor_pt:.6f}")
    c3.metric("Galat Mutlak |E_n(x)|", f"{abs(math.sin(x_eval) - val_taylor_pt):.2e}")

    fig_t = go.Figure()
    fig_t.add_trace(go.Scatter(x=xs, y=y_exact, name="sin(x) Eksak", line=dict(color="#1B365D", width=3)))
    fig_t.add_trace(go.Scatter(x=xs, y=y_taylor, name=f"Polinom Taylor Derajat {deg_n}", line=dict(color="#B22222", width=2.3, dash="dash")))
    fig_t.update_layout(yaxis=dict(range=[-2.5, 2.5]), height=420, template="plotly_white")
    st.plotly_chart(fig_t, use_container_width=True)

# ==================== MENU 9: NUMERICAL LABORATORY ====================
elif menu == "9. Numerical Laboratory":
    st.header("🔬 Numerical Laboratory (Perbandingan Metode & Analisis Konvergensi)")
    st.subheader("Eksperimen Integrasi Numerik: $\int_0^{\pi} \sin(x)\,dx = 2$")
    n_grid = [4, 8, 16, 32, 64, 128]
    rows = []
    for n in n_grid:
        h = np.pi / n
        xs = np.linspace(0, np.pi, n + 1)
        ys = np.sin(xs)
        trap = (h / 2.0) * (ys[0] + 2.0 * np.sum(ys[1:-1]) + ys[-1])
        simp = (h / 3.0) * (ys[0] + 4.0 * np.sum(ys[1:-1:2]) + 2.0 * np.sum(ys[2:-2:2]) + ys[-1])
        rows.append({
            "Partisi (n)": n,
            "Ukuran Langkah (h)": round(h, 5),
            "Trapesium": round(trap, 8),
            "Galat Trapesium": abs(2.0 - trap),
            "Simpson 1/3": round(simp, 8),
            "Galat Simpson 1/3": abs(2.0 - simp)
        })
    df_lab = pd.DataFrame(rows)
    st.dataframe(df_lab, use_container_width=True, hide_index=True)

    fig_err = go.Figure()
    fig_err.add_trace(go.Scatter(x=df_lab["Partisi (n)"], y=df_lab["Galat Trapesium"], mode="lines+markers", name="Galat Trapesium O(h²)"))
    fig_err.add_trace(go.Scatter(x=df_lab["Partisi (n)"], y=df_lab["Galat Simpson 1/3"], mode="lines+markers", name="Galat Simpson 1/3 O(h⁴)"))
    fig_err.update_layout(title="Kurva Laju Konvergensi Galat (Skala Log-Log)", xaxis_type="log", yaxis_type="log", xaxis_title="Jumlah Partisi (n)", yaxis_title="Galat Mutlak", height=400, template="plotly_white")
    st.plotly_chart(fig_err, use_container_width=True)

# ==================== MENU 10: PYTHON CODE ====================
elif menu == "10. Python Code":
    st.header("💻 Python Code (Repositori Algoritma dari Definisi Matematis)")
    topik_kode = st.selectbox(
        "Pilih Algoritma Python untuk Dipelajari:",
        [
            "1. Metode Newton-Raphson dari Nol (Bab 10)",
            "2. Gradient Descent Multivariabel (Bab 11 & 29)",
            "3. Penilaian Opsi Black-Scholes & Simulasi Monte Carlo (Bab 30)"
        ]
    )
    if "Newton-Raphson" in topik_kode:
        st.code(
            "import math\n\n"
            "def newton_raphson(f, df, x0, tol=1e-10, max_iter=50):\n"
            "    x = x0\n"
            "    for k in range(1, max_iter + 1):\n"
            "        fx = f(x)\n"
            "        dfx = df(x)\n"
            "        if abs(dfx) < 1e-14:\n"
            "            raise ValueError('Turunan mendekati nol!')\n"
            "        x_next = x - fx / dfx\n"
            "        if abs(x_next - x) < tol:\n"
            "            return x_next, k\n"
            "        x = x_next\n"
            "    return x, max_iter\n\n"
            "akar, iterasi = newton_raphson(lambda x: x**3 - 2*x - 5, lambda x: 3*x**2 - 2, x0=2.0)\n"
            "print(f'Akar persamaan = {akar:.10f} ditemukan dalam {iterasi} iterasi')",
            language="python"
        )
    elif "Gradient Descent" in topik_kode:
        st.code(
            "import numpy as np\n\n"
            "# Minimisasi fungsi f(x, y) = (x - 2)^2 + 3*(y + 1)^2\n"
            "def grad_f(theta):\n"
            "    x, y = theta\n"
            "    return np.array([2.0 * (x - 2.0), 6.0 * (y + 1.0)])\n\n"
            "theta = np.array([-4.0, 5.0])\n"
            "lr = 0.1\n"
            "for step in range(40):\n"
            "    theta = theta - lr * grad_f(theta)\n"
            "print('Titik minimum konvergen ke:', np.round(theta, 6))",
            language="python"
        )
    else:
        st.code(
            "import math\n\n"
            "def norm_cdf(x):\n"
            "    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))\n\n"
            "def black_scholes_call(S, K, T, r, sigma):\n"
            "    d1 = (math.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))\n"
            "    d2 = d1 - sigma * math.sqrt(T)\n"
            "    return S * norm_cdf(d1) - K * math.exp(-r * T) * norm_cdf(d2)\n\n"
            "print('Harga Call Eropa:', round(black_scholes_call(100, 100, 1.0, 0.05, 0.25), 6))",
            language="python"
        )

# ==================== MENU 11: REAL-LIFE APPLICATIONS ====================
elif menu == "11. Real-Life Applications":
    st.header("🌍 Real-Life Applications (Simulasi Terapan Lintas Bidang)")
    app_choice = st.selectbox("Pilih Simulasi Dunia Nyata:", ["1. Gerak Parabola (Kinematika & Turunan)", "2. Pertumbuhan Populasi Logistik (Persamaan Diferensial)", "3. Keuangan Kuantitatif: Harga Opsi Black-Scholes"])

    if "Gerak Parabola" in app_choice:
        c1, c2 = st.columns(2)
        v0 = c1.slider("Kecepatan Awal v₀ (m/s):", 10.0, 60.0, 30.0)
        sudut = c2.slider("Sudut Elevasi θ (derajat):", 15, 75, 45)
        g = 9.8
        rad = np.radians(sudut)
        t_max = 2 * v0 * np.sin(rad) / g
        t_arr = np.linspace(0, t_max, 200)
        x_pos = v0 * np.cos(rad) * t_arr
        y_pos = v0 * np.sin(rad) * t_arr - 0.5 * g * t_arr**2

        st.success(f"Jarak Terjauh: {np.max(x_pos):.2f} m | Tinggi Maksimum: {np.max(y_pos):.2f} m | Waktu Terbang: {t_max:.2f} detik")
        fig_p = go.Figure(go.Scatter(x=x_pos, y=y_pos, mode="lines", line=dict(color="#1B365D", width=3)))
        fig_p.update_layout(title="Lintasan Gerak Peluru r(t) = (x(t), y(t))", xaxis_title="Jarak Horizontal (m)", yaxis_title="Ketinggian (m)", height=400, template="plotly_white")
        st.plotly_chart(fig_p, use_container_width=True)

    elif "Logistik" in app_choice:
        c1, c2 = st.columns(2)
        r_grow = c1.slider("Laju Pertumbuhan Intrinsik (r):", 0.1, 1.5, 0.5, 0.05)
        k_cap = c2.slider("Daya Dukung Lingkungan (K):", 500, 5000, 1000, 100)
        P0 = 50.0
        t_pop = np.linspace(0, 15, 200)
        P_t = k_cap / (1.0 + ((k_cap - P0) / P0) * np.exp(-r_grow * t_pop))
        fig_pop = go.Figure(go.Scatter(x=t_pop, y=P_t, mode="lines", line=dict(color="#006666", width=3)))
        fig_pop.add_hline(y=k_cap, line_dash="dash", line_color="red", annotation_text="Daya Dukung K")
        fig_pop.update_layout(title="Solusi Persamaan Diferensial Logistik dP/dt = rP(1 - P/K)", xaxis_title="Waktu (t)", yaxis_title="Populasi P(t)", height=400, template="plotly_white")
        st.plotly_chart(fig_pop, use_container_width=True)

    else:
        c1, c2, c3 = st.columns(3)
        S_val = c1.slider("Harga Saham Saat Ini (S):", 60.0, 140.0, 100.0)
        K_val = c2.slider("Harga Kesepakatan (K):", 70.0, 130.0, 100.0)
        sig_val = c3.slider("Volatilitas Tahunan (σ):", 0.10, 0.60, 0.25, 0.05)
        T_val, r_val = 1.0, 0.05
        d1 = (math.log(S_val / K_val) + (r_val + 0.5 * sig_val**2) * T_val) / (sig_val * math.sqrt(T_val))
        d2 = d1 - sig_val * math.sqrt(T_val)
        call_p = S_val * 0.5 * (1 + math.erf(d1 / math.sqrt(2))) - K_val * math.exp(-r_val * T_val) * 0.5 * (1 + math.erf(d2 / math.sqrt(2)))
        st.metric("Harga Wajar Opsi Call Eropa C(S, t)", f"${call_p:.4f}")

# ==================== MENU 12: PRACTICE AND QUIZ ====================
elif menu == "12. Practice and Quiz":
    st.header("📝 Practice and Quiz (Evaluasi Pemahaman Interaktif)")
    with st.form("quiz_form"):
        q1 = st.radio("1. Nilai dari lim(x → 0) (sin 3x) / x adalah:", ["0", "1", "3", "Tidak ada"])
        q2 = st.radio("2. Jika f(x) = x³ · e^(2x), maka turunan pertamanya f'(x) adalah:", ["3x² · e^(2x)", "x² e^(2x) (3 + 2x)", "6x² e^(2x)", "2x³ e^(2x)"])
        q3 = st.radio("3. Dalam kalkulus stokastik Itô, nilai (dW_t)² sama dengan:", ["0", "dt", "2 W_t dt", "dt²"])
        submitted = st.form_submit_button("Periksa Jawaban Saya")

    if submitted:
        skor = 0
        hasil = []
        if q1 == "3":
            skor += 1
            hasil.append(("✅ Soal 1 Benar!", "Dengan substitusi u = 3x, lim(x→0) 3·(sin 3x)/(3x) = 3(1) = 3."))
        else:
            hasil.append(("❌ Soal 1 Kurang Tepat.", "Ingat teorema limit trigonometri: lim(x→0) sin(ax)/x = a = 3."))

        if q2 == "x² e^(2x) (3 + 2x)":
            skor += 1
            hasil.append(("✅ Soal 2 Benar!", "Gunakan aturan hasil kali: (3x²)e^(2x) + x³(2e^(2x)) = x²e^(2x)(3 + 2x)."))
        else:
            hasil.append(("❌ Soal 2 Kurang Tepat.", "Terapkan aturan perkalian (u·v)' = u'v + uv' dan aturan rantai pada e^(2x)."))

        if q3 == "dt":
            skor += 1
            hasil.append(("✅ Soal 3 Benar!", "Variasi kuadratik gerak Brown menyebabkan (dW_t)² = dt (dasar Lemma Itô)."))
        else:
            hasil.append(("❌ Soal 3 Kurang Tepat.", "Berbeda dengan kalkulus klasik, fluktuasi kuadratik gerak Brown menghasilkan (dW_t)² = dt."))

        st.session_state["quiz_score"] = skor
        st.session_state["quiz_details"] = hasil
        st.success(f"Skor Anda: {skor} / 3 ({round(skor/3*100)}%) — Buka menu '13. Learning Feedback' untuk analisis diagnostik!")

# ==================== MENU 13: LEARNING FEEDBACK ====================
elif menu == "13. Learning Feedback":
    st.header("💡 Learning Feedback (Umpan Balik Diagnostik Pembelajaran)")
    if "quiz_details" not in st.session_state:
        st.warning("Anda belum mengerjakan kuis pada menu '12. Practice and Quiz'. Silakan kerjakan kuis terlebih dahulu untuk mendapatkan umpan balik personal.")
    else:
        skor = st.session_state["quiz_score"]
        st.metric("Capaian Evaluasi Terakhir", f"{skor} / 3 Soal Benar")
        for status, penjelasan in st.session_state["quiz_details"]:
            st.markdown(f'<div class="card-box"><strong>{status}</strong><br>{penjelasan}</div>', unsafe_allow_html=True)

        if skor == 3:
            st.balloons()
            st.success("Rekomendasi Belajar: Penguasaan konsep sangat baik! Lanjutkan eksplorasi ke pemecah PDE Crank-Nicolson dan jaringan saraf tiruan di Bab 29–30.")
        else:
            st.info("Rekomendasi Belajar: Tinjau kembali menu '3. Mathematical Equations' dan '7. Calculus Simulator' pada topik yang masih keliru.")

# ==================== MENU 14: REFERENCES ====================
elif menu == "14. References":
    st.header("📖 References (Daftar Pustaka & Sumber Pengembangan)")
    st.markdown("""
    1. **Stewart, J., Clegg, D. K., & Watson, S. (2020).** *Calculus: Early Transcendentals* (9th ed.). Cengage Learning.
    2. **Strang, G., & Herman, E. (2016).** *Calculus Volume 1, 2, & 3*. OpenStax, Rice University. (`https://openstax.org/subjects/math`)
    3. **Hass, J., Heil, C., & Weir, M. D. (2018).** *Thomas' Calculus* (14th ed.). Pearson.
    4. **Burden, R. L., Faires, J. D., & Burden, A. M. (2016).** *Numerical Analysis* (10th ed.). Cengage Learning.
    5. **Hull, J. C. (2022).** *Options, Futures, and Other Derivatives* (11th ed.). Pearson.
    6. **Goodfellow, I., Bengio, Y., & Courville, A. (2016).** *Deep Learning*. MIT Press.
    7. **Dokumentasi Pustaka Python:** NumPy (`numpy.org`), SymPy (`sympy.org`), SciPy (`scipy.org`), Plotly (`plotly.com`), dan Streamlit (`streamlit.io`).
    """)

# ==================== MENU 15: ABOUT DEVELOPER ====================
elif menu == "15. About Developer":
    st.header("👨‍💻 About Developer (Identitas Pengembang)")
    st.markdown("""
    <div class="card-box">
        <h3>Pengembang Aplikasi: SMART CALCULUS WITH PYTHON</h3>
        <ul>
            <li><strong>Nama Mahasiswa:</strong> [Isi Nama Lengkap Anda]</li>
            <li><strong>NIM:</strong> [Isi NIM Anda]</li>
            <li><strong>Program Studi:</strong> S1 Pendidikan Matematika</li>
            <li><strong>Fakultas:</strong> Fakultas Keguruan dan Ilmu Pendidikan (FKIP)</li>
            <li><strong>Institusi:</strong> Universitas Kristen Satya Wacana (UKSW), Salatiga</li>
            <li><strong>Mata Kuliah:</strong> Tes Akhir Semester (TAS) — Pengembangan Smart Calculus with Python</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    st.write("Aplikasi ini dikembangkan sebagai media pembelajaran interaktif yang memadukan penalaran matematis formal, komputasi ilmiah Python, visualisasi dinamis 2D/3D, serta inovasi pedagogik bagi calon pendidik matematika.")
