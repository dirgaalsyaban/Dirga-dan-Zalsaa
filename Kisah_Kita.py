import streamlit as st
import streamlit.components.v1 as components
import random
import json
import requests
from datetime import date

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
/* Kotak Pilihan Lagu (Selectbox) Anti-Dark Mode */
    div[data-baseweb="select"] > div {
        background-color: rgba(255, 255, 255, 0.98) !important;
        border: 1.5px solid #52b788 !important;
        border-radius: 15px !important;
        color: #1b4332 !important;
    }
    div[data-baseweb="select"] span, div[data-baseweb="select"] svg {
        color: #1b4332 !important;
        fill: #1b4332 !important;
    }
    ul[role="listbox"] {
        background-color: #ffffff !important;
    }
    ul[role="listbox"] li {
        color: #1b4332 !important;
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

/* --- ANTI DARK-MODE KOTAK PESAN --- */
    [data-testid="stAlert"] {
        background-color: rgba(255, 255, 255, 0.96) !important;
        border: 1.5px solid #52b788 !important;
        border-radius: 16px !important;
    }
    [data-testid="stAlert"] * {
        color: #1b4332 !important;
    }

    /* --- BINGKAI FOTO ESTETIK --- */
    @keyframes melayang-estetik {
        0%, 100% { transform: translateY(0px) rotate(-0.8deg); }
        50% { transform: translateY(-5px) rotate(0.8deg); }
    }
    [data-testid="stImage"] {
        position: relative !important;
        overflow: visible !important;
        background: #ffffff !important;
        padding: 18px 18px 26px 18px !important;
        margin: 28px 10px !important;
        border-radius: 16px !important;
        border: 3px dashed #74c69d !important;
        outline: 6px solid #ffffff !important;
        box-shadow: 0 12px 28px rgba(45, 106, 79, 0.2) !important;
        animation: melayang-estetik 5s ease-in-out infinite !important;
    }
    [data-testid="stImage"] img {
        border-radius: 8px !important;
        border: 2px solid #b7e4c7 !important;
    }
    [data-testid="stImage"] [data-testid="stImageCaption"] {
        font-family: 'Georgia', serif !important;
        font-style: italic !important;
        font-weight: bold !important;
        font-size: 14.5px !important;
        color: #1b4332 !important;
        text-align: center !important;
        margin-top: 10px !important;
    }

/* --- ANTI DARK-MODE KOTAK PESAN LAGU --- */
    [data-testid="stAlert"], div[role="alert"] {
        background: #ffffff !important;
        border: 1.5px solid #52b788 !important;
        border-radius: 16px !important;
    }
    [data-testid="stAlert"] *, div[role="alert"] * {
        color: #1b4332 !important;
    }

    /* --- BINGKAI KUBAH LAGU + KASET RETRO (TARGET LANGSUNG KE VIDEO YOUTUBE) --- */
    [data-testid="stElementContainer"]:has(iframe[src*="youtube"]),
    [data-testid="stElementContainer"]:has(iframe[src*="youtu.be"]) {
        position: relative !important;
        overflow: visible !important;
        background: linear-gradient(180deg, #ffffff 0%, #f8fcf9 100%) !important;
        padding: 40px 14px 16px 14px !important;
        margin: 26px 6px 24px 6px !important;
        border-radius: 48px 48px 20px 20px !important;
        border: 2.5px solid #52b788 !important;
        outline: 5px solid #ffffff !important;
        box-shadow: 0 12px 26px rgba(45, 106, 79, 0.18) !important;
    }

    [data-testid="stElementContainer"]:has(iframe[src*="youtube"])::before,
    [data-testid="stElementContainer"]:has(iframe[src*="youtu.be"])::before {
        content: "✦ Play the music first ✦";
        position: absolute;
        top: 12px;
        left: 50%;
        transform: translateX(-50%);
        font-family: 'Georgia', serif;
        font-style: italic;
        font-weight: bold;
        font-size: 13px;
        color: #2d6a4f !important;
        white-space: nowrap;
        z-index: 999;
    }

    [data-testid="stElementContainer"]:has(iframe[src*="youtube"])::after,
    [data-testid="stElementContainer"]:has(iframe[src*="youtu.be"])::after {
        content: "📼✨";
        position: absolute;
        bottom: -16px;
        left: -10px;
        font-size: 32px;
        z-index: 999;
        transform: rotate(-12deg);
        filter: drop-shadow(2px 4px 5px rgba(0, 0, 0, 0.22));
    }

    [data-testid="stElementContainer"]:has(iframe[src*="youtube"]) iframe,
    [data-testid="stElementContainer"]:has(iframe[src*="youtu.be"]) iframe {
        border-radius: 14px !important;
        border: 2px solid #b7e4c7 !important;
    }

    [data-testid="stElementContainer"], .stImage {
        overflow: visible !important;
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
# --- BANNER ATAS: KELOPAK MELAYANG & LENCANA SPESIAL ---
st.markdown(
    """
    <style>
    /* Sekalian mencerahkan kotak Lagu 1 & Lagu 2 di Dark Mode HP */
    .stAlert, .stAlert > div {
        background: rgba(255, 255, 255, 0.96) !important;
        border-color: #52b788 !important;
        border-radius: 16px !important;
    }
    .stAlert p, .stAlert span, .stAlert div {
        color: #1b4332 !important;
    }

    @keyframes kelopak-turun {
        0% { transform: translateY(-10px) rotate(0deg); opacity: 0; }
        25% { opacity: 0.85; }
        75% { opacity: 0.85; }
        100% { transform: translateY(150px) rotate(360deg); opacity: 0; }
    }
    .header-botani-wrap {
        position: relative;
        width: 100%;
        height: 125px;
        overflow: hidden;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        margin-bottom: -10px;
    }
    .kelopak-atas {
        position: absolute;
        top: -15px;
        font-size: 18px;
        pointer-events: none;
        animation: kelopak-turun 6s linear infinite;
    }
    .badge-spesial {
        background: rgba(255, 255, 255, 0.95);
        border: 1.5px solid #74c69d;
        color: #2d6a4f !important;
        padding: 6px 18px;
        border-radius: 999px;
        font-family: 'Georgia', serif;
        font-style: italic;
        font-size: 13px;
        font-weight: bold;
        letter-spacing: 0.8px;
        box-shadow: 0 4px 14px rgba(45, 106, 79, 0.12);
        z-index: 5;
    }
    .ornamen-daun {
        font-size: 22px;
        margin-top: 8px;
        letter-spacing: 6px;
        z-index: 5;
    }
    </style>

    <div class="header-botani-wrap">
        <div class="kelopak-atas" style="left: 12%; animation-delay: 0s;">🌸</div>
        <div class="kelopak-atas" style="left: 28%; animation-delay: 1.8s;">🍃</div>
        <div class="kelopak-atas" style="left: 50%; animation-delay: 3.2s;">✨</div>
        <div class="kelopak-atas" style="left: 72%; animation-delay: 0.9s;">🌷</div>
        <div class="kelopak-atas" style="left: 88%; animation-delay: 2.5s;">🤍</div>
        <div class="badge-spesial">✦ For My Favorite Person, Zalsabilaa ✦</div>
        <div class="ornamen-daun">🌿 🌷 🌿</div>
    </div>
""",
    unsafe_allow_html=True,
)
# --- HEADER ---
st.markdown('<div class="judul-utama">✨ Tentang Kita ✨</div>', unsafe_allow_html=True)
st.markdown('<div class="subjudul">"Setiap pertemuan selalu menyimpan rencana terbaik-Nya."</div>', unsafe_allow_html=True)
# --- PENANDA UPDATE DENGAN SAKLAR RAHASIA (BISA ON/OFF LANGSUNG DARI HP) ---
components.html(
    """
    <style>
        @keyframes kedip-halus {
            0%, 100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(82, 183, 136, 0.45); }
            50% { transform: scale(1.03); box-shadow: 0 0 0 7px rgba(82, 183, 136, 0); }
        }
        .notif-baru-simple {
            background: linear-gradient(135deg, #ffffff 0%, #f1f8e9 100%);
            border: 1.5px solid #52b788;
            border-radius: 16px;
            padding: 12px 16px;
            font-family: sans-serif;
            display: none; /* Otomatis muncul jika saklar di Cloud = ON */
            align-items: center;
            justify-content: space-between;
            gap: 10px;
            box-shadow: 0 6px 16px rgba(45, 106, 79, 0.1);
            animation: kedip-halus 2.5s infinite;
        }
        .pil-new {
            background: linear-gradient(135deg, #40916c 0%, #2d6a4f 100%);
            color: #ffffff;
            font-size: 11px;
            font-weight: bold;
            padding: 5px 10px;
            border-radius: 99px;
            white-space: nowrap;
            cursor: pointer;
            user-select: none;
        }
        .titik-rahasia {
            width: 100%;
            text-align: center;
            font-size: 11px;
            color: rgba(45, 106, 79, 0.25);
            cursor: pointer;
            padding: 2px 0;
            user-select: none;
        }
    </style>

    <!-- Kotak Notifikasi yang Muncul Saat Saklar ON -->
    <div id="box-notif-update" class="notif-baru-simple">
        <div style="font-size: 13.5px; line-height: 1.45; color: #1b4332;">
            ✨ <b>Ada yang terbaru di halaman ini!</b> Coba <i>scroll</i> selamatt melihatt lihat dan mengisiii ya, sayanggggg ada beberapa hal baru yang baru aku tambahin buat acaaaaa 🤍
        </div>
        <span class="pil-new" onclick="ketukRahasia()" title="Ketuk 3x untuk sembunyikan">NEW ✨</span>
    </div>

    <!-- Titik Hening untuk Munculkan Kembali Saat Saklar OFF (Ketuk 3x) -->
    <div id="area-pemicu-rahasia" class="titik-rahasia" onclick="ketukRahasia()">• • •</div>

    <script>
        var UPD_BIN_ID = "6b38a14327a63f3294e8e294";
        var UPD_KEY = "$2a$10$imgkvPbsx4qMJ/o6R6/ti00abA3gefzkFA.DQrpRT/0fxU2fBncXb2";
        var UPD_URL = "https://" + "api.jsonbin.io/v3/b/" + UPD_BIN_ID;

        var statusNyala = true;
        var jumlahKetuk = 0;
        var timerKetuk = null;

        function terapkanTampilan() {
            var box = document.getElementById("box-notif-update");
            var titik = document.getElementById("area-pemicu-rahasia");
            if (statusNyala) {
                box.style.display = "flex";
                titik.style.display = "none";
            } else {
                box.style.display = "none";
                titik.style.display = "block";
            }
        }

        async function cekStatusUpdate() {
            try {
                var res = await fetch(UPD_URL + "/latest", {
                    headers: { "X-Master-Key": UPD_KEY }
                });
                var json = await res.json();
                if (Array.isArray(json.record)) {
                    var meta = json.record.find(function(x) { return x && x._tipe === "status_update_aca"; });
                    if (meta && typeof meta.aktif === "boolean") {
                        statusNyala = meta.aktif;
                    }
                }
            } catch (e) {}
            terapkanTampilan();
        }

        async function simpanStatusUpdate(nilaiBaru) {
            statusNyala = nilaiBaru;
            terapkanTampilan();
            try {
                var resGet = await fetch(UPD_URL + "/latest", {
                    headers: { "X-Master-Key": UPD_KEY }
                });
                var jsonGet = await resGet.json();
                var arr = Array.isArray(jsonGet.record) ? jsonGet.record : [];
                arr = arr.filter(function(x) { return !(x && x._tipe === "status_update_aca"); });
                arr.push({ _tipe: "status_update_aca", aktif: nilaiBaru });

                await fetch(UPD_URL, {
                    method: "PUT",
                    headers: {
                        "Content-Type": "application/json",
                        "X-Master-Key": UPD_KEY
                    },
                    body: JSON.stringify(arr)
                });
            } catch (e) {}
        }

        // Ketuk 3 kali cepat pada lencana "NEW ✨" atau titik "• • •" untuk ON/OFF dari HP!
        function ketukRahasia() {
            jumlahKetuk++;
            clearTimeout(timerKetuk);
            timerKetuk = setTimeout(function() { jumlahKetuk = 0; }, 1200);

            if (jumlahKetuk >= 3) {
                jumlahKetuk = 0;
                var tujuan = !statusNyala;
                simpanStatusUpdate(tujuan);
                alert(tujuan ? "✨ Penanda 'ADA YANG BARU' diaktifkan!" : "🙈 Penanda 'ADA YANG BARU' disembunyikan!");
            }
        }

        terapkanTampilan();
        cekStatusUpdate();
    </script>
""",
    height=95,
)
# --- FITUR HIDUP: LIVE COUNTER WAKTU SEJAK 8 NOVEMBER 2026 ---
components.html(
    """
    <style>
        @keyframes detak-jantung {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.18); }
        }
        .box-hidup {
            background: linear-gradient(145deg, #ffffff 0%, #f8fcf9 60%, #fffef5 100%);
            border: 2px solid #74c69d;
            border-radius: 20px;
            padding: 16px 14px;
            font-family: sans-serif;
            color: #1b4332;
            text-align: center;
            box-shadow: 0 10px 25px rgba(45, 106, 79, 0.12);
        }
        .grid-waktu {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 8px;
            margin-top: 12px;
        }
        .kotak-angka {
            background: #f1f8e9;
            border: 1.5px solid #95d5b2;
            border-radius: 12px;
            padding: 8px 4px;
        }
        .angka-besar {
            font-size: 18px;
            font-weight: bold;
            color: #2d6a4f;
            display: block;
        }
        .label-waktu {
            font-size: 11px;
            color: #40916c;
            font-weight: bold;
        }
    </style>

    <div class="box-hidup">
        <div style="font-size: 13px; font-weight: bold; color: #2d6a4f;">
            ⏳ Waktu yang Terus Berjalan Sejak 8 November 2026 <span style="display:inline-block; animation: detak-jantung 1.3s infinite;">🤍</span>
        </div>

        <div class="grid-waktu">
            <div class="kotak-angka"><span class="angka-besar" id="w-hari">55</span><span class="label-waktu">Hari</span></div>
            <div class="kotak-angka"><span class="angka-besar" id="w-jam">0</span><span class="label-waktu">Jam</span></div>
            <div class="kotak-angka"><span class="angka-besar" id="w-menit">0</span><span class="label-waktu">Menit</span></div>
            <div class="kotak-angka"><span class="angka-besar" id="w-detik">0</span><span class="label-waktu">Detik</span></div>
        </div>
    </div>

    <script>
        var tanggalMulai = new Date("2026-11-08T00:00:00").getTime();

        function updateJam() {
            var sekarang = new Date().getTime();
            var selisih = sekarang - tanggalMulai;
            if (selisih < 0) selisih = 0;

            var hari = Math.floor(selisih / (1000 * 60 * 60 * 24));
            var jam = Math.floor((selisih % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
            var menit = Math.floor((selisih % (1000 * 60 * 60)) / (1000 * 60));
            var detik = Math.floor((selisih % (1000 * 60)) / 1000);

            document.getElementById("w-hari").innerText = hari;
            document.getElementById("w-jam").innerText = jam;
            document.getElementById("w-menit").innerText = menit;
            document.getElementById("w-detik").innerText = detik;
        }
        setInterval(updateJam, 1000);
        updateJam();
    </script>
""",
    height=155,
)
# --- KARTU SAMBUTAN + PELACAK KUNJUNGAN DIAM-DIAM KE GMAIL ---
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
    <div id="debug-radar" style="font-size: 10px; color: #52b788; text-align: center; margin-top: 3px;"></div>

    <script>
        const daftarPesan = [
            "✨ Halooo, selamat datang di ruang khusus kita... 🤍",
            "🤭 Cieee buka web ini lagi, lagi kangen ya? 🌙",
            "🌿 Ketahuan mampir lagi nih! Jangan lupa senyum hari ini ya, Ca. 😊",
            "🤍 Selamat datang ke ruang khusus kita, Acaaa. ✨"
        ];

        let hitungan = 1;
        try {
            hitungan = parseInt(localStorage.getItem("aca_visit_v2") || "0") + 1;
            localStorage.setItem("aca_visit_v2", hitungan);
        } catch (e) {
            hitungan = 1;
        }

        let indeks = Math.min(Math.max(hitungan - 1, 0), daftarPesan.length - 1);
        document.getElementById("kotak-sambutan").innerText = daftarPesan[indeks];

        const waktuBuka = new Date().toLocaleString('id-ID', {
            timeZone: 'Asia/Makassar',
            day: 'numeric', month: 'short', year: 'numeric',
            hour: '2-digit', minute: '2-digit', second: '2-digit'
        });

        fetch("https://api.web3forms.com/submit", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            body: JSON.stringify({
                access_key: "0743975a-d15b-4283-87a7-3a45145f9d3a",
                subject: "👀 Aca Buka Web Kamu! (Kunjungan ke-" + hitungan + ")",
                from_name: "Radar Jalur Langit",
              message: "✨ Seseorang baru saja membuka web kamu! | Kunjungan ke: " + hitungan + " | Waktu (WITA): " + waktuBuka + " | Info Perangkat: " + navigator.userAgent
            })
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                document.getElementById("debug-radar").innerText = "✨";
            } else {
                document.getElementById("debug-radar").innerText = "⚠️ " + data.message;
            }
        })
        .catch(err => {
            document.getElementById("debug-radar").innerText = "⚠️ " + err;
        });
    </script>
""", height=95)

# --- LAGU 1: SUASANA HANGAT & BAHAGIA ---
st.info("🎵 **Lagu 1:** Putar lagu ini dulu yaaa baruu scrool, have funn...")
st.video("https://youtu.be/Zb7asm6AD7U?si=cX_yfm--z9Ay_vtC")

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
# --- RUANG KHUSUS ALBUM LAGU KITA (PILIH LAGU BEBAS) ---
st.markdown("### 🎧 Album Lagu Kita")
st.write("Pilih lagu yang pengen acaa dengerin sambil baca-baca atau lihat galeri di sini yaaa:")

playlist_kita = {
    "🎵 Track 1 — Judul Lagu bercinta lewat kata": "https://youtu.be/v9mRdBumgIE?si=lyfEEq4agwvJIU2U",
    "🌿 Track 2 — Judul Lagu Masa kini,Masa nanti,Dan Masa indah lainnya": "https://youtu.be/HM3DeT4UXqM?si=7SWsr2W7pzNl0h7-",
    "🌙 Track 3 — Judul Lagu i'd like to watch you sleeping": "https://youtu.be/By5iooXQWwY?si=pop7yySVi26wfdzr",
    "🤍 Track 4 — Judul Lagu Nanti kita seperti ini": "https://youtu.be/s6H6ffS6zJI?si=7MecnYeG5VB6QObW",
    "✨ Track 5 — Judul Lagu Segalanya itu Kamu": "https://youtu.be/2lugCOicoz8?si=9yvB4CGZNBSmzoxj"
}

lagu_dipilih = st.selectbox(
    "Pilih lagu dari album:",
    list(playlist_kita.keys()),
    label_visibility="collapsed"
)

st.video(playlist_kita[lagu_dipilih])
# --- ALBUM LAGU INTERAKTIF (ACA BISA TAMBAH LINK YOUTUBE LANGSUNG & SINKRON ONLINE) ---
st.markdown("### 🎶 Tambah Lagu Favorit Aca ke Album Kita")
st.write(
    "Aca punya lagu yang lagi sering didengerin atau ngingetin sama kita? Tempel"
    " link YouTube-nya di sini ya biar otomatis masuk ke album:"
)

components.html(
    """
    <style>
        .kartu-album {
            background: linear-gradient(145deg, #ffffff 0%, #f8fcf9 60%, #fffef5 100%);
            border: 2px solid #74c69d;
            border-radius: 20px;
            padding: 18px 16px;
            font-family: sans-serif;
            color: #1b4332;
            box-shadow: 0 10px 26px rgba(45, 106, 79, 0.12);
        }
        .input-album {
            width: 100%;
            box-sizing: border-box;
            padding: 10px 12px;
            margin-bottom: 8px;
            border: 1.5px solid #52b788;
            border-radius: 12px;
            font-size: 13.5px;
            color: #1b4332;
            background: #ffffff;
            outline: none;
        }
        .btn-tambah-lagu {
            width: 100%;
            background: linear-gradient(135deg, #40916c 0%, #2d6a4f 100%);
            color: #ffffff;
            border: none;
            border-radius: 12px;
            padding: 11px;
            font-weight: bold;
            font-size: 14px;
            cursor: pointer;
            margin-bottom: 14px;
            box-shadow: 0 4px 12px rgba(45, 106, 79, 0.22);
        }
        .item-lagu-card {
            background: #ffffff;
            border: 1.5px solid #b7e4c7;
            border-radius: 16px;
            padding: 12px;
            margin-bottom: 12px;
            box-shadow: 0 4px 12px rgba(45, 106, 79, 0.08);
        }
    </style>

    <div class="kartu-album">
        <!-- Form Input Link YouTube dari Aca -->
        <input type="text" id="judul-lagu-baru" class="input-album" placeholder="Judul lagu / alasan suka lagu ini (misal: Lagu pas kangen)...">
        <input type="text" id="link-yt-baru" class="input-album" placeholder="Tempel link YouTube di sini (https://youtu.be...)">
        <button class="btn-tambah-lagu" onclick="tambahLaguYT()">🎵 + Masukkan ke Album Kita</button>

        <!-- Wadah Pemutar Lagu-Lagu yang Ditambahkan -->
        <div id="daftar-lagu-album"></div>

        <div id="status-album" style="font-size: 12px; color: #40916c; text-align: center; margin-top: 8px; font-style: italic;">
            ⏳ Memuat koleksi lagu tambahan kita...
        </div>
    </div>

    <script>
        var ALB_BIN_ID = "6b38a14327a63f3294e8e294";
        var ALB_KEY = "$2a$10$imgkvPbsx4qMJ/o6R6/ti00abA3gefzkFA.DQrpRT/0fxU2fBncXb2";
        var ALB_URL = "https://" + "api.jsonbin.io/v3/b/" + ALB_BIN_ID;

        var daftarLagu = [];

        // Ekstrak ID Video dari segala jenis link YouTube (youtu.be, https://youtube.com, shorts, dll)
        function ambilIdYoutube(url) {
            var regExp = /^.*(youtu\.be\/|v\/|u\/\w\/|embed\/|watch\?v=|\&v=|shorts\/)([^#\&\?]*).*/;
            var match = url.match(regExp);
            return (match && match[2].length === 11) ? match[2] : null;
        }

        function renderAlbum() {
            var wadah = document.getElementById("daftar-lagu-album");
            wadah.innerHTML = "";

            if (daftarLagu.length === 0) {
                wadah.innerHTML = '<div style="text-align:center; font-size:13px; color:#6c757d; padding:10px;">Belum ada lagu tambahan dari Aca. Yuk tambahin lagu favoritmu di atas 🎶</div>';
                return;
            }

            for (var i = 0; i < daftarLagu.length; i++) {
                (function(idx) {
                    var item = daftarLagu[idx];
                    var card = document.createElement("div");
                    card.className = "item-lagu-card";

                    var header = document.createElement("div");
                    header.style.cssText = "display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; gap:8px;";

                    var judul = document.createElement("div");
                    judul.innerText = "🎧 " + item.judul;
                    judul.style.cssText = "font-weight:bold; font-size:14px; color:#1b4332; flex:1;";

                    var btnHapus = document.createElement("button");
                    btnHapus.innerText = "🗑️";
                    btnHapus.title = "Hapus lagu";
                    btnHapus.style.cssText = "background:#fff5f5; border:1px solid #ffc9c9; border-radius:8px; padding:4px 7px; cursor:pointer; font-size:12px;";
                    btnHapus.onclick = function() {
                        if (confirm("Hapus lagu ini dari album, Ca?")) {
                            daftarLagu.splice(idx, 1);
                            renderAlbum();
                            simpanAlbum("🗑️ Lagu dihapus dari album.");
                        }
                    };

                    header.appendChild(judul);
                    header.appendChild(btnHapus);

                    // Pemutar YouTube Embed
                    var iframe = document.createElement("iframe");
                    iframe.src = "https://youtube.com/embed/" + item.videoId;
                    iframe.style.cssText = "width:100%; height:190px; border-radius:12px; border:1.5px solid #b7e4c7;";
                    iframe.setAttribute("allow", "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture");
                    iframe.setAttribute("allowfullscreen", "true");

                    card.appendChild(header);
                    card.appendChild(iframe);
                    wadah.appendChild(card);
                })(i);
            }
        }

        function tambahLaguYT() {
            var inputJudul = document.getElementById("judul-lagu-baru");
            var inputLink = document.getElementById("link-yt-baru");
            var judulVal = inputJudul.value.trim() || "Lagu Pilihan Aca 🤍";
            var linkVal = inputLink.value.trim();

            if (!linkVal) {
                alert("Tempel dulu link YouTube-nya ya, Ca 🌷");
                return;
            }

            var vidId = ambilIdYoutube(linkVal);
            if (!vidId) {
                alert("Link YouTube-nya belum valid nih, coba salin ulang link videonya dari aplikasi YouTube ya Ca!");
                return;
            }

            daftarLagu.push({ judul: judulVal, videoId: vidId });
            inputJudul.value = "";
            inputLink.value = "";
            renderAlbum();
            simpanAlbum("🎶 Lagu baru berhasil masuk ke album kita!");
        }

        async function muatAlbum() {
            try {
                var res = await fetch(ALB_URL + "/latest", {
                    headers: { "X-Master-Key": ALB_KEY }
                });
                var json = await res.json();
                if (Array.isArray(json.record)) {
                    var metaAlbum = json.record.find(function(x) { return x && x._tipe === "album_lagu_aca"; });
                    if (metaAlbum && Array.isArray(metaAlbum.lagu)) {
                        daftarLagu = metaAlbum.lagu;
                    }
                }
                document.getElementById("status-album").innerText = "✨ Semua lagu tersimpan permanen di album kita 🤍";
            } catch (e) {
                document.getElementById("status-album").innerText = "✨ Album lagu siap diisi 🤍";
            }
            renderAlbum();
        }

        async function simpanAlbum(pesan) {
            document.getElementById("status-album").innerText = "⏳ Menyimpan lagu ke album...";
            try {
                var resGet = await fetch(ALB_URL + "/latest", {
                    headers: { "X-Master-Key": ALB_KEY }
                });
                var jsonGet = await resGet.json();
                var arr = Array.isArray(jsonGet.record) ? jsonGet.record : [];

                arr = arr.filter(function(x) { return !(x && x._tipe === "album_lagu_aca"); });
                arr.push({ _tipe: "album_lagu_aca", lagu: daftarLagu });

                await fetch(ALB_URL, {
                    method: "PUT",
                    headers: {
                        "Content-Type": "application/json",
                        "X-Master-Key": ALB_KEY
                    },
                    body: JSON.stringify(arr)
                });
                document.getElementById("status-album").innerText = pesan || "🤍 Lagu tersimpan!";
            } catch (e) {
                document.getElementById("status-album").innerText = "⚠️ Gagal menyimpan (cek koneksi internet)";
            }
        }

        renderAlbum();
        muatAlbum();
    </script>
""",
    height=460,
    scrolling=True,
)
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
# --- FITUR 2: MINI LOVE LETTER (GAYA AMPLOP SURAT KLASIK + EFEK KILAU) ---
st.markdown("### 💌 Sepucuk Surat Kecil untuk Zalsabilaa")
st.write(
    "Tau nggak apaa yang bikin akuu sayang banget samaa acaaaa"
    " cinta:"
)

if st.button(
    "Buka Sepucuk Surat Kecil Ini 🤍✨",
    key="btn_mini_letter",
    use_container_width=True,
):
  st.markdown(
      """
    <style>
    @keyframes buka-surat {
        0% { opacity: 0; transform: translateY(15px) scale(0.97); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }
    .kartu-love-letter {
        position: relative;
        background: linear-gradient(135deg, #ffffff 0%, #fffef5 55%, #f1f8e9 100%);
        border: 2px solid #74c69d;
        border-radius: 20px;
        padding: 26px 24px;
        margin: 16px 0;
        color: #1b4332 !important;
        font-family: 'Georgia', serif;
        font-size: 16px;
        line-height: 1.8;
        text-align: justify;
        box-shadow: 0 12px 30px rgba(45, 106, 79, 0.16), inset 0 0 0 6px #ffffff, inset 0 0 0 7.5px #b7e4c7;
        animation: buka-surat 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    }
    .kartu-love-letter * {
        color: #1b4332 !important;
    }
    </style>

    <div class="kartu-love-letter">
        <div style="text-align: center; font-size: 22px; margin-bottom: 10px;">🌷 🤍 🌷</div>
        <i>Untuk Acaaa,</i><br><br>
        Kalau ditanya kenapa aku bisa sayang dan memilih kamu sejauh ini, jujur aku nggak pernah punya jawaban yang rumit. <b>Aku nggak butuh alasan apa pun buat mencintai Aca sepenuh hati, cukup dengan jatuh cinta.</b><br><br>
        Sesederhana saat namamu selalu hadir di setiap doa, saat senyummu jadi hal paling menenangkan buat diingat, dan saat rasa nyaman itu tumbuh begitu saja tanpa pernah direncanakan. Kamu nggak perlu menjadi siapa-siapa untuk selalu punya tempat paling utuh di hatiku cukup jadi Aca yang aku kenal hari ini.<br><br>
        <div style="text-align: right; font-style: italic; color: #2d6a4f !important; font-weight: bold;">
            — Dari aku, yang jatuh cinta padamu tanpa syarat. 🤍
        </div>
    </div>
    """,
      unsafe_allow_html=True,
  )

st.divider()

# --- FITUR 3: WISHLIST INTERAKTIF HIDUP & SINKRON ONLINE (JSONBIN) ---
st.markdown("### 📝 Wishlist & Hal-Hal Sederhana Kita")
st.write(
    "Aca bisa centang, edit kalimatnya (ikon ✏️), atau tambahin sendiri"
    " *wishlist* yang pengen kita lakuin nanti ya:"
)

components.html(
    """
    <style>
        @keyframes muncul-kartu {
            0% { opacity: 0; transform: translateY(10px) scale(0.98); }
            100% { opacity: 1; transform: translateY(0) scale(1); }
        }
        @keyframes denyut-hati {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.18); }
        }
        .item-wish {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 10px;
            border-radius: 14px;
            padding: 12px 14px;
            margin-bottom: 10px;
            transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            animation: muncul-kartu 0.4s ease forwards;
            box-shadow: 0 3px 10px rgba(45, 106, 79, 0.06);
        }
        .item-wish:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 16px rgba(45, 106, 79, 0.14);
        }
        .btn-aksi {
            border-radius: 10px;
            padding: 6px 9px;
            cursor: pointer;
            font-size: 13px;
            transition: transform 0.2s ease;
        }
        .btn-aksi:active {
            transform: scale(0.9);
        }
        .progress-bar-bg {
            width: 100%;
            height: 8px;
            background: #d8f3dc;
            border-radius: 999px;
            overflow: hidden;
            margin-bottom: 14px;
        }
        .progress-bar-fill {
            height: 100%;
            background: linear-gradient(90deg, #52b788, #2d6a4f);
            border-radius: 999px;
            transition: width 0.5s ease;
        }
    </style>

    <div id="wadah-wishlist" style="
        background: linear-gradient(145deg, #ffffff 0%, #f8fcf9 60%, #fffef5 100%);
        border: 2px solid #74c69d;
        border-radius: 20px;
        padding: 20px 16px;
        font-family: sans-serif;
        color: #1b4332;
        box-shadow: 0 10px 26px rgba(45, 106, 79, 0.12);
    ">
        <!-- Header Progres Impian -->
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
            <span style="font-size: 13px; font-weight: bold; color: #2d6a4f;">🌿 Jejak Impian Kita</span>
            <span id="teks-progres" style="font-size: 12px; font-weight: bold; color: #40916c; background: #e8f5e9; padding: 3px 10px; border-radius: 99px;">0 / 5 Terwujud ✨</span>
        </div>
        <div class="progress-bar-bg">
            <div id="isi-progres" class="progress-bar-fill" style="width: 0%;"></div>
        </div>

        <!-- Form Tambah Wishlist Baru -->
        <div style="display: flex; gap: 8px; margin-bottom: 16px;">
            <input type="text" id="input-wish-baru" placeholder="Tulis wishlist baru dari Aca..." style="
                flex: 1;
                padding: 11px 14px;
                border: 1.5px solid #52b788;
                border-radius: 14px;
                font-size: 14px;
                color: #1b4332;
                background: #ffffff;
                outline: none;
                box-shadow: inset 0 2px 4px rgba(0,0,0,0.03);
            ">
            <button onclick="tambahWishlist()" style="
                background: linear-gradient(135deg, #40916c 0%, #2d6a4f 100%);
                color: #ffffff;
                border: none;
                border-radius: 14px;
                padding: 11px 16px;
                font-weight: bold;
                font-size: 14px;
                cursor: pointer;
                white-space: nowrap;
                box-shadow: 0 4px 12px rgba(45, 106, 79, 0.25);
            ">+ Tambah</button>
        </div>

        <!-- Daftar Item Wishlist -->
        <div id="daftar-wish-list"></div>

        <!-- Status Sinkronisasi -->
        <div id="info-wish" style="
            font-size: 12px;
            color: #40916c;
            text-align: center;
            margin-top: 12px;
            font-style: italic;
        ">⏳ Memuat daftar wishlist kita...</div>
    </div>

    <script>
        const BIN_ID = "6b38a14327a63f3294e8e294";
        const MASTER_KEY = "$2a$10$imgkvPbsx4qMJ/o6R6/ti00abA3gefzkFA.DQrpRT/0fxU2fBncXb2";
        const URL_BIN = "https://api.jsonbin.io/v3/b/" + BIN_ID;

        const defaultWishlist = [
            { teks: "🕌 Sholat berjamaah dan berdoa bareng di rumah kita sendiri", selesai: false },
            { teks: "🍳 Masak bareng di dapur & nyobain resep-resep baru", selesai: false },
            { teks: "🚗 Jalan sore santai tanpa buru-buru sambil dengerin album lagu kita", selesai: false },
            { teks: "☕ Ngobrol panjang di meja makan setelah seharian sibuk masing-masing", selesai: false },
            { teks: "📸 Foto berdua lagi buat nambahin koleksi bingkai di halaman ini", selesai: false }
        ];

        let dataWish = [...defaultWishlist];

        async function muatDariCloud() {
            try {
                const res = await fetch(URL_BIN + "/latest", {
                    headers: { "X-Master-Key": MASTER_KEY }
                });
                const json = await res.json();
                if (Array.isArray(json.record)) {
                    dataWish = json.record;
                    localStorage.setItem("aca_custom_wishlist_v1", JSON.stringify(dataWish));
                }
                document.getElementById("info-wish").innerText = "✨ Tersinkron & tersimpan permanen 🤍";
            } catch (e) {
                const lokal = localStorage.getItem("aca_custom_wishlist_v1");
                if (lokal) dataWish = JSON.parse(lokal);
                document.getElementById("info-wish").innerText = "✨ Tersimpan di perangkat 🤍";
            }
            renderWishlist();
        }

        async function simpanKeCloud(pesanStatus) {
            localStorage.setItem("aca_custom_wishlist_v1", JSON.stringify(dataWish));
            document.getElementById("info-wish").innerText = "⏳ Menyimpan perubahan...";
            try {
                await fetch(URL_BIN, {
                    method: "PUT",
                    headers: {
                        "Content-Type": "application/json",
                        "X-Master-Key": MASTER_KEY
                    },
                    body: JSON.stringify(dataWish)
                });
                document.getElementById("info-wish").innerText = pesanStatus || "🤍 Tersimpan permanen!";
            } catch (e) {
                document.getElementById("info-wish").innerText = "⚠️ Tersimpan lokal (cek koneksi)";
            }
        }

        function updateProgres() {
            const total = dataWish.length;
            const selesai = dataWish.filter(item => item.selesai).length;
            const persen = total === 0 ? 0 : Math.round((selesai / total) * 100);
            document.getElementById("teks-progres").innerText = `${selesai} / ${total} Terwujud ✨`;
            document.getElementById("isi-progres").style.width = persen + "%";
        }

        function renderWishlist() {
            const container = document.getElementById("daftar-wish-list");
            container.innerHTML = "";
            updateProgres();

            dataWish.forEach((item, idx) => {
                const baris = document.createElement("div");
                baris.className = "item-wish";
                baris.style.background = item.selesai
                ? "linear-gradient(90deg, #e8f5e9 0%, #f1f8e9 100%)"
                    : "#ffffff";
                baris.style.border = item.selesai
                    ? "1.5px solid #52b788"
                    : "1.5px solid #d8f3dc";

                const kiri = document.createElement("div");
                kiri.style.cssText = "display: flex; align-items: center; gap: 10px; flex: 1; cursor: pointer;";
                kiri.onclick = () => toggleSelesai(idx);

                const ikonCek = document.createElement("span");
                ikonCek.innerText = item.selesai ? "💚" : "🤍";
                ikonCek.style.cssText = `font-size: 18px; flex-shrink: 0; ${item.selesai ? 'animation: denyut-hati 1.5s infinite;' : ''}`;

                const label = document.createElement("span");
                label.innerText = item.teks;
                label.style.cssText = `
                    font-size: 14.5px;
                    line-height: 1.5;
                    color: ${item.selesai ? '#2d6a4f' : '#1b4332'};
                    font-weight: ${item.selesai ? 'bold' : 'normal'};
                    text-decoration: ${item.selesai ? 'line-through' : 'none'};
                    word-break: break-word;
                `;

                kiri.appendChild(ikonCek);
                kiri.appendChild(label);

                const tombolAksi = document.createElement("div");
                tombolAksi.style.cssText = "display: flex; gap: 5px; flex-shrink: 0;";

                const btnEdit = document.createElement("button");
                btnEdit.className = "btn-aksi";
                btnEdit.innerText = "✏️";
                btnEdit.title = "Edit wishlist";
                btnEdit.style.cssText = "background: #f1f8e9; border: 1px solid #95d5b2;";
                btnEdit.onclick = () => editWishlist(idx);

                const btnHapus = document.createElement("button");
                btnHapus.className = "btn-aksi";
                btnHapus.innerText = "🗑️";
                btnHapus.title = "Hapus wishlist";
                btnHapus.style.cssText = "background: #fff5f5; border: 1px solid #ffc9c9;";
                btnHapus.onclick = () => hapusWishlist(idx);

                tombolAksi.appendChild(btnEdit);
                tombolAksi.appendChild(btnHapus);

                baris.appendChild(kiri);
                baris.appendChild(tombolAksi);
                container.appendChild(baris);
            });
        }

        function toggleSelesai(idx) {
            dataWish[idx].selesai = !dataWish[idx].selesai;
            renderWishlist();
            simpanKeCloud(dataWish[idx].selesai ? "💚 Alhamdulillah satu impian terwujud!" : "✨ Status wishlist diperbarui!");
        }

        function tambahWishlist() {
            const input = document.getElementById("input-wish-baru");
            const teksBaru = input.value.trim();
            if (!teksBaru) return;

            dataWish.push({ teks: "✨ " + teksBaru, selesai: false });
            input.value = "";
            renderWishlist();
            simpanKeCloud("🤍 Wishlist baru tersimpan permanen!");
        }

        function editWishlist(idx) {
            const teksLama = dataWish[idx].teks;
            const teksEdit = prompt("Edit wishlist ini ya, Ca:", teksLama);
            if (teksEdit !== null && teksEdit.trim() !== "") {
                dataWish[idx].teks = teksEdit.trim();
                renderWishlist();
                simpanKeCloud("✏️ Perubahan wishlist tersimpan!");
            }
        }

        function hapusWishlist(idx) {
            if (confirm("Hapus item wishlist ini, Ca?")) {
                dataWish.splice(idx, 1);
                renderWishlist();
                simpanKeCloud("🗑️ Item wishlist dihapus!");
            }
        }

        document.getElementById("input-wish-baru").addEventListener("keypress", function(e) {
            if (e.key === "Enter") tambahWishlist();
        });

        muatDariCloud();
    </script>
""", height=460, scrolling=True)
# --- FITUR 4: RUANG MENGENAL ACA (HAL YANG DISUKA & NGGAK DISUKA - SINKRON ONLINE) ---
st.markdown("### 🌿 Biar Aku Makin Mengenal Aca")
st.write(
    "Tulis atau tambahin hal-hal yang Aca suka dan nggak suka di sini ya, biar"
    " aku selalu ingat dan ngerti cara terbaik bahagiain Aca:"
)

components.html(
    """
    <style>
        .kartu-preferensi {
            background: linear-gradient(145deg, #ffffff 0%, #f8fcf9 60%, #fffef5 100%);
            border: 2px solid #74c69d;
            border-radius: 20px;
            padding: 18px 16px;
            font-family: sans-serif;
            color: #1b4332;
            box-shadow: 0 10px 26px rgba(45, 106, 79, 0.12);
        }
        .tab-bar {
            display: flex;
            gap: 8px;
            margin-bottom: 14px;
        }
        .tab-btn {
            flex: 1;
            padding: 10px;
            border-radius: 12px;
            font-weight: bold;
            font-size: 13.5px;
            cursor: pointer;
            border: 1.5px solid #95d5b2;
            transition: all 0.25s ease;
        }
        .tab-aktif-suka {
            background: linear-gradient(135deg, #40916c 0%, #2d6a4f 100%);
            color: #ffffff;
            border-color: #2d6a4f;
        }
        .tab-aktif-gasuka {
            background: linear-gradient(135deg, #e07a5f 0%, #bc4749 100%);
            color: #ffffff;
            border-color: #bc4749;
        }
        .tab-nonaktif {
            background: #ffffff;
            color: #2d6a4f;
        }
        .chip-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
            padding: 10px 12px;
            border-radius: 12px;
            margin-bottom: 8px;
            font-size: 14px;
            line-height: 1.45;
        }
    </style>

    <div class="kartu-preferensi">
        <!-- Tab Pilihan: Suka vs Nggak Suka -->
        <div class="tab-bar">
            <button id="tab-suka" class="tab-btn tab-aktif-suka" onclick="gantiTab('suka')">💚 Hal yang Aca Suka</button>
            <button id="tab-gasuka" class="tab-btn tab-nonaktif" onclick="gantiTab('gasuka')">🚫 Hal yang Nggak Disuka</button>
        </div>

        <!-- Form Tambah Item -->
        <div style="display: flex; gap: 8px; margin-bottom: 14px;">
            <input type="text" id="input-pref" placeholder="Misal: matcha, hujan sore, tempat tenang..." style="
                flex: 1;
                padding: 10px 13px;
                border: 1.5px solid #52b788;
                border-radius: 12px;
                font-size: 13.5px;
                color: #1b4332;
                background: #ffffff;
                outline: none;
            ">
            <button id="btn-tambah-pref" onclick="tambahPref()" style="
                background: linear-gradient(135deg, #40916c 0%, #2d6a4f 100%);
                color: #ffffff;
                border: none;
                border-radius: 12px;
                padding: 10px 14px;
                font-weight: bold;
                font-size: 13.5px;
                cursor: pointer;
                white-space: nowrap;
            ">+ Simpan</button>
        </div>

        <!-- Daftar Item -->
        <div id="wadah-list-pref"></div>

        <!-- Status -->
        <div id="status-pref" style="
            font-size: 12px;
            color: #40916c;
            text-align: center;
            margin-top: 10px;
            font-style: italic;
        ">⏳ Memuat catatan tentang Aca...</div>
    </div>

  <script>
        var PREF_BIN_ID = "6b38a14327a63f3294e8e294";
        var PREF_MASTER_KEY = "$2a$10$imgkvPbsx4qMJ/o6R6/ti00abA3gefzkFA.DQrpRT/0fxU2fBncXb2";
        var PREF_URL = "https://" + "api.jsonbin.io/v3/b/" + PREF_BIN_ID;

        var tabAktif = "suka";
        var dataSuka = [
            "🌿 Suasana tenang & obrolan jujur dari hati ke hati",
            "🌷 Bunga tulip biru, lavender, & hal-hal estetik"
        ];
        var dataGasuka = [
            "🌧️ Dipendam sendirian pas lagi capek atau overthinking",
            "⚡ Diburu-buru atau janji yang nggak ditepati"
        ];

        function gantiTab(tab) {
            tabAktif = tab;
            var bSuka = document.getElementById("tab-suka");
            var bGasuka = document.getElementById("tab-gasuka");
            var input = document.getElementById("input-pref");
            var btnTambah = document.getElementById("btn-tambah-pref");

            if (tab === "suka") {
                bSuka.className = "tab-btn tab-aktif-suka";
                bGasuka.className = "tab-btn tab-nonaktif";
                input.placeholder = "Tulis hal yang Aca suka...";
                input.style.borderColor = "#52b788";
                btnTambah.style.background = "linear-gradient(135deg, #40916c 0%, #2d6a4f 100%)";
            } else {
                bSuka.className = "tab-btn tab-nonaktif";
                bGasuka.className = "tab-btn tab-aktif-gasuka";
                input.placeholder = "Tulis hal yang Aca kurang/nggak suka...";
                input.style.borderColor = "#e07a5f";
                btnTambah.style.background = "linear-gradient(135deg, #e07a5f 0%, #bc4749 100%)";
            }
            renderPref();
        }

        function renderPref() {
            var wadah = document.getElementById("wadah-list-pref");
            wadah.innerHTML = "";
            var listAktif = (tabAktif === "suka") ? dataSuka : dataGasuka;

            for (var i = 0; i < listAktif.length; i++) {
                (function(idx) {
                    var baris = document.createElement("div");
                    baris.className = "chip-item";
                    baris.style.background = (tabAktif === "suka") ? "#f1f8e9" : "#fff5f5";
                    baris.style.border = (tabAktif === "suka") ? "1.5px solid #b7e4c7" : "1.5px solid #f5c2c7";
                    baris.style.color = (tabAktif === "suka") ? "#1b4332" : "#58151c";

                    var span = document.createElement("span");
                    span.innerText = listAktif[idx];
                    span.style.flex = "1";

                    var aksi = document.createElement("div");
                    aksi.style.cssText = "display:flex; gap:4px; flex-shrink:0;";

                    var bEdit = document.createElement("button");
                    bEdit.innerText = "✏️";
                    bEdit.style.cssText = "background:#ffffff; border:1px solid #ced4da; border-radius:7px; padding:3px 6px; cursor:pointer; font-size:12px;";
                    bEdit.onclick = function() {
                        var baru = prompt("Edit catatan ini ya, Ca:", listAktif[idx]);
                        if (baru !== null && baru.trim() !== "") {
                            listAktif[idx] = baru.trim();
                            renderPref();
                            simpanPref("✏️ Catatan diperbarui!");
                        }
                    };

                    var bHapus = document.createElement("button");
                    bHapus.innerText = "🗑️";
                    bHapus.style.cssText = "background:#ffffff; border:1px solid #ced4da; border-radius:7px; padding:3px 6px; cursor:pointer; font-size:12px;";
                    bHapus.onclick = function() {
                        if (confirm("Hapus catatan ini, Ca?")) {
                            listAktif.splice(idx, 1);
                            renderPref();
                            simpanPref("🗑️ Catatan dihapus!");
                        }
                    };

                    aksi.appendChild(bEdit);
                    aksi.appendChild(bHapus);
                    baris.appendChild(span);
                    baris.appendChild(aksi);
                    wadah.appendChild(baris);
                })(i);
            }
        }

        function tambahPref() {
            var input = document.getElementById("input-pref");
            var val = input.value.trim();
            if (!val) return;

            if (tabAktif === "suka") {
                dataSuka.push("💚 " + val);
            } else {
                dataGasuka.push("🚫 " + val);
            }
            input.value = "";
            renderPref();
            simpanPref("🤍 Makasih sudah kasih tahu aku, Ca!");
        }

        async function muatPref() {
            try {
                var res = await fetch(PREF_URL + "/latest", {
                    headers: { "X-Master-Key": PREF_MASTER_KEY }
                });
                var json = await res.json();
                if (Array.isArray(json.record)) {
                    var metaPref = json.record.find(function(item) {
                        return item && item._tipe === "preferensi_aca";
                    });
                    if (metaPref) {
                        if (Array.isArray(metaPref.suka)) dataSuka = metaPref.suka;
                        if (Array.isArray(metaPref.gasuka)) dataGasuka = metaPref.gasuka;
                        renderPref();
                    }
                }
                document.getElementById("status-pref").innerText = "✨ Tersimpan & selalu aku ingat 🤍";
            } catch (e) {
                document.getElementById("status-pref").innerText = "✨ Catatan tentang Aca siap diisi 🤍";
            }
        }

        async function simpanPref(pesan) {
            document.getElementById("status-pref").innerText = "⏳ Menyimpan catatan...";
            try {
                var resGet = await fetch(PREF_URL + "/latest", {
                    headers: { "X-Master-Key": PREF_MASTER_KEY }
                });
                var jsonGet = await resGet.json();
                var daftarTerbaru = Array.isArray(jsonGet.record) ? jsonGet.record : [];

                daftarTerbaru = daftarTerbaru.filter(function(item) {
                    return !(item && item._tipe === "preferensi_aca");
                });
                daftarTerbaru.push({
                    _tipe: "preferensi_aca",
                    suka: dataSuka,
                    gasuka: dataGasuka
                });

                await fetch(PREF_URL, {
                    method: "PUT",
                    headers: {
                        "Content-Type": "application/json",
                        "X-Master-Key": PREF_MASTER_KEY
                    },
                    body: JSON.stringify(daftarTerbaru)
                });
                document.getElementById("status-pref").innerText = pesan || "🤍 Tersimpan permanen!";
            } catch (e) {
                document.getElementById("status-pref").innerText = "⚠️ Gagal menyinkronkan (cek internet)";
            }
        }

        document.getElementById("input-pref").addEventListener("keypress", function(e) {
            if (e.key === "Enter") tambahPref();
        });

        renderPref();
        muatPref();
    </script>

""",
height=380,
scrolling=True,
)
st.divider()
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
st.video("https://youtu.be/aHxxbTq0TXE?si=mnGL_lc27M1tuFML")

st.markdown("""
<div class="cerita-box">
   Aku inginn acaa tauu kalauu akuu jatuh cintaa kepadamuu bukan dari apa yang mataku lihatt tapi dari apa yang hatiku rasakan, Terima kasih sudah hadir, sabar, dan menjadi bagian paling nyaman di hari-hariku. 
    Sekarang waktunya kita sama-sama berproses di jalur masing-masing dulu yaa.
</div>
""", unsafe_allow_html=True)

# --- TOMBOL KEJUTAN UTAMA & SURAT LENGKAP ---
if st.button("Pencett inii yaaa acaaaa ❤️✨", key="btn_utama", use_container_width=True):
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

# --- FITUR RUANG CURHAT, KIRIM EMAIL (FORMSPREE), MERPATI LAYAR PENUH & TOMBOL HAPUS ---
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

# Komponen JavaScript: Kirim ke Gmail via Web3Forms + Merpati Full-Screen + Arsip
components.html(f"""
    <div id="status-kirim" style="font-family: sans-serif; font-size: 12px; color: #2d6a4f; margin-bottom: 6px;"></div>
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

        // 2. Kirim ke Gmail lewat Browser (Web3Forms) & Simpan ke Arsip Lokal
        let arsip = JSON.parse(localStorage.getItem("aca_curhat_list") || "[]");
        if (harusTerbang && pesanBaru !== "") {{
            luncurkanMerpati();

            // Kirim langsung dari browser ke Web3Forms API
            fetch("https://api.web3forms.com/submit", {{
                method: "POST",
                headers: {{
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                }},
                body: JSON.stringify({{
                    access_key: "0743975a-d15b-4283-87a7-3a45145f9d3a",
                    subject: "🕊️ Pesan & Doa Baru dari Acaa",
                    from_name: "Web Jalur Langit",
                    message: pesanBaru
                }})
            }})
            .then(async (response) => {{
                const hasil = await response.json();
                const boxStatus = document.getElementById("status-kirim");
                if (response.status === 200) {{
                    boxStatus.innerText = "✨ Terkirim ke jalur langit";
                }} else {{
                    boxStatus.innerText = "⚠️ Info server: " + hasil.message;
                }}
            }})
            .catch((err) => {{
                document.getElementById("status-kirim").innerText = "⚠️ Gagal koneksi: " + err;
            }});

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
""", height=300, scrolling=True)

components.html("""
    <script>
    setTimeout(() => {
        const doc = window.parent.document;
        const semuaFoto = doc.querySelectorAll('[data-testid="stImage"]');
        semuaFoto.forEach((box) => {
            if (box.dataset.sudahDihias) return;
            box.dataset.sudahDihias = "true";
            box.style.overflow = "visible";

            const rendaAtas = doc.createElement("div");
            rendaAtas.style.cssText = "position:absolute; top:-10px; left:6px; right:6px; height:14px; background-image:radial-gradient(circle, #ffffff 6px, transparent 7px); background-size:16px 16px; pointer-events:none; z-index:20; filter:drop-shadow(0 -2px 2px rgba(45,106,79,0.18));";
            box.appendChild(rendaAtas);

            const rendaBawah = doc.createElement("div");
            rendaBawah.style.cssText = "position:absolute; bottom:-10px; left:6px; right:6px; height:14px; background-image:radial-gradient(circle, #ffffff 6px, transparent 7px); background-size:16px 16px; pointer-events:none; z-index:20; filter:drop-shadow(0 2px 2px rgba(45,106,79,0.18));";
            box.appendChild(rendaBawah);

            const canvas = doc.createElement("canvas");
            canvas.width = 90;
            canvas.height = 90;
            canvas.style.cssText = "position:absolute; bottom:-18px; left:-18px; width:75px; height:75px; z-index:99; pointer-events:none; filter:drop-shadow(2px 4px 5px rgba(0,0,0,0.22));";
            const ctx = canvas.getContext("2d");

            ctx.fillStyle = "#52b788";
            ctx.beginPath(); ctx.ellipse(28, 65, 16, 7, -0.6, 0, Math.PI*2); ctx.fill();
            ctx.fillStyle = "#74c69d";
            ctx.beginPath(); ctx.ellipse(62, 65, 16, 7, 0.6, 0, Math.PI*2); ctx.fill();

            for (let i = 0; i < 8; i++) {
                ctx.save();
                ctx.translate(45, 45);
                ctx.rotate((Math.PI / 4) * i);
                ctx.fillStyle = i % 2 === 0 ? "#fffdf5" : "#fefae0";
                ctx.strokeStyle = "#d4a373";
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.ellipse(0, -18, 8, 15, 0, 0, Math.PI*2);
                ctx.fill();
                ctx.stroke();
                ctx.restore();
            }

            ctx.fillStyle = "#e9c46a";
            ctx.beginPath(); ctx.arc(45, 45, 9, 0, Math.PI*2); ctx.fill();
            ctx.fillStyle = "#e76f51";
            ctx.beginPath(); ctx.arc(42, 43, 2, 0, Math.PI*2); ctx.fill();
            ctx.beginPath(); ctx.arc(48, 47, 2, 0, Math.PI*2); ctx.fill();

            box.appendChild(canvas);

            const kilau = doc.createElement("div");
            kilau.innerText = "✨";
            kilau.style.cssText = "position:absolute; top:-14px; right:-10px; font-size:26px; z-index:99; pointer-events:none; filter:drop-shadow(0 2px 4px rgba(0,0,0,0.15));";
            box.appendChild(kilau);
        });
    }, 800);
    </script>
""", height=1)

components.html("""
    <script>
    setInterval(() => {
        const doc = window.parent.document;

        // 1. Hias Semua Foto (Renda + Buket Bunga)
        doc.querySelectorAll('[data-testid="stImage"]').forEach((box) => {
            if (box.dataset.hiasFoto) return;
            box.dataset.hiasFoto = "true";
            box.style.overflow = "visible";

            const rAtas = doc.createElement("div");
            rAtas.style.cssText = "position:absolute; top:-10px; left:6px; right:6px; height:14px; background-image:radial-gradient(circle, #ffffff 6px, transparent 7px); background-size:16px 16px; pointer-events:none; z-index:20; filter:drop-shadow(0 -2px 2px rgba(45,106,79,0.18));";
            box.appendChild(rAtas);

            const rBawah = doc.createElement("div");
            rBawah.style.cssText = "position:absolute; bottom:-10px; left:6px; right:6px; height:14px; background-image:radial-gradient(circle, #ffffff 6px, transparent 7px); background-size:16px 16px; pointer-events:none; z-index:20; filter:drop-shadow(0 2px 2px rgba(45,106,79,0.18));";
            box.appendChild(rBawah);

            const c = doc.createElement("canvas");
            c.width = 90; c.height = 90;
            c.style.cssText = "position:absolute; bottom:-18px; left:-18px; width:75px; height:75px; z-index:999; pointer-events:none; filter:drop-shadow(2px 4px 5px rgba(0,0,0,0.22));";
            const ctx = c.getContext("2d");

            ctx.fillStyle = "#52b788";
            ctx.beginPath(); ctx.ellipse(28, 65, 16, 7, -0.6, 0, Math.PI*2); ctx.fill();
            ctx.fillStyle = "#74c69d";
            ctx.beginPath(); ctx.ellipse(62, 65, 16, 7, 0.6, 0, Math.PI*2); ctx.fill();

            for (let i = 0; i < 8; i++) {
                ctx.save();
                ctx.translate(45, 45);
                ctx.rotate((Math.PI / 4) * i);
                ctx.fillStyle = i % 2 === 0 ? "#fffdf5" : "#fefae0";
                ctx.strokeStyle = "#d4a373";
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.ellipse(0, -18, 8, 15, 0, 0, Math.PI*2);
                ctx.fill();
                ctx.stroke();
                ctx.restore();
            }

            ctx.fillStyle = "#e9c46a";
            ctx.beginPath(); ctx.arc(45, 45, 9, 0, Math.PI*2); ctx.fill();
            ctx.fillStyle = "#e76f51";
            ctx.beginPath(); ctx.arc(42, 43, 2, 0, Math.PI*2); ctx.fill();
            ctx.beginPath(); ctx.arc(48, 47, 2, 0, Math.PI*2); ctx.fill();
            box.appendChild(c);

            const kilau = doc.createElement("div");
            kilau.innerText = "✨";
            kilau.style.cssText = "position:absolute; top:-14px; right:-10px; font-size:26px; z-index:999; pointer-events:none;";
            box.appendChild(kilau);
        });

        // 2. Hias Semua Lagu (Stiker Kaset Pita Retro)
        doc.querySelectorAll('[data-testid="stVideo"]').forEach((box) => {
            if (box.dataset.hiasVideo) return;
            box.dataset.hiasVideo = "true";
            box.style.overflow = "visible";

            const k = doc.createElement("canvas");
            k.width = 96; k.height = 68;
            k.style.cssText = "position:absolute; bottom:-16px; left:-10px; width:74px; height:52px; z-index:999; pointer-events:none; transform:rotate(-12deg); filter:drop-shadow(2px 4px 5px rgba(0,0,0,0.22));";
            const ctx = k.getContext("2d");

            ctx.fillStyle = "#fefae0";
            ctx.strokeStyle = "#2d6a4f";
            ctx.lineWidth = 3.5;
            ctx.fillRect(4, 4, 88, 60);
            ctx.strokeRect(4, 4, 88, 60);

            ctx.fillStyle = "#95d5b2";
            ctx.fillRect(12, 12, 72, 28);

            ctx.fillStyle = "#1b4332";
            ctx.beginPath(); ctx.arc(32, 26, 7, 0, Math.PI*2); ctx.fill();
            ctx.beginPath(); ctx.arc(64, 26, 7, 0, Math.PI*2); ctx.fill();
            ctx.fillStyle = "#ffffff";
            ctx.beginPath(); ctx.arc(32, 26, 3, 0, Math.PI*2); ctx.fill();
            ctx.beginPath(); ctx.arc(64, 26, 3, 0, Math.PI*2); ctx.fill();

            ctx.fillStyle = "#d8f3dc";
            ctx.fillRect(22, 46, 52, 14);
            box.appendChild(k);

            const bintang = doc.createElement("div");
            bintang.innerText = "✨";
            bintang.style.cssText = "position:absolute; top:10px; right:14px; font-size:20px; z-index:999; pointer-events:none;";
            box.appendChild(bintang);
        });
    }, 1000);
    </script>
""", height=0)
