import streamlit as st
import streamlit.components.v1 as components
import random
import json
from datetime import date
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Untuk Zalsabila atau Acaaa, My Favorite Person", page_icon="✨", layout="centered")

# CSS Tema Sage Green & Krem Hangat + Anti-Dark Mode (Sinkron Menyeluruh)
st.markdown("""
    <style>
    /* Latar belakang gradasi Sage Green & Krem Hangat */
    .stApp {
        background: linear-gradient(135deg, #e8f5e9 0%, #f1f8e9 45%, #fffde7 100%) !important;
        color: #1b3b2b !important;
        overflow-x: hidden;
    }

    /* Mengunci semua judul & teks agar tetap gelap dan terbaca jelas di Dark Mode */
    h1, h2, h3, h4, p, span, label, .stMarkdown {
        color: #1b4332 !important;
    }

    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-6px); }
        100% { transform: translateY(0px); }
    }

    .judul-utama {
        color: #2d6a4f !important;
        text-align: center;
        font-family: 'Georgia', serif;
        font-size: 38px;
        font-weight: bold;
        text-shadow: 2px 2px 8px rgba(45, 106, 79, 0.2);
        animation: float 3.5s ease-in-out infinite;
        margin-bottom: 5px;
    }

    .subjudul {
        text-align: center;
        color: #40916c !important;
        font-style: italic;
        font-size: 16px;
        margin-bottom: 25px;
    }

    .cerita-box {
        font-size: 17px;
        line-height: 1.75;
        color: #212529 !important;
        text-align: justify;
        background: rgba(255, 255, 255, 0.96) !important;
        padding: 25px;
        border-radius: 20px;
        border-left: 6px solid #52b788;
        box-shadow: 0 10px 25px rgba(45, 106, 79, 0.1);
        margin-bottom: 25px;
        transition: transform 0.3s ease;
    }
    .cerita-box * {
        color: #212529 !important;
    }
    .cerita-box:hover {
        transform: translateY(-3px);
    }

    /* Kotak Kapsul Pesan agar teks gelap & terbaca jelas */
    [data-testid="stExpander"] {
        background-color: rgba(255, 255, 255, 0.96) !important;
        border-radius: 15px !important;
        border: 1px solid #b7e4c7 !important;
    }
    [data-testid="stExpander"] * {
        color: #212529 !important;
    }

    /* Kotak Ketik (Text Area) Anti-Dark Mode agar tulisan terbaca jelas */
    textarea, [data-baseweb="textarea"], [data-baseweb="base-input"] {
        background-color: rgba(255, 255, 255, 0.98) !important;
        color: #1b4332 !important;
        caret-color: #1b4332 !important;
        border-radius: 15px !important;
    }
    [data-baseweb="base-input"] {
        border: 1.5px solid #52b788 !important;
        box-shadow: 0 4px 12px rgba(45, 106, 79, 0.08) !important;
    }
    textarea::placeholder {
        color: #6c757d !important;
        opacity: 1 !important;
    }

    /* Pop-up Dialog Wishlist Anti-Dark Mode */
    div[role="dialog"] {
        background-color: #f8fcf9 !important;
        border: 2px solid #52b788 !important;
        border-radius: 20px !important;
    }
    div[role="dialog"] * {
        color: #1b4332 !important;
    }

    [data-testid="stImage"] img {
        border-radius: 16px;
        border: 6px solid white;
        box-shadow: 0 8px 20px rgba(0,0,0,0.12);
        transition: transform 0.35s ease;
    }
    [data-testid="stImage"] img:hover {
        transform: scale(1.02) rotate(1deg);
    }

    /* Gaya Tombol */
    @keyframes pulse-btn {
        0% { box-shadow: 0 0 0 0 rgba(64, 145, 108, 0.5); }
        70% { box-shadow: 0 0 0 14px rgba(64, 145, 108, 0); }
        100% { box-shadow: 0 0 0 0 rgba(64, 145, 108, 0); }
    }
    div.stButton > button {
        background: linear-gradient(90deg, #40916c 0%, #2d6a4f 100%) !important;
        color: white !important;
        font-weight: bold;
        font-size: 17px;
        border: none;
        border-radius: 25px;
        padding: 12px 24px;
        animation: pulse-btn 2s infinite;
    }
    div.stButton > button p {
        color: white !important;
    }
    div.stButton > button:hover {
        background: linear-gradient(90deg, #2d6a4f 0%, #1b4332 100%) !important;
        transform: scale(1.02);
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def buat_buket_tulip(tema="pink"):
    rng = np.random.default_rng(42)
    x_all, y_all, z_all, colors = [], [], [], []

    # 7 Kuntum Tulip mekar dengan posisi bertingkat & menyebar alami
    posisi_bunga = [
        (0.0, 0.0, 1.45, 0.0, 0.0),
        (-0.28, 0.18, 1.32, -0.22, 0.15),
        (0.28, 0.16, 1.35, 0.22, 0.12),
        (-0.18, -0.25, 1.28, -0.15, -0.22),
        (0.22, -0.22, 1.30, 0.18, -0.20),
        (-0.36, -0.04, 1.18, -0.32, -0.05),
        (0.35, -0.05, 1.20, 0.30, -0.05),
    ]

    for bx, by, bz, tilt_x, tilt_y in posisi_bunga:
        # 1. Kelopak Tulip Mekar (6 kelopak per bunga)
        for petal in range(6):
            outer = petal % 2 == 0
            s = np.linspace(0, 1, 22)[:, None]
            u = np.linspace(-1, 1, 18)[None, :]
            # Bentuk mangkuk tulip khas
            outline = np.sin(np.pi * (0.12 + 0.68 * s)) ** 0.6 * (1 - s ** 5) ** 0.45

            r = (0.17 if outer else 0.14) * outline + 0.03 * np.sin(np.pi * s)
            angle = (2 * np.pi * petal / 6) + 0.85 * outline * u

            px = r * np.cos(angle)
            py = r * np.sin(angle)
            pz = s * 0.38

            px_rot = px + pz * tilt_x + bx
            py_rot = py + pz * tilt_y + by
            pz_rot = pz + bz

            x_all.extend(px_rot.flatten())
            y_all.extend(py_rot.flatten())
            z_all.extend(pz_rot.flatten())

            for val in s.repeat(18, axis=1).flatten():
                if tema == "biru":
                    colors.append(f"rgb({int(45 + 85*val)}, {int(135 + 85*val)}, {int(225 + 30*val)})")
                else:
                    colors.append(f"rgb({int(215 + 40*val)}, {int(45 + 105*val)}, {int(105 + 80*val)})")

        # 2. Tangkai Hijau dari dasar buket (z=0.35) ke dasar bunga
        t = np.linspace(0, 1, 35)
        x_all.extend(bx * t)
        y_all.extend(by * t)
        z_all.extend(0.35 + (bz - 0.35) * t)
        colors.extend(["rgb(65, 135, 55)"] * len(t))

    # 3. Daun Hijau di sela-sela bunga
    for daun_idx in range(6):
        ang_d = 2 * np.pi * daun_idx / 6 + 0.4
        sd = np.linspace(0, 1, 20)[:, None]
        ud = np.linspace(-1, 1, 10)[None, :]
        lebar_d = 0.08 * np.sin(np.pi * sd)
        rd = 0.18 + 0.28 * sd
        dx = rd * np.cos(ang_d) - lebar_d * ud * np.sin(ang_d)
        dy = rd * np.sin(ang_d) + lebar_d * ud * np.cos(ang_d)
        dz = 0.85 + 0.45 * sd
        x_all.extend(dx.flatten())
        y_all.extend(dy.flatten())
        z_all.extend(dz.flatten())
        colors.extend(["rgb(55, 115, 48)"] * dx.size)

    # 4. Kertas Pembungkus Buket (Bagian atas mekar + bagian bawah pegangan + pita)
    h_wrap = np.linspace(0.0, 1.38, 50)[:, None]
    theta_wrap = np.linspace(0, 2 * np.pi, 65)[None, :]
    # Pinggiran kertas bergelombang di atas, menyempit di pegangan z=0.38
    wave = 0.05 * np.sin(5 * theta_wrap) * np.clip((h_wrap - 0.38) / 1.0, 0, 1)
    r_wrap = np.where(
        h_wrap >= 0.38,
        0.11 + 0.48 * ((h_wrap - 0.38) / 1.0) ** 1.05 + wave,
        0.11 + 0.14 * ((0.38 - h_wrap) / 0.38) ** 1.1
    )

    wx = r_wrap * np.cos(theta_wrap)
    wy = r_wrap * np.sin(theta_wrap)
    wz = np.repeat(h_wrap, 65, axis=1)

    x_all.extend(wx.flatten())
    y_all.extend(wy.flatten())
    z_all.extend(wz.flatten())
    colors.extend(["rgb(185, 155, 120)"] * wx.size)

    # 5. Pita Pengikat di Leher Buket (z = 0.38)
    theta_pita = np.linspace(0, 2 * np.pi, 80)
    for zp in [0.36, 0.38, 0.40]:
        x_all.extend(0.125 * np.cos(theta_pita))
        y_all.extend(0.125 * np.sin(theta_pita))
        z_all.extend([zp] * 80)
        warna_pita = "rgb(100, 180, 255)" if tema == "biru" else "rgb(240, 110, 145)"
        colors.extend([warna_pita] * 80)

    # 6. Partikel Kelopak Melayang di Sekitar Buket
    n_float = 160
    fx = rng.uniform(-0.75, 0.75, n_float)
    fy = rng.uniform(-0.75, 0.75, n_float)
    fz = rng.uniform(0.05, 1.85, n_float)
    x_all.extend(fx)
    y_all.extend(fy)
    z_all.extend(fz)
    warna_partikel = "rgb(130, 195, 250)" if tema == "biru" else "rgb(245, 135, 165)"
    colors.extend([warna_partikel] * n_float)

    fig = go.Figure(data=[go.Scatter3d(
        x=x_all, y=y_all, z=z_all,
        mode='markers',
        marker=dict(
            size=3.0,
            symbol='square',
            color=colors,
            opacity=0.95
        )
    )])

    fig.update_layout(
        paper_bgcolor="#080c0a",
        plot_bgcolor="#080c0a",
        margin=dict(l=0, r=0, t=0, b=0),
        scene=dict(
            aspectmode="data",  # KUNCI UTAMA: Mengunci rasio 1:1:1 agar tegak & tidak gepeng!
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False),
            bgcolor="#080c0a",
            camera=dict(
                eye=dict(x=1.8, y=1.8, z=0.6),
                center=dict(x=0, y=0, z=-0.05)
            )
        ),
        height=480
    )
    return fig

# --- HEADER ---
st.markdown('<div class="judul-utama">✨ Aku, Kamu, & Doa ✨</div>', unsafe_allow_html=True)
st.markdown('<div class="subjudul">"Setiap pertemuan selalu menyimpan rencana terbaik-Nya."</div>', unsafe_allow_html=True)

# --- KARTU SAMBUTAN URUT 4 KALI (ANTI-LONCAT SAAT KLIK TOMBOL) ---
components.html("""
    <div id="kotak-sambutan" style="
        background: linear-gradient(90deg, #e8f5e9, #ffffff, #e8f5e9);
        border: 1.5px solid #52b788;
        border-radius: 16px;
        padding: 14px 18px;
        text-align: center;
        font-family: sans-serif;
        color: #1b4332;
        font-size: 15px;
        font-weight: bold;
        box-shadow: 0 4px 12px rgba(45, 106, 79, 0.1);
    ">✨ Halooo, selamat datang di ruang khusus kita... 🤍</div>

    <script>
        const daftarPesan = [
            "✨ Halooo, selamat datang di ruang khusus kita... 🤍",
            "🤭 Cieee buka web ini lagi, lagi kangen ya? 🌙",
            "🌿 Ketahuan mampir lagi nih! Jangan lupa senyum hari ini ya, Ca. 😊",
            "🤍 Selamat datang ke ruang khusus kita, Acaaa. ✨"
        ];

        try {
            let hitungan = parseInt(localStorage.getItem("aca_visit_v2") || "0");
            
            if (!sessionStorage.getItem("sesi_aktif_aca")) {
                hitungan += 1;
                localStorage.setItem("aca_visit_v2", hitungan);
                sessionStorage.setItem("sesi_aktif_aca", "true");
            }

            let indeks = Math.min(Math.max(hitungan - 1, 0), daftarPesan.length - 1);
            document.getElementById("kotak-sambutan").innerText = daftarPesan[indeks];
        } catch (e) {
            document.getElementById("kotak-sambutan").innerText = daftarPesan[0];
        }
    </script>
""", height=80)

# --- LAGU 1: SUASANA HANGAT & BAHAGIA ---
st.info("🎵 **Lagu 1:** Putar lagu ini dulu yaaa baruu scrool, have funn...")
st.video("https://youtu.be/Zb7asm6AD7U?si=7BtWqco0KgxunLhB")

st.divider()

# --- MOOD CHECK-IN ACAAA ---
st.markdown("### 🌤️ Gimana Perasaan Acaaa Hari Ini?")
mood = st.radio(
    "Pilih yang paling menggambarkan hatimu sekarang:",
    ["😊 Lagi senang & bersyukur", "🥺 Lagi kangen", "😮‍💨 Lagi capek sama hari ini", "🌧️ Lagi sedih / overthinking"],
    index=None
)

if mood == "😊 Lagi senang & bersyukur":
    st.success("Alhamdulillah, Aku ikut senang dengarnya. aku harap senyum kamu hari ini awet terus yaaa, dan banyakk hal hal baik yang terjadi. ✨")
elif mood == "🥺 Lagi kangen":
    st.info("cieeee kangenn yaaa, emangg iyaa aku bikin kangenn. jangan lama lama melamunnya yaa cantikk.... Senyumm duluuu, kalau tibaa-tibaa kangen orang, berartii orang yang dikangenin lagii butuh doaa, doainn yaaa.... 🤍")
elif mood == "😮‍💨 Lagi capek sama hari ini":
    st.warning("Istirahat dulu yaaa, acaa. Tarik napas dalam-dalam, minum air putih, dan jangan terlalu keras sama diri sendiri. acaa sudah hebat banget hari ini. acaa bolehh capee, acaa bolehh istirahatt sejenakk tapii acaa gaa bolehh nyerahh atass apaa yang sudahh acaa mulaiii. Allah SWT tidak pernah membebani seseorang melainkan dengan kesanggupannya, jangan biarkan satu hari buruk membuatmu lupaa betapaa kuatnyaa kamu selama inii. acaa hebatt bisaa bertahan sejauhh inii akuu selaluu banggaaa. 🌿")
elif mood == "🌧️ Lagi sedih / overthinking":
    st.error("Kalau kepalanya lagi ramai atau hatinya lagi berat, tarik napas pelan-pelan dan titipin semuanya lewat doa yaaa ga apaa apaa buat nangis bukan berarti acaa cengeng ituu tandaa bahwaa acaa juga manusiaa. bersama kesulitan itu ada kemudahan acaaa nggak pernah benar-benar sendirian kokk. kalau sudah agak baikan ingatt susun kembalii motivasii acaa, karenaa banyak mimpii kerenn yang menunggu semangatt terus ya favorite person akuuh love youuu moree. 🫂")

st.divider()

# --- BAGIAN 1: AWAL MULA BERTEMU ---
st.markdown("### 🌿 Awal Mula Cerita Kita")
st.markdown("""
<div class="cerita-box">
    Hai acaaaaaaaaaaaa, acaa pastiii bacaa ini dalamm hatiii wakakkakakakak...<br><br>
    Kalau diingat-ingat lagi gimana awal mula kita ketemu, ternyata semuanya berawal dari hal sederhana
    <b>Aca ngechat aku buat nanya proyektor</b>. Siapa sangka, dari urusan proyektor itu ternyata bisa bikin aku jatuh cinta sedalam ini. 
    obrolan singkat dan bercanda hal-hal receh, sampai akhirnya sadar kalau hari-hari terasa jauh lebih berwarna sejak ada kamu.
</div>
""", unsafe_allow_html=True)

try:
    st.image("foto1.jpg.jpeg", caption="📸 foto kitaa berduaa baruu inii ajaa", use_container_width=True)
except:
    st.warning("Foto 1 belum terbaca")

# --- PENGHITUNG HARI SEJAK PERTAMA KENALAN ---
tanggal_kenalan = date(2026, 11, 8)
hari_ini = date.today()
selisih_hari = (hari_ini - tanggal_kenalan).days

st.markdown(f"""
<div style="
    background: linear-gradient(135deg, #ffffff 0%, #e8f5e9 100%);
    border: 1.5px solid #52b788;
    border-radius: 18px;
    padding: 18px;
    text-align: center;
    margin: 15px 0;
    box-shadow: 0 6px 15px rgba(45, 106, 79, 0.08);
">
    <span style="font-size: 14px; color: #40916c !important; font-weight: bold;">⏳ JEJAK WAKTU KITA</span><br>
    <span style="font-size: 32px; font-weight: bold; color: #1b4332 !important;">{selisih_hari} Hari</span><br>
    <span style="font-size: 14px; color: #2d6a4f !important;">sejak pertama kali kita kenalan & obrolan sederhana itu dimulai 🤍</span>
</div>
""", unsafe_allow_html=True)

st.write("")

# --- BAGIAN 2: GALERI KENANGAN ---
st.markdown("### 📸 Kenangan Favorit")
col1, col2 = st.columns(2)
with col1:
    try:
        st.image("foto2.jpg.jpeg", caption="✨ Hari yang selalu dirindukan", use_container_width=True)
    except:
        st.warning("Foto 2 belum terbaca")
with col2:
    try:
        st.image("foto3.jpg.jpeg", caption="🌿 Senyum favoritku", use_container_width=True)
    except:
        st.warning("Foto 3 belum terbaca")

col3, col4 = st.columns(2)
with col3:
    try:
        st.image("foto4.jpg.jpeg", caption="💫 Momen yang nggak tergantikan", use_container_width=True)
    except:
        st.warning("Foto 4 belum terbaca")
with col4:
    try:
        st.image("foto5.jpg.jpeg", caption="🤍 Selalu jadi favoritku", use_container_width=True)
    except:
        st.warning("Foto 5 belum terbaca")

st.divider()

# --- BAGIAN 3: WISHLIST IMPIAN BERDUA ---
st.markdown("### 🏔️ Wishlist Kita yang Harus Terwujud")
st.write("Sentuh kartunya ini tempat-tempat yang bakal kita datangi bareng nanti saat waktunya tiba:")

@st.dialog("Kenangan & Impian Kita ✨")
def lihat_foto_wishlist(judul, cerita, daftar_foto):
    st.subheader(judul)
    st.write(cerita)
    for foto in daftar_foto:
        try:
            st.image(foto, use_container_width=True)
        except:
            st.warning(f"Foto {foto} belum terbaca")

w1, w2, w3 = st.columns(3)

with w1:
    if st.button("🏔️ **Merbabu**\n\nMenatap awan berdua di puncak", key="btn_merbabu", use_container_width=True):
        lihat_foto_wishlist(
            "🏔️ Gunung Merbabu",
            "Menatap awan berdua di puncak lalu berbaring di salah satu pohon iconic merbabu.",
            ["merbabu1.jpg.jpeg", "merbabu2.jpg.jpeg"]
        )

with w2:
    if st.button("🏝️ **Banda Neira**\n\nMenikmati senja dan laut tenang", key="btn_banda", use_container_width=True):
        lihat_foto_wishlist(
            "🏝️ Banda Neira",
            "Menikmati senja dan laut tenang di pohon sejuta umat, lalu keliling menikmati indahnya banda neira.",
            ["banda1.jpg.jpeg", "banda2.jpg.jpeg"]
        )

with w3:
    if st.button("⛺ **Ranu Kumbolo**\n\nMenyambut pagi paling indah", key="btn_ranu", use_container_width=True):
        lihat_foto_wishlist(
            "⛺ Ranu Kumbolo",
            "Menyambut pagi paling indah di dekat danau laluu kita mendaki tanjakan cinta tanpa menoleh ke belakang.",
            ["ranu1.jpg.jpeg", "ranu2.jpg.jpeg"]
        )

st.divider()

# --- GAMBARAN RUMAH YANG KITA USAHAKAN ---
st.markdown("### 🏡 Rumah yang Kita Usahakan")
st.markdown("""
<div class="cerita-box" style="border-left: 6px solid #2d6a4f;">
    <b style="color: #1b4332 !important; font-size: 18px;">✨ Gambaran Rumah Impian Kita</b><br><br>
    <i>"Kita usahakan rumah itu, dari depan akan tampak sederhana, tapi kebunnya luas, tanamannya mewah megah..."
    "Kamu boleh namain itu rumah selamaa ada mereka yang kamu cintaa... di dalamnyaa..."</i><br><br>
    🏡 <b>Tampak Sederhana & Hangat:</b> Rumah yang tenang, dibuat kuat, dan dirancang muat untuk segala cerita kita.<br>
    🕯️ <b>Penerangan & Wangi Favorit:</b> Urusan perabotan dan wangi-wangian bakal aku serahkan sepenuhnya pada selera Aca.<br>
    🍽️ <b>Meja Makan Panjang:</b> Tempat kita selalu kumpul di malam hari setelah sibuk masing-masing, berbincang tentang hari yang panjang.
</div>
""", unsafe_allow_html=True)

st.divider()

# --- DOA & PENGINGAT AYAT AL-QUR'AN ---
st.markdown("### 🤲 Doa")

st.markdown("""
<div class="cerita-box" style="text-align: center; border-left: 6px solid #40916c;">
    <b style="color: #1b4332 !important; font-size: 18px;">QS. Al-Furqan: 74</b><br><br>
    <p style="font-size: 24px; line-height: 1.9; direction: rtl; color: #111 !important;">
        رَبَّنَا هَبْ لَنَا مِنْ أَزْوَاجِنَا وَذُرِّيَّاتِنَا قُرَّةَ أَعْيُنٍ وَاجْعَلْنَا لِلْمُتَّقِينَ إِمَامًا
    </p>
    <i>"Ya Tuhan kami, anugerahkanlah kepada kami pasangan dan keturunan kami sebagai penyenang hati (kami), dan jadikanlah kami pemimpin bagi orang-orang yang bertakwa."</i>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="cerita-box" style="text-align: center; border-left: 6px solid #52b788;">
    <b style="color: #1b4332 !important; font-size: 18px;">QS. Ar-Rum: 21</b><br><br>
    <p style="font-size: 24px; line-height: 1.9; direction: rtl; color: #111 !important;">
        وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُمْ مِنْ أَنْفُسِكُمْ أَزْوَاجًا لِتَسْكُنُوا إِلَيْهَا وَجَعَلَ بَيْنَكُمْ مَوَدَّةً وَرَحْمَةً ۚ إِنَّ فِي ذَٰلِكَ لَآيَاتٍ لِقَوْمٍ يَتَفَكَّرُونَ
    </p>
    <i>"Dan di antara tanda-tanda (kebesaran)-Nya ialah Dia menciptakan pasangan-pasangan untukmu dari jenismu sendiri, agar kamu cenderung dan merasa tenteram kepadanya, dan Dia menjadikan di antaramu rasa kasih dan sayang."</i>
</div>
""", unsafe_allow_html=True)

st.divider()

# --- BAGIAN 4: KAPSUL WAKTU INTERAKTIF ---
st.markdown("### 🕰️ Kapsul Pesan Buat Aca")
st.write("Buka kotak pesan ini kapan pun acaaa butuh selama kita lagi menepi sebentar:")

with st.expander("💌 Buka kalau Aca lagi capek sama hari ini"):
    st.write("Tarik napas pelan-pelan ya, Caaa. Kamu nggak harus selalu kelihatan kuat di depan semua orang. Istirahatin hati dan pikiran kamu sebentar, ingatt acaa ga sendiriann ada keluarga acaa teman-teman acaa yang semuanyaa baik dan selalu mendukung acaa dan adaa doa yang selalu membantuu acaa untuk melewati semuanyaa.")

with st.expander("🌙 Buka kalau Aca tiba-tiba kangen"):
    st.write("Kalau rasa rindu itu datang pas kita lagi nggak chatan, jujur di sini pasti aku jugaa lagii kangen samaa acaa, rasanya emang berat buat ga nyariin kamu kayak biasanyaa tapii ingatt yaa jarak dan diamnya kita sekarang bukan berarti aku menjauhh. ingat aja kalau di sini aku juga lagi berjuang nyiapin versi terbaikku buat kamuu. Simpan rindunya jadi doa di jalur langit ya, aCaaaa.")

with st.expander("💍 Buka untuk mengingat janji kita"):
    st.write("Kita sama-sama sepakat menjaga hati dan bertumbuh jadi versi terbaik. Sampai ketemu lagi di waktu yang paling tepat buat ngewujudin semua wishlist kita, selaluu ada jalan untuk niat yang baikk, bismillah.")

st.divider()

# --- FITUR ANTI-BOSAN: PENGINGAT ACAK HARIAN ---
st.markdown("### 🎲 Pengingat Acak Buat Aca Hari Ini")
st.write("Tekan tombol di bawah ini tiap kali acaa buka web ini lagi ya:")

daftar_pengingat = [
    "✨ Jangan lupa makan dan istirahat yang cukup hari ini yaaa, acaaaa sayangg .",
    "🤲 jangan pernahh bosan buatt berdoaa....",
    "🏔️ Ingat ya, kita masih punya janji ke Merbabu, Banda Neira, dan Ranu Kumbolo!",
    "🤍 Kalau hari ini terasa berat, ingat kalau kamu hebat sudah bertahan sejauh ini.",
    "🏡 Pelan-pelan kita lagi sama-sama mengusahakan rumah dan masa depan itu.",
    "🌙 Jaga hati dan jaga diri baik-baik di sana ya, Ca.",
    "💫 Jarak dan diam kita sekarang cuma sementara untuk versi terbaik kita nanti."
]

if st.button("Ambil Pengingat Hari Ini 💌", key="btn_acak", use_container_width=True):
    st.success(random.choice(daftar_pengingat))

st.divider()
st.markdown("### 🎆 Komitmen Kita Menyambut 2027")
st.write("Centang kotak di bawah ini sebagai janji kita berdua ya, Ca:")

c1 = st.checkbox("🤍 Tetap saling menjaga hati dan percaya lewat jalur langit")
c2 = st.checkbox("📚 Fokus bertumbuh, belajar, dan jadi versi terbaik diri sendiri")
c3 = st.checkbox("🏔️ Menjemput wishlist kita: Merbabu, Banda Neira, & Ranu Kumbolo")
c4 = st.checkbox("💍 Bertemu kembali di waktu yang paling tepat dengan kesiapan penuh")

if c1 and c2 and c3 and c4:
    st.balloons()
    st.success("✨ Selamat Tahun Baru 2027, Aca! Bismillah, semoga semesta memudahkan semua niat baik kita. 🤲🤍")

# --- LAGU 2: SUASANA MENDALAM & SYAHDU ---
st.markdown("### 🤍 Pesan Terakhir Sebelum Kita Menepi Sebentar")
st.warning("🎶 **Lagu 2 (Untuk Dibaca Pelan-pelan):** Jeda (*pause*) lagu yang di atas dulu ya, lalu putar lagu ini sebelum kamu buka surat di bawah...")
st.video("https://youtu.be")

st.markdown("""
<div class="cerita-box">
   Aku inginn acaa tauu kalauu akuu jatuh cintaa kepadamuu bukan dari apa yang mataku lihatt tapi dari apa yang hatiku rasakan, Terima kasih sudah hadir, sabar, dan menjadi bagian paling nyaman di hari-hariku. 
    Sekarang waktunya kita sama-sama berproses di jalur masing-masing dulu yaa.
</div>
""", unsafe_allow_html=True)

# --- TOMBOL KEJUTAN UTAMA, BUKET TULIP 3D & SURAT LENGKAP ---
if "buka_kejutan" not in st.session_state:
    st.session_state.buka_kejutan = False

if st.button("Pencett inii yaaa acaaaa ❤️✨", key="btn_utama", use_container_width=True):
    st.session_state.buka_kejutan = True

if st.session_state.buka_kejutan:
    # Animasi Hujan Hati & Kelopak Bunga Romantis
    st.markdown("""
        <style>
        @keyframes jatuh-romantis {
            0% { transform: translateY(-10vh) rotate(0deg); opacity: 1; }
            100% { transform: translateY(110vh) rotate(360deg); opacity: 0; }
        }
        .partikel-cinta {
            position: fixed;
            top: -10vh;
            font-size: 26px;
            z-index: 9999;
            pointer-events: none;
            animation: jatuh-romantis 4.5s linear forwards;
        }
        </style>
        <div class="partikel-cinta" style="left: 8%; animation-delay: 0s;">❤️</div>
        <div class="partikel-cinta" style="left: 18%; animation-delay: 0.4s;">🌸</div>
        <div class="partikel-cinta" style="left: 28%; animation-delay: 0.1s;">🤍</div>
        <div class="partikel-cinta" style="left: 38%; animation-delay: 0.7s;">✨</div>
        <div class="partikel-cinta" style="left: 48%; animation-delay: 0.2s;">🌷</div>
        <div class="partikel-cinta" style="left: 58%; animation-delay: 0.5s;">❤️</div>
        <div class="partikel-cinta" style="left: 68%; animation-delay: 0.3s;">🌸</div>
        <div class="partikel-cinta" style="left: 78%; animation-delay: 0.8s;">🤍</div>
        <div class="partikel-cinta" style="left: 88%; animation-delay: 0.1s;">✨</div>
        <div class="partikel-cinta" style="left: 94%; animation-delay: 0.6s;">🌷</div>
    """, unsafe_allow_html=True)

    st.success("🤍 Aku sayang banget sama Acaaa, selamat membacaa.")

    # Buket Bunga Tulip 3D Interaktif
    st.markdown("#### 🌷 Buket Tulip Khusus Buat Aca (Bisa Diputar & Di-zoom 3D!)")
   components.html("""
    <div style="display:flex; justify-content:center; background:#070a09; border-radius:18px; padding:10px;">
      <canvas id="tulipCanvas" width="360" height="440" style="max-width:100%; cursor:grab;"></canvas>
    </div>
    <script>
    const canvas = document.getElementById('tulipCanvas');
    const ctx = canvas.getContext('2d');
    const W = canvas.width, H = canvas.height;
    const pts = [];

    for (let i = 0; i < 65; i++) {
      const t = i / 64;
      const y = -160 + t * 260;
      let r = t < 0.32 ? 22 + (0.32 - t) * 55 : 22 + ((t - 0.32) / 0.68) * 115;
      const steps = Math.max(24, Math.floor(r * 0.7));
      for (let j = 0; j < steps; j++) {
        const a = (j / steps) * Math.PI * 2;
        const wave = t > 0.35 ? Math.sin(a * 5) * 9 * ((t - 0.35) / 0.65) : 0;
        const rr = r + wave;
        const shade = 155 + Math.floor(Math.sin(a * 3) * 20 + t * 35);
        pts.push({
          x: Math.cos(a) * rr,
          y: y,
          z: Math.sin(a) * rr,
          c: `rgb(${shade}, ${Math.floor(shade*0.82)}, ${Math.floor(shade*0.63)})`,
          s: 2.3
        });
      }
    }

    for (let row = -4; row <= 4; row += 4) {
      for (let j = 0; j < 45; j++) {
        const a = (j / 45) * Math.PI * 2;
        pts.push({ x: Math.cos(a)*25, y: -76 + row, z: Math.sin(a)*25, c: 'rgb(245, 110, 145)', s: 2.8 });
      }
    }

    const flowers = [
      {x: 0, z: 0, h: 130, tx: 0, tz: 0},
      {x: -50, z: 30, h: 108, tx: -0.25, tz: 0.15},
      {x: 50, z: 26, h: 114, tx: 0.25, tz: 0.12},
      {x: -35, z: -46, h: 104, tx: -0.18, tz: -0.22},
      {x: 40, z: -40, h: 110, tx: 0.20, tz: -0.20},
      {x: -65, z: -8, h: 88, tx: -0.35, tz: -0.05},
      {x: 64, z: -10, h: 92, tx: 0.35, tz: -0.05}
    ];

    flowers.forEach(f => {
      for (let k = 0; k <= 35; k++) {
        const t = k / 35;
        pts.push({
          x: f.x * t,
          y: -76 + (f.h + 76) * t,
          z: f.z * t,
          c: 'rgb(70, 145, 60)',
          s: 2.5
        });
      }
      for (let p = 0; p < 6; p++) {
        const baseA = (p * Math.PI) / 3;
        const outer = p % 2 === 0;
        for (let si = 0; si <= 16; si++) {
          const s = si / 16;
          const outline = Math.pow(Math.sin(Math.PI * (0.15 + 0.65 * s)), 0.6) * Math.pow(1 - Math.pow(s, 5), 0.45);
          const rad = (outer ? 26 : 21) * outline + 4 * Math.sin(Math.PI * s);
          for (let ui = -5; ui <= 5; ui++) {
            const u = ui / 5;
            const ang = baseA + 0.78 * outline * u;
            const px = Math.cos(ang) * rad;
            const pz = Math.sin(ang) * rad;
            const py = s * 54;
            const rCol = Math.floor(210 + 45 * s);
            const gCol = Math.floor(45 + 100 * s);
            const bCol = Math.floor(105 + 75 * s);
            pts.push({
              x: f.x + px + py * f.tx,
              y: f.h + py,
              z: f.z + pz + py * f.tz,
              c: `rgb(${rCol},${gCol},${bCol})`,
              s: 2.6
            });
          }
        }
      }
    });

    for (let i = 0; i < 100; i++) {
      pts.push({
        x: (Math.random() - 0.5) * 260,
        y: (Math.random() - 0.45) * 320,
        z: (Math.random() - 0.5) * 260,
        c: 'rgb(248, 140, 170)',
        s: 2.4,
        float: true,
        phase: Math.random() * Math.PI * 2
      });
    }

    let rotY = 0.4, rotX = 0.12, dragging = false, lastX = 0, lastY = 0;
    canvas.addEventListener('pointerdown', e => { dragging = true; lastX = e.clientX; lastY = e.clientY; });
    window.addEventListener('pointerup', () => dragging = false);
    window.addEventListener('pointermove', e => {
      if (!dragging) return;
      rotY += (e.clientX - lastX) * 0.01;
      rotX = Math.max(-0.5, Math.min(0.6, rotX + (e.clientY - lastY) * 0.01));
      lastX = e.clientX; lastY = e.clientY;
    });

    let tick = 0;
    function render() {
      tick += 0.02;
      if (!dragging) rotY += 0.008;
      ctx.fillStyle = '#070a09';
      ctx.fillRect(0, 0, W, H);

      const cosY = Math.cos(rotY), sinY = Math.sin(rotY);
      const cosX = Math.cos(rotX), sinX = Math.sin(rotX);

      const proj = pts.map(p => {
        let py = p.float ? p.y + Math.sin(tick + p.phase) * 6 : p.y;
        let x1 = p.x * cosY - p.z * sinY;
        let z1 = p.z * cosY + p.x * sinY;
        let y2 = py * cosX - z1 * sinX;
        let z2 = z1 * cosX + py * sinX;
        let scale = 420 / (420 + z2);
        return { sx: W / 2 + x1 * scale, sy: H / 2 - y2 * scale + 15, z: z2, c: p.c, s: p.s * scale };
      });

      proj.sort((a, b) => b.z - a.z);
      for (const p of proj) {
        ctx.fillStyle = p.c;
        ctx.fillRect(p.sx - p.s / 2, p.sy - p.s / 2, p.s, p.s);
      }
      requestAnimationFrame(render);
    }
    render();
    </script>
    """, height=475)
    st.markdown("""
    <div class="cerita-box">
        <i>for my favorite person,</i><br><br>
        Halooo, Acaaa.<br><br>
        Untuk <i>favorite person</i> aku yang aku sayang banget, serius beneran, aku sayang banget sama Aca, aku harapp saat acaa membaca inii acaa dalam keadaan baik-baik sajaa dan dalam keadaan mood yang baik, akuu mauu acaa baca ini pelan-pelan pahamii dan mengerti agarr acaa juga tauu dari sudut pandangkuu, sertaa akan tauu baiknyaa hubungan ini bakal di bawa kemana akhirnya.<br><br>
        Kita realistis, Aku tahu jalan ini bakal berat banget, di mana kita hanya berpegang pada kepercayaan satu sama lain, janji untuk sama-sama menjaga hati, dan menyerahkan sisanya pada jalur langit. Saat kita sepakat untuk tidak lagi berkabar, jujur ada rasa takut kehilangan di hatiku seperti anak kecill, tapi aku belajar mengerti bahwa aku dan Aca juga manusia yang beranjak tumbuh buat belajar dan mencari tahu tentang kehidupan.<br><br>
        Di masa kita jalan masing-masing nanti, aku nggak pernah lupa sama semua janji dan <i>wishlist</i> kita: naik ke Gunung Merbabu, melihat indahnya Banda Neira, menatap pagi di Ranu Kumbolo, dan banyak impian lainnya. Tapi sebelum wishlist terwujud ada satu ibadah dan kegiatan sakral yang harus kita jalani lebih dulu, yaitu pernikahan, di titik ituu akuu sadar ada tanggung jawab penuh yang bakal aku pegang dan aca yang mendampingi di sampingku, pasti melangkah ke fase itu nggak akan semudah yang kita bayangkan saat ini, akan ada banyak hal yang harus kita pelajari bareng, ego yang harus sama-sama diturunin, dan tanggung jawab besar yang menuntut akuu buat jauh lebih matang secara finansial, Aku juga bakal terus berdoa dan berjuang keras supaya kelak pintu rezeki dan kesiapanku dilebihkan dari cukup untuk menghalalkan kamu dan memulai lembaran baru berdua. <i>Aamiin Allahumma Aamiin.</i><br><br>
        Justru karena ituu, waktu menepi yang kita jalani, jadi punya arti yang besar buat aku. Aku sendiri gaa mau datang ke hadapan acaa dan keluarga dengan tangan kosong atau kesiapan dan niat yang setengah-setengah, aku mau mastiin saat hari itu tiba, aku sudah siap dan kuat buat jadi imam dan pemimpin rumah kamuu yang baruuu tempat yang nyaman buat bersandar dan jadi keluarga sakinah, mawaddah, warahmah hingga saat hari itu tiba kita bisa membuka lembaran baru dengan tenang baruu setelahnya kita rayakan wishlist kitaaa. Aamiin... Jadi, selama kita menepi sebentar, jaga diri baik-baik ya, Ca. Fokus sama langkahmu sekarang, dan aku juga bakal fokus nyiapin hal-hal terbaik buat masa depan kita nanti.<br><br>
        <b>Kalaupun kemarin kita dipertemukan dengan cara yang sederhana, nanti saat kita kembali dipertemukan oleh jalur langit, kita sudah sama-sama siap merayakan cerita yang jauh lebih bermakna.</b><br><br>
        <i>Dari aku, yang selalu memperjuangkanmu dalam doa dan usaha.</i>
        <hr style="border: 0.5px dashed #95d5b2; margin: 20px 0;">
        <small style="color: #2d6a4f !important;">
            📸 <b>P.S.</b> genggam tangankuu teruss yaa, aku harap acaa senangg dengan apa yang ku buatt, setiap hal yang ku buat punya maknaa tersendiri, 2 bunga tulip  biru melambangkan kepercayaan, ketenangan dan kesetiaan. untuk 2 bunga lavender biru, melambangkan 2 hati yang terhubung, cinta yang tulus serta hubungan harmonis. lebah itu hewan pekerja kerass tapi dia tidak lupa untuk tetap menghadirkan hal-hal manis di setiap kepakan sayapnya. dan 2 kelinci itu adalah kita saling menjaga dan menemani kemanapun melangkah. yang terakhir bunga gerbera warna putih ketulusan kemurnian hati mencintai tanpa syarat. selalu ada maknanya. lovee youuu see youu laterr 🤍
        </small>
    </div>
    """, unsafe_allow_html=True)
    st.divider()

# --- FITUR RUANG CURHAT, MERPATI LAYAR PENUH & TOMBOL HAPUS ---
st.markdown("### 🕊️ Titip Pesan ke Jalur Langit")
st.write("Kalau ada doa, cerita hari ini, atau rasa rindu yang pengen acaa keluarin tapi belum bisa kita obrolin langsung, tulis di sini yaaa, acaaa:")

pesan_aca = st.text_area(
    "Tulis pesan atau doamu di sini...", 
    placeholder="Misal: apaa gituuuu...",
    height=120,
    label_visibility="collapsed"
)

pesan_json = json.dumps(pesan_aca.strip())
terbang_sekarang = "false"

if st.button("Terbangkan ke Jalur Langit 🕊️✨", key="btn_merpati", use_container_width=True):
    if pesan_aca.strip() != "":
        terbang_sekarang = "true"
        st.success("🤍 Pesan dan doamu sudah diterbangkan ke jalur langit. Tetap kuattt dan jaga diriii yaaaa, acaaa sayanggg!")
    else:
        st.warning("Tulis dulu pesan atau doanya di kotak atas sebelum diterbangin yaaaa, Ca 🤍")

# Komponen JavaScript untuk Merpati Terbang Full-Screen + Arsip + Tombol Hapus
components.html(f"""
    <div id="wadah-arsip" style="font-family: sans-serif; color: #1b4332; padding-top: 5px;"></div>

    <script>
        const pesanBaru = {pesan_json};
        const harusTerbang = {terbang_sekarang};

        // 1. Fungsi Menembakkan Kawanan Merpati ke Layar Utama
        function luncurkanMerpati() {{
            const docUtama = window.parent.document;
            if (!docUtama.getElementById('gaya-merpati-global')) {{
                const style = docUtama.createElement('style');
                style.id = 'gaya-merpati-global';
                style.innerHTML = `
                    @keyframes merpatiNaik {{
                        0% {{ transform: translateY(105vh) translateX(0px) scale(0.8) rotate(0deg); opacity: 0; }}
                        15% {{ opacity: 1; }}
                        50% {{ transform: translateY(45vh) translateX(30px) scale(1.15) rotate(-12deg); }}
                        85% {{ opacity: 1; }}
                        100% {{ transform: translateY(-15vh) translateX(-25px) scale(1.3) rotate(12deg); opacity: 0; }}
                    }}
                    .burung-merpati-fx {{
                        position: fixed;
                        top: 0;
                        z-index: 999999;
                        pointer-events: none;
                        animation: merpatiNaik 4.2s ease-in-out forwards;
                    }}
                `;
                docUtama.head.appendChild(style);
            }}

            for (let i = 0; i < 18; i++) {{
                const burung = docUtama.createElement('div');
                burung.className = 'burung-merpati-fx';
                burung.innerText = '🕊️';
                burung.style.left = (Math.random() * 90 + 2) + 'vw';
                burung.style.fontSize = (Math.random() * 18 + 26) + 'px';
                burung.style.animationDelay = (Math.random() * 1.3) + 's';
                docUtama.body.appendChild(burung);
                setTimeout(() => burung.remove(), 5600);
            }}
        }}

        // 2. Simpan Pesan Baru ke Memori Browser
        let arsip = JSON.parse(localStorage.getItem("aca_curhat_list") || "[]");
        if (harusTerbang && pesanBaru !== "") {{
            luncurkanMerpati();
            if (arsip.length === 0 || arsip[0].teks !== pesanBaru) {{
                const waktu = new Date().toLocaleDateString('id-ID', {{ 
                    day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' 
                }});
                arsip.unshift({{ waktu: waktu, teks: pesanBaru }});
                localStorage.setItem("aca_curhat_list", JSON.stringify(arsip));
            }}
        }}

        // 3. Fungsi Hapus Satu Catatan atau Hapus Semua
        window.hapusSatu = function(index) {{
            arsip.splice(index, 1);
            localStorage.setItem("aca_curhat_list", JSON.stringify(arsip));
            renderArsip();
        }};

        window.hapusSemua = function() {{
            localStorage.removeItem("aca_curhat_list");
            arsip = [];
            renderArsip();
        }};

        // 4. Tampilkan Daftar Catatan + Tombol Hapus
        function renderArsip() {{
            const wadah = document.getElementById("wadah-arsip");
            if (arsip.length === 0) {{
                wadah.innerHTML = "";
                return;
            }}

            let html = `
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                    <span style="font-weight:bold; color:#2d6a4f; font-size:14px;">📜 Catatan & Doa Tersimpan (${{arsip.length}}):</span>
                    <button onclick="hapusSemua()" style="background:#ffe5ec; color:#c9184a; border:1px solid #ffb3c1; border-radius:8px; padding:4px 10px; font-size:12px; font-weight:bold; cursor:pointer;">🗑️ Hapus Semua</button>
                </div>
            `;

            arsip.forEach((item, idx) => {{
                html += `
                    <div style="background: rgba(255,255,255,0.96); border-left: 4px solid #52b788; border-radius: 12px; padding: 12px 14px; margin-bottom: 10px; box-shadow: 0 3px 10px rgba(0,0,0,0.05);">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
                            <span style="font-size: 11px; color: #40916c; font-weight: bold;">🕊️ ${{item.waktu}}</span>
                            <button onclick="hapusSatu(${{idx}})" style="background:transparent; border:none; color:#d90429; font-size:12px; cursor:pointer; font-weight:bold;">🗑️ Hapus</button>
                        </div>
                        <div style="font-size: 14px; color: #212529; white-space: pre-wrap; line-height:1.5;">${{item.teks}}</div>
                    </div>
                `;
            }});
            wadah.innerHTML = html;
        }}

        renderArsip();
    </script>
""", height=300)
