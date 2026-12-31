import streamlit as st

st.set_page_config(page_title="Untuk Zalsabila atau Acaaa, My Favorite Person", page_icon="✨", layout="centered")

# CSS Animasi Hidup (Partikel Melayang, Efek Hover, & Tombol Berdenyut)
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #fff0f5 0%, #fce4ec 40%, #f3e5f5 100%);
        overflow-x: hidden;
    }

    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-6px); }
        100% { transform: translateY(0px); }
    }

    .judul-utama {
        color: #c2185b;
        text-align: center;
        font-family: 'Georgia', serif;
        font-size: 38px;
        font-weight: bold;
        text-shadow: 2px 2px 8px rgba(194, 24, 91, 0.25);
        animation: float 3.5s ease-in-out infinite;
        margin-bottom: 5px;
    }

    .subjudul {
        text-align: center;
        color: #6a1b9a;
        font-style: italic;
        font-size: 16px;
        margin-bottom: 25px;
    }

    .cerita-box {
        font-size: 17px;
        line-height: 1.75;
        color: #2c2c2c;
        text-align: justify;
        background: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(12px);
        padding: 25px;
        border-radius: 20px;
        border-left: 6px solid #ec407a;
        box-shadow: 0 10px 25px rgba(233, 30, 99, 0.12);
        margin-bottom: 25px;
        transition: transform 0.3s ease;
    }
    .cerita-box:hover {
        transform: translateY(-3px);
    }

    .wishlist-card {
        background: linear-gradient(145deg, #ffffff 0%, #fff0f6 100%);
        padding: 18px 15px;
        border-radius: 18px;
        border: 1.5px solid #f48fb1;
        text-align: center;
        box-shadow: 0 6px 15px rgba(233, 30, 99, 0.08);
        margin-bottom: 15px;
        transition: all 0.3s ease;
    }
    .wishlist-card:hover {
        transform: translateY(-8px) scale(1.03);
        box-shadow: 0 12px 24px rgba(233, 30, 99, 0.2);
        border-color: #d81b60;
    }
    .wishlist-title {
        color: #ad1457;
        font-weight: bold;
        font-size: 18px;
        margin-bottom: 4px;
    }

    [data-testid="stImage"] img {
        border-radius: 16px;
        border: 6px solid white;
        box-shadow: 0 8px 20px rgba(0,0,0,0.14);
        transition: transform 0.35s ease;
    }
    [data-testid="stImage"] img:hover {
        transform: scale(1.02) rotate(1deg);
    }

    @keyframes pulse-btn {
        0% { box-shadow: 0 0 0 0 rgba(233, 30, 99, 0.5); }
        70% { box-shadow: 0 0 0 14px rgba(233, 30, 99, 0); }
        100% { box-shadow: 0 0 0 0 rgba(233, 30, 99, 0); }
    }
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #ec407a 0%, #ab47bc 100%);
        color: white;
        font-weight: bold;
        font-size: 17px;
        border: none;
        border-radius: 25px;
        padding: 12px 24px;
        animation: pulse-btn 2s infinite;
    }
    div.stButton > button:first-child:hover {
        background: linear-gradient(90deg, #d81b60 0%, #8e24aa 100%);
        color: white;
        transform: scale(1.02);
    }
    </style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown('<div class="judul-utama">✨ Aku, Kamu, & Jalur Langit ✨</div>', unsafe_allow_html=True)
st.markdown('<div class="subjudul">"Setiap pertemuan sederhana selalu menyimpan rencana terbaik-Nya."</div>', unsafe_allow_html=True)

# --- LAGU 1: SUASANA HANGAT & BAHAGIA ---
st.info("🎵 **Lagu 1 (Momen Bahagia):** Putar lagu ini dulu yaaa baruu scrool, have funn...")
st.video("https://youtu.be/7SqNVv98e8Q?si=LOeK8O2zNL5ijCOX")

st.divider()

# --- BAGIAN 1: AWAL MULA BERTEMU ---
st.markdown("### 🌸 Awal Mula Cerita Kita")
st.markdown("""
<div class="cerita-box">
    Hai acaaaaaaaaaaaa, acaa pastiii bacaa ini dalamm hatiii wakakkakakakak...<br><br>
    Kalau diingat-ingat lagi gimana awal mula kita ketemu, ternyata semuanya berawal dari hal sederhana
    <b>Aca nge-chat aku buat nanya proyektor</b>. Siapa sangka, dari urusan proyektor itu ternyata bisa bikin aku jatuh cinta sedalam ini. 
    Dari obrolan singkat dan bercanda hal-hal receh, sampai akhirnya sadar kalau hari-hari terasa jauh lebih berwarna sejak ada kamu.
</div>
""", unsafe_allow_html=True)

try:
    st.image("foto1.jpg.jpeg", caption="📸 foto kitaa berduaa baruu inii ajaa", use_container_width=True)
except:
    st.warning("Foto 1 belum terbaca")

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
        st.image("foto3.jpg.jpeg", caption="🌸 Senyum favoritku", use_container_width=True)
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
st.write("Sentuh kartunya—ini tempat-tempat yang bakal kita datangi bareng nanti saat waktunya tiba:")

w1, w2, w3 = st.columns(3)
with w1:
    st.markdown('<div class="wishlist-card"><div class="wishlist-title">⛰️ Merbabu</div><small>Menatap awan berdua di puncak</small></div>', unsafe_allow_html=True)
with w2:
    st.markdown('<div class="wishlist-card"><div class="wishlist-title">🏝️ Banda Neira</div><small>Menikmati senja dan laut tenang</small></div>', unsafe_allow_html=True)
with w3:
    st.markdown('<div class="wishlist-card"><div class="wishlist-title">🏕️ Ranu Kumbolo</div><small>Menyambut pagi paling indah</small></div>', unsafe_allow_html=True)

st.divider()

# --- TAMBAHAN 1: GAMBARAN RUMAH YANG KITA USAHAKAN ---
st.markdown("### 🏡 Rumah yang Kita Usahakan")
st.markdown("""
<div class="cerita-box" style="border-left: 6px solid #ab47bc;">
    <b style="color: #8e24aa; font-size: 18px;">✨ Gambaran Rumah Impian Kita</b><br><br>
    <i>"Kita usahakan rumah itu, dari depan akan tampak sederhana, tapi kebunnya luas, tanamannya mewah megah..."</i><br><br>
    🏡 <b>Tampak Sederhana & Hangat:</b> Rumah yang tenang, dibuat kuat, dan dirancang muat untuk segala cerita kita.<br>
    🕯️ <b>Penerangan & Wangi Favorit:</b> Urusan perabotan dan wangi-wangian bakal aku serahkan sepenuhnya pada selera Aca.<br>
    🍽️ <b>Meja Makan Panjang:</b> Tempat kita selalu kumpul di malam hari setelah sibuk masing-masing, berbincang tentang hari yang panjang.
</div>
""", unsafe_allow_html=True)

st.divider()

# --- TAMBAHAN 2: DOA & PENGINGAT AYAT AL-QUR'AN ---
st.markdown("### 🤲 Doa & Pengingat Jalur Langit")

st.markdown("""
<div class="cerita-box" style="text-align: center; border-left: 6px solid #8e24aa;">
    <b style="color: #8e24aa; font-size: 18px;">QS. Al-Furqan: 74</b><br><br>
    <p style="font-size: 24px; line-height: 1.9; direction: rtl; color: #222;">
        رَبَّنَا هَبْ لَنَا مِنْ أَزْوَاجِنَا وَذُرِّيَّاتِنَا قُرَّةَ أَعْيُنٍ وَاجْعَلْنَا لِلْمُتَّقِينَ إِمَامًا
    </p>
    <i>"Ya Tuhan kami, anugerahkanlah kepada kami pasangan dan keturunan kami sebagai penyenang hati (kami), dan jadikanlah kami pemimpin bagi orang-orang yang bertakwa."</i>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="cerita-box" style="text-align: center; border-left: 6px solid #ec407a;">
    <b style="color: #c2185b; font-size: 18px;">QS. Ar-Rum: 21</b><br><br>
    <p style="font-size: 24px; line-height: 1.9; direction: rtl; color: #222;">
        وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُمْ مِنْ أَنْفُسِكُمْ أَزْوَاجًا لِتَسْكُنُوا إِلَيْهَا وَجَعَلَ بَيْنَكُمْ مَوَدَّةً وَرَحْمَةً ۚ إِنَّ فِي ذَٰلِكَ لَآيَاتٍ لِقَوْمٍ يَتَفَكَّرُونَ
    </p>
    <i>"Dan di antara tanda-tanda (kebesaran)-Nya ialah Dia menciptakan pasangan-pasangan untukmu dari jenismu sendiri, agar kamu cenderung dan merasa tenteram kepadanya, dan Dia menjadikan di antaramu rasa kasih dan sayang."</i>
</div>
""", unsafe_allow_html=True)

st.divider()

# --- BAGIAN 4: KAPSUL WAKTU INTERAKTIF ---
st.markdown("### 🕰️ Kapsul Pesan Buat Aca")
st.write("Buka kotak pesan ini kapan pun kamu butuh selama kita lagi menepi sebentar:")

with st.expander("💌 Buka kalau Aca lagi capek sama hari ini"):
    st.write("Tarik napas pelan-pelan ya, Caaa. Kamu nggak harus selalu kelihatan kuat di depan semua orang. Istirahatin hati dan pikiran kamu sebentar, ingatt acaa ga sendiriann ada keluarga acaa teman-teman acaa yang semuanyaa baik dan selalu mendukung acaa dan adaa doa yang selalu membantuu acaa untuk melewati semuanyaa.")

with st.expander("🌙 Buka kalau Aca tiba-tiba kangen"):
    st.write("Kalau rasa rindu itu datang pas kita lagi nggak chat-an, jujur di sini pasti aku jugaa lagii kangen samaa acaa, rasanya emang berat buat ga nyariin kamu kayak biasanyaa tapii ingatt yaa jarak dan diamnya kita sekarang bukan berarti aku menjauhh. ingat aja kalau di sini aku juga lagi berjuang nyiapin versi terbaikku buat kamuu. Simpan rindunya jadi doa di jalur langit ya, aCaaaa.")

with st.expander("💍 Buka untuk mengingat janji kita"):
    st.write("Kita sama-sama sepakat menjaga hati dan bertumbuh jadi versi terbaik. Sampai ketemu lagi di waktu yang paling tepat buat ngewujudin semua wishlist kita, selaluu ada jalan untuk niat yang baikk, bismillah.")

st.divider()

# --- LAGU 2: SUASANA MENDALAM & SYAHDU ---
st.markdown("### 🤍 Pesan Terakhir Sebelum Kita Menepi Sebentar")
st.warning("🎶 **Lagu 2 (Untuk Dibaca Pelan-pelan):** Jeda (*pause*) lagu yang di atas dulu ya, lalu putar lagu ini sebelum kamu buka surat di bawah...")
st.video("https://youtu.be/aHxxbTq0TXE?si=w-YhuLR5_KUWBOMM")

st.markdown("""
<div class="cerita-box">
    Terima kasih sudah hadir, sabar, dan menjadi bagian paling nyaman di hari-hariku. 
    Sekarang waktunya kita sama-sama berproses di jalur masing-masing dulu yaa.
</div>
""", unsafe_allow_html=True)

# Tombol Kejutan Utama dengan Animasi Berdenyut
if st.button("Pencett inii yaaa acaaaa ❤️✨", use_container_width=True):
    st.snow()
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
    </div>
    """, unsafe_allow_html=True)
