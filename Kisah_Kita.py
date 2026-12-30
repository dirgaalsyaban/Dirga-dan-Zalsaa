import streamlit as st

st.set_page_config(page_title="Kisah Kita Masa Kini Hingga Masa Depan", page_icon="❤️", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #fff0f5; }
    h1 { color: #d63384; text-align: center; font-family: 'Georgia', serif; }
    .cerita {
        font-size: 18px; line-height: 1.6; color: #333333; text-align: justify;
        background-color: white; padding: 20px; border-radius: 15px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.05); margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("❤️ Aku Kamu Jadi Kita ❤️")
st.write("<p style='text-align: center; color: gray;'>Sebuah perjalanan yang penuh makna</p>", unsafe_allow_html=True)

# Pemutar Lagu langsung dari YouTube (Mesra-mesranya Kecil-kecilan dulu)
st.write("<p style='text-align: center; font-size: 14px; color: #d63384;'>🎵 <i>Putar lagunya dulu sebelum baca ke bawah ya...cintanyaa besarr dann tuluss tapii mesranyaa kecil kecilann duluu yaaa</i></p>", unsafe_allow_html=True)
st.video("https://youtu.be/aHxxbTq0TXE?si=pjGFKdlaBeltISs5")

st.divider()

st.subheader("✨ Awal Mula Bertemu")
st.markdown("""
<div class="cerita">
    Hai acaaaaaaaaaaaa, acaa pastiii bacaa ini dalamm hatiii wakakkakakakak, kalau di ingat ingat lagi gimana yaa awal mula kitaa ketemuu ternyataa semuanyaa berawall darii hall sederhanaa yaa acaaa ngechatt akuu buatt nanyaa proyektorr siapaa sangkaa dari proyektorr ternyata bisaa buat akuu jatuhh cintaa sedalam inii. Semuanya berawal dari pertemuan sederhana yang nggak pernah disangka sebelumnya. 
    Dari obrolan singkat, bercanda hal-hal receh, sampai akhirnya sadar kalau hari-hari 
    terasa jauh lebih berwarna sejak ada kamu.
</div>
""", unsafe_allow_html=True)

try:
    st.image("foto1.jpg.jpeg", caption="Momen pertama kita jalan bareng", use_container_width=True)
except:
    st.info("📸 Tempat untuk 'foto1.jpg.jpeg'")

st.write("")
st.subheader("📸 Galeri Kenangan")

col1, col2 = st.columns(2)
with col1:
    try:
        st.image("foto2.jpg.jpeg", caption="Hari paling seru", use_container_width=True)
    except:
        st.info("📸 Tempat untuk 'foto2.jpg.jpeg'")
with col2:
    try:
        st.image("foto3.jpg.jpeg", caption="Senyum favoritku", use_container_width=True)
    except:
        st.info("📸 Tempat untuk 'foto3.jpg.jpeg'")

col3, col4 = st.columns(2)
with col3:
    try:
        st.image("foto4.jpg.jpeg", caption="Momen tak terlupakan", use_container_width=True)
    except:
        st.info("📸 Tempat untuk 'foto4.jpg.jpeg'")
with col4:
    try:
        st.image("foto5.jpg.jpeg", caption="Favoritku selamanya", use_container_width=True)
    except:
        st.info("📸 Tempat untuk 'foto5.jpg.jpeg'")

st.write("")
st.subheader("💌 Untuk acaa My Favorite Person")
st.markdown("""
<div class="cerita">
   Ada satu hal yang rasanya belum cukup sering aku ucapin secara utuh ke kamu: terima kasih ya, Ca.
Terima kasih sudah hadir dengan cara yang sederhana, tapi pelan-pelan jadi bagian paling nyaman di hari-hariku. Aku tahu aku nggak selalu sempurna dan kadang masih sering bikin kamu capek atau bingung. Tapi makasih sudah mau sabar, mau ngertiin, dan tetap milih bertahan bareng aku sejauh ini.
Semoga ke depannya aku juga bisa selalu jadi tempat pulang yang sama nyamannya buat kamu.
Dari aku, yang selalu bersyukur punya kamu.
</div>
""", unsafe_allow_html=True)

if st.button("Klik untuk Buka Surat & Kejutan ❤️", use_container_width=True):
    st.balloons()
    st.success("Aku sayang kamu! Terima kasih sudah hadir di hidupku. 🥰")
    st.markdown("""
    <div class="cerita">
        <i>for my favorite person,</i><br><br>
        Hai, Aca.<br><br>
        Kalau diingat-ingat lagi, kadang aku suka senyum sendiri. Siapa sangka, ya? Dari yang awalnya cuma urusan tanya-tanya soal proyektor, obrolan yang tadinya sebatas teknis dan seperlunya, ternyata malah jadi pintu masuk buat aku kenal kamu sejauh ini.<br><br>
        Waktu itu mungkin nggak pernah kepikiran sama sekali kalau hal sesederhana itu bakal berlanjut jadi obrolan-obrolan panjang yang nggak ada habisnya. Dari yang awalnya cuma bahas hal-hal praktis, pelan-pelan berubah jadi tempat berbagi cerita tentang hari-hari kita, hal-hal receh yang bikin ketawa, sampai hal-hal penting yang biasanya susah dibagi ke orang lain.<br><br>
        Sekarang aku makin sadar, cinta itu memang sering datang dari arah yang nggak pernah direncanakan. Ia bukan cuma soal rasa yang tiba-tiba muncul, tapi soal keputusan dari hati yang terus dipilih setiap hari dan nggak bisa dipaksa.<br><br>
        Aku tahu aku nggak selalu sempurna, dan mungkin ada kalanya sikapku bikin kamu capek atau bingung. Tapi dari sekian banyak kebetulan yang terjadi di hidupku, dipertemukan sama kamu lewat cara sesederhana itu tetap jadi hal yang paling aku syukuri. Makasih ya, acaaa, sudah mau sabar, mau ngertiin, dan tetap bertahan bareng aku sejauh ini.<br><br>
        Semoga cerita yang dimulai dari hal sederhana ini terus berlanjut ke bab-bab berikutnya, dengan lebih banyak tawa dan lebih banyak hari baik yang kita lewatin bareng.<br><br>
        <i>Dari aku, yang bersyukur bisaa bertemuu kamu.</i>
    </div>
    """, unsafe_allow_html=True)
