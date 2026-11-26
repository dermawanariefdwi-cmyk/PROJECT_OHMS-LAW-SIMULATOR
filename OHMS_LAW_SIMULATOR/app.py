from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
import numpy as np
import pandas as pd
import plotly.graph_objects as go

ROOT = Path(__file__).parent
CSS_DIR = ROOT / "assets" / "css"
JS_DIR = ROOT / "assets" / "js"

PAGES = [
    "Dashboard",
    "Kalkulator Hukum Ohm",
    "Simulasi Rangkaian 3D",
    "Grafik dan Analisis",
    "Laboratorium Virtual",
    "Materi Pembelajaran",
    "Tentang Project",
]

st.set_page_config(
    page_title="OHM'S LAW SIMULATOR | 3D Electric Universe",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# NAVIGASI AMAN
# Widget radio menggunakan key tersendiri. Halaman aktif disimpan di
# current_page agar tombol Dashboard tidak mengubah state widget yang sudah
# dibuat pada proses rerun yang sama.
# -----------------------------------------------------------------------------
if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"
if "nav_selection" not in st.session_state:
    st.session_state.nav_selection = st.session_state.current_page


def _sync_page_from_sidebar():
    st.session_state.current_page = st.session_state.nav_selection


def _go_to_page(target):
    st.session_state.current_page = target
    st.session_state.nav_selection = target


def load_styles():
    for filename in ("style.css", "animations.css"):
        path = CSS_DIR / filename
        if path.exists():
            st.markdown(
                f"<style>{path.read_text(encoding='utf-8')}</style>",
                unsafe_allow_html=True,
            )


load_styles()


def header(eyebrow, title, subtitle=""):
    st.markdown(
        f'<div class="page-heading"><div class="eyebrow">{eyebrow}</div>'
        f"<h1>{title}</h1><p>{subtitle}</p></div>",
        unsafe_allow_html=True,
    )


def metric_card(label, value, unit, symbol, accent="cyan"):
    st.markdown(
        f'<div class="metric-card {accent}"><div class="metric-symbol">{symbol}</div>'
        f'<div class="metric-label">{label}</div><div class="metric-value">{value}</div>'
        f'<div class="metric-unit">{unit}</div></div>',
        unsafe_allow_html=True,
    )


def circuit_view(voltage=12.0, resistance=6.0, current=2.0, height=390):
    js_path = JS_DIR / "circuit.js"
    js = js_path.read_text(encoding="utf-8") if js_path.exists() else ""
    html = f"""
    <!DOCTYPE html><html><head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
      html,body{{margin:0;background:transparent;overflow:hidden;font-family:Arial,sans-serif}}
      #scene{{width:100%;height:{height}px;position:relative}}
      .scene-label{{position:absolute;left:18px;top:15px;color:#9db9d5;font-size:11px;letter-spacing:2px;z-index:2}}
      .scene-readout{{position:absolute;right:18px;bottom:15px;color:#dffaff;font-size:12px;z-index:2;
        background:rgba(8,20,38,.72);border:1px solid rgba(22,201,244,.25);padding:9px 12px;border-radius:12px}}
      canvas{{display:block}}
    </style></head><body>
    <div id="scene"><div class="scene-label">LIVE CIRCUIT VISUALIZATION</div>
    <div class="scene-readout">V = {voltage:.2f} V&nbsp;&nbsp; | &nbsp;&nbsp;R = {resistance:.2f} Ω&nbsp;&nbsp; | &nbsp;&nbsp;I = {current:.3f} A</div></div>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script>
    {js}
    </script></body></html>
    """
    components.html(html, height=height, scrolling=False)


# -----------------------------------------------------------------------------
# SIDEBAR
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        '<div class="brand-mark">⚡ <span>OHM<span class="brand-accent">VERSE</span></span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="sidebar-caption">VIRTUAL ELECTRIC LABORATORY</div>',
        unsafe_allow_html=True,
    )
    st.radio(
        "NAVIGASI",
        PAGES,
        label_visibility="visible",
        key="nav_selection",
        on_change=_sync_page_from_sidebar,
    )
    st.markdown("---")
    st.markdown(
        '<div class="side-info"><span class="side-dot"></span> SYSTEM ONLINE</div>',
        unsafe_allow_html=True,
    )
    st.caption("KELOMPOK 8 · ILMU KOMPUTER")
    st.caption("FMIPA · UNIVERSITAS NEGERI MEDAN")

page = st.session_state.current_page

# Shared defaults
voltage_default = 12.0
resistance_default = 6.0
current_default = voltage_default / resistance_default
power_default = voltage_default * current_default

# -----------------------------------------------------------------------------
# DASHBOARD
# -----------------------------------------------------------------------------
if page == "Dashboard":
    header(
        "VIRTUAL ELECTRIC LABORATORY",
        "OHM'S LAW <span class='gradient-text'>SIMULATOR</span>",
        "Jelajahi hubungan tegangan, arus, dan hambatan dalam satu laboratorium listrik interaktif.",
    )
    left, right = st.columns([1.05, 1.25], gap="large")
    with left:
        st.markdown(
            """
            <div class="hero-copy">
              <div class="hero-chip">✦ 3D ELECTRIC UNIVERSE</div>
              <h2>Rasakan cara kerja<br><span class="cyan-text">dunia listrik.</span></h2>
              <p>Eksplorasi Hukum Ohm melalui kalkulasi langsung, visualisasi rangkaian, dan analisis grafik.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        a, b = st.columns(2)
        with a:
            st.button(
                "⚡ Buka Kalkulator",
                use_container_width=True,
                on_click=_go_to_page,
                args=("Kalkulator Hukum Ohm",),
            )
        with b:
            st.button(
                "◈ Lihat Simulasi 3D",
                use_container_width=True,
                on_click=_go_to_page,
                args=("Simulasi Rangkaian 3D",),
            )
        st.markdown(
            '<div class="mini-note">HUKUM DASAR ELEKTRONIKA · V = I × R</div>',
            unsafe_allow_html=True,
        )
    with right:
        circuit_view(12, 6, 2, 350)

    st.markdown(
        '<div class="section-kicker">LIVE ELECTRIC PARAMETERS</div>',
        unsafe_allow_html=True,
    )
    cols = st.columns(4)
    for col, label, value, unit, symbol, accent in [
        (cols[0], "TEGANGAN", "12.0", "VOLT", "V", "cyan"),
        (cols[1], "ARUS", "2.0", "AMPERE", "I", "violet"),
        (cols[2], "HAMBATAN", "6.0", "OHM", "R", "blue"),
        (cols[3], "DAYA", "24.0", "WATT", "P", "pink"),
    ]:
        with col:
            metric_card(label, value, unit, symbol, accent)

    st.markdown('<div class="section-kicker">EXPLORE THE LAB</div>', unsafe_allow_html=True)
    cards = st.columns(3)
    quick = [
        ("01", "Kalkulator Ohm", "Hitung nilai listrik dengan empat besaran utama.", "Kalkulator Hukum Ohm"),
        ("02", "Rangkaian 3D", "Amati komponen dan aliran elektron dalam rangkaian.", "Simulasi Rangkaian 3D"),
        ("03", "Grafik Analisis", "Pahami pola hubungan tegangan, arus, dan hambatan.", "Grafik dan Analisis"),
    ]
    for col, (num, title, desc, target) in zip(cards, quick):
        with col:
            st.markdown(
                f'<div class="access-card"><div class="access-num">{num}</div><h3>{title}</h3><p>{desc}</p></div>',
                unsafe_allow_html=True,
            )
            st.button(
                f"Buka {title} →",
                key=f"quick_{num}",
                use_container_width=True,
                on_click=_go_to_page,
                args=(target,),
            )
    st.markdown(
        '<div class="footer-line">OHM’S LAW SIMULATOR · 3D ELECTRIC UNIVERSE</div>',
        unsafe_allow_html=True,
    )

# -----------------------------------------------------------------------------
# KALKULATOR HUKUM OHM
# -----------------------------------------------------------------------------
elif page == "Kalkulator Hukum Ohm":
    header(
        "INTERACTIVE CALCULATOR",
        "Kalkulator <span class='gradient-text'>Hukum Ohm</span>",
        "Masukkan dua besaran yang diketahui. Sistem menghitung tegangan, arus, hambatan, dan daya.",
    )
    st.markdown(
        '<div class="glass-panel"><div class="panel-kicker">INPUT PARAMETERS</div>',
        unsafe_allow_html=True,
    )
    mode = st.selectbox(
        "Pilih pasangan besaran yang diketahui",
        ["Tegangan dan Hambatan", "Tegangan dan Arus", "Arus dan Hambatan"],
    )
    c1, c2 = st.columns(2)
    with c1:
        if mode == "Tegangan dan Hambatan":
            v = st.number_input("Tegangan (V)", min_value=0.0, value=12.0, step=0.5)
            r = st.number_input("Hambatan (Ω)", min_value=0.0001, value=6.0, step=0.5, format="%.4f")
            i = v / r
        elif mode == "Tegangan dan Arus":
            v = st.number_input("Tegangan (V)", min_value=0.0, value=12.0, step=0.5)
            i = st.number_input("Arus (A)", min_value=0.0001, value=2.0, step=0.1, format="%.4f")
            r = v / i
        else:
            i = st.number_input("Arus (A)", min_value=0.0, value=2.0, step=0.1)
            r = st.number_input("Hambatan (Ω)", min_value=0.0001, value=6.0, step=0.5, format="%.4f")
            v = i * r
    with c2:
        st.markdown(
            '<div class="result-panel"><div class="panel-kicker">CALCULATED RESULTS</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="result-main">{v:.3f}<span> V</span></div><div class="result-caption">TEGANGAN</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="result-row"><span>Arus (I)</span><b>{i:.4f} A</b></div>'
            f'<div class="result-row"><span>Hambatan (R)</span><b>{r:.4f} Ω</b></div>'
            f'<div class="result-row"><span>Daya (P)</span><b>{v * i:.4f} W</b></div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("### Visualisasi rangkaian berdasarkan hasil")
    circuit_view(v, r, i, 330)
    st.info(f"Persamaan yang digunakan: **V = I × R**  ·  {v:.3f} = {i:.4f} × {r:.4f}")

# -----------------------------------------------------------------------------
# SIMULASI RANGKAIAN 3D
# -----------------------------------------------------------------------------
elif page == "Simulasi Rangkaian 3D":
    header(
        "REAL-TIME CIRCUIT LAB",
        "Simulasi <span class='gradient-text'>Rangkaian 3D</span>",
        "Ubah tegangan dan hambatan untuk melihat perubahan arus pada rangkaian.",
    )
    l, rcol = st.columns([0.8, 1.5], gap="large")
    with l:
        st.markdown(
            '<div class="glass-panel"><div class="panel-kicker">CONTROL DECK</div>',
            unsafe_allow_html=True,
        )
        voltage = st.slider("Tegangan sumber (V)", 1.0, 24.0, 12.0, 0.5)
        resistance = st.slider("Hambatan resistor (Ω)", 1.0, 30.0, 6.0, 0.5)
        current = voltage / resistance
        power = voltage * current
        st.markdown(
            f'<div class="control-result"><span>ARUS TERHITUNG</span><strong>{current:.3f} A</strong></div>'
            f'<div class="control-result"><span>DAYA</span><strong>{power:.2f} W</strong></div></div>',
            unsafe_allow_html=True,
        )
    with rcol:
        circuit_view(voltage, resistance, current, 430)
    st.markdown("### Interpretasi")
    st.write(
        f"Dengan tegangan **{voltage:.1f} V** dan hambatan **{resistance:.1f} Ω**, "
        f"arus yang mengalir adalah **{current:.3f} A**. Jika hambatan dinaikkan "
        "sementara tegangan tetap, arus akan mengecil."
    )

# -----------------------------------------------------------------------------
# GRAFIK DAN ANALISIS
# -----------------------------------------------------------------------------
elif page == "Grafik dan Analisis":
    header(
        "DATA VISUALIZATION",
        "Grafik <span class='gradient-text'>dan Analisis</span>",
        "Amati bagaimana perubahan satu besaran memengaruhi besaran listrik lainnya.",
    )
    c1, c2 = st.columns(2)
    with c1:
        resistance = st.slider("Hambatan tetap (Ω)", 1.0, 30.0, 6.0, 0.5)
    with c2:
        max_voltage = st.slider("Rentang tegangan maksimum (V)", 5.0, 30.0, 24.0, 1.0)
    volts = np.linspace(0, max_voltage, 60)
    amps = volts / resistance
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=volts,
            y=amps,
            mode="lines",
            name="I = V/R",
            line=dict(color="#16C9F4", width=4),
            fill="tozeroy",
            fillcolor="rgba(22,201,244,0.08)",
        )
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(8,20,38,0.55)",
        height=440,
        title="Hubungan Tegangan dan Arus",
        xaxis_title="Tegangan (V)",
        yaxis_title="Arus (A)",
        margin=dict(l=20, r=20, t=60, b=20),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown(
        f'<div class="insight-box"><b>ANALISIS:</b> Pada hambatan tetap {resistance:.1f} Ω, '
        f'arus bertambah secara linear ketika tegangan dinaikkan. Kemiringan grafik adalah '
        f'1/R = {1 / resistance:.4f} A/V.</div>',
        unsafe_allow_html=True,
    )
    st.markdown("### Data simulasi")
    df = pd.DataFrame(
        {
            "Tegangan (V)": np.round(volts[::5], 2),
            "Arus (A)": np.round(amps[::5], 4),
        }
    )
    st.dataframe(df, use_container_width=True, hide_index=True)

# -----------------------------------------------------------------------------
# LABORATORIUM VIRTUAL
# -----------------------------------------------------------------------------
elif page == "Laboratorium Virtual":
    header(
        "VIRTUAL EXPERIMENT",
        "Laboratorium <span class='gradient-text'>Virtual</span>",
        "Lakukan eksperimen sederhana untuk menguji hubungan tegangan, arus, dan hambatan.",
    )
    st.markdown(
        '<div class="glass-panel"><div class="panel-kicker">EXPERIMENT SETUP</div>',
        unsafe_allow_html=True,
    )
    voltage = st.slider("Atur tegangan sumber (V)", 1, 30, 12)
    resistance = st.slider("Atur hambatan (Ω)", 1, 30, 6)
    current = voltage / resistance
    st.markdown("</div>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    with m1:
        metric_card("TEGANGAN", f"{voltage}", "VOLT", "V", "cyan")
    with m2:
        metric_card("ARUS", f"{current:.3f}", "AMPERE", "I", "violet")
    with m3:
        metric_card("HAMBATAN", f"{resistance}", "OHM", "R", "blue")
    st.markdown("### Hasil pengamatan")
    st.write(
        f"Ketika sumber diatur pada **{voltage} V** dan resistor **{resistance} Ω**, "
        f"arus yang terukur secara teori adalah **{current:.3f} A**."
    )
    if st.button("↻ Reset eksperimen"):
        st.rerun()
    st.markdown("### Tantangan eksperimen")
    st.write(
        "Pertahankan tegangan, lalu naikkan hambatan menjadi dua kali lipat. "
        "Amati apa yang terjadi pada arus. Apakah hasilnya sesuai dengan Hukum Ohm?"
    )

# -----------------------------------------------------------------------------
# MATERI PEMBELAJARAN
# -----------------------------------------------------------------------------
elif page == "Materi Pembelajaran":
    header(
        "LEARNING CENTER",
        "Materi <span class='gradient-text'>Pembelajaran</span>",
        "Konsep dasar kelistrikan dan Hukum Ohm dalam format ringkas.",
    )
    with st.expander("01 · Apa itu Hukum Ohm?", expanded=True):
        st.write(
            "Hukum Ohm menjelaskan hubungan antara tegangan, arus listrik, dan hambatan "
            "pada suatu rangkaian. Pada kondisi fisik tertentu, arus sebanding dengan "
            "tegangan dan berbanding terbalik dengan hambatan."
        )
        st.latex(r"V = I \times R")
    with st.expander("02 · Besaran listrik"):
        st.markdown(
            "- **Tegangan (V):** beda potensial listrik, satuan volt.\n"
            "- **Arus (I):** laju aliran muatan listrik, satuan ampere.\n"
            "- **Hambatan (R):** ukuran perlawanan terhadap arus, satuan ohm.\n"
            "- **Daya (P):** laju penggunaan energi listrik, satuan watt."
        )
        st.latex(r"P = V \times I")
    with st.expander("03 · Bentuk turunan rumus"):
        st.latex(r"I = \frac{V}{R} \qquad R = \frac{V}{I}")
        st.latex(r"P = I^2R = \frac{V^2}{R}")
    with st.expander("04 · Contoh soal"):
        st.write("Sebuah resistor 4 Ω dihubungkan dengan sumber 12 V. Berapakah arus yang mengalir?")
        st.latex(r"I = \frac{V}{R} = \frac{12}{4} = 3\ A")
        st.success("Jadi, arus yang mengalir adalah 3 ampere.")

# -----------------------------------------------------------------------------
# TENTANG PROJECT
# -----------------------------------------------------------------------------
elif page == "Tentang Project":
    header(
        "PROJECT INFORMATION",
        "Tentang <span class='gradient-text'>Project</span>",
        "Laboratorium virtual Hukum Ohm berbasis web dengan visualisasi dan analisis interaktif.",
    )
    st.markdown(
        """
        <div class="glass-panel about-panel">
          <div class="about-logo">⚡</div><h2>OHM'S LAW SIMULATOR</h2>
          <div class="eyebrow">3D ELECTRIC UNIVERSE</div>
          <p>Project pembelajaran Fisika Dasar yang menggabungkan konsep Hukum Ohm dengan pemrograman dan visualisasi interaktif.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("### Identitas kelompok")
    info1, info2 = st.columns(2)
    with info1:
        st.markdown("**Kelompok:** KELOMPOK 8  \n**Program Studi:** Ilmu Komputer  \n**Fakultas:** FMIPA")
    with info2:
        st.markdown(
            "**Universitas:** Universitas Negeri Medan  \n"
            "**Mata Kuliah:** Fisika Dasar  \n"
            "**Teknologi:** Python, Streamlit, Three.js, Plotly"
        )
    
st.markdown("### Daftar Anggota Kelompok")

st.markdown("""
1. **ARIEF DWI DERMAWAN**  
   NIM: 4262250008

2. **CHRISTIAN NATANAEL PASARIBU**  
   NIM: 4262550004

3. **ALIM MARDANSYAH MATONDANG**  
   NIM: 4263250051

4. **YENI**  
   NIM: 4263550004

5. **ZAHRA ANDINI**  
   NIM: 4263250063

6. **VERANDA PATRICIA ZAI**  
   NIM: 4262250012
""")

