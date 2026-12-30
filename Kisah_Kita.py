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
st.write("<p style='text-align: center; color: gray;'>Bacanyaaa pelan-pelan yaa</p>", unsafe_allow_html=True)

# Pemutar Lagu langsung dari YouTube (Mesra-mesranya Kecil-kecilan dulu)
st.write("<p style='text-align: center; font-size: 14px; color: #d63384;'>🎵 <i>Putar lagunya dulu sebelum baca ke bawah ya... Selamatt membacaaa sayanggkuuuu</i></p>", unsafe_allow_html=True)
st.video("https://youtu.be/aHxxbTq0TXE?si=pjGFKdlaBeltISs5")

st.divider()

st.subheader("✨ Awal Mula Bertemu hingga sekarang")
st.markdown("""
<div class="cerita">
    Hai acaaaaaaaaaaaa, acaa pastiii bacaa ini dalamm hatiii yaaaa, kalau di ingat ingat lagi gimana yaa awal mula kitaa ketemuu ternyataa semuanyaa berawall darii hall sederhanaa yaa acaaa ngechatt akuu buatt nanyaa proyektorr siapaa sangkaa dari proyektorr ternyata bisaa jadi titik awal dari salah satuu ceritaa paling berharga di hidupkuu. 
    Dari obrolan singkat, bercanda hal-hal receh, sampai akhirnya sadar kalau hari-hari 
    terasa jauh lebih berwarna sejak ada kamu.Di tengah perjalanan ini, kita nggak selaluu ketemuu harii yang muluss yaa ngerasa gaa sih. ada kalanyaa akuu ga peka dengan keadaan, ada salah paham, atau momen dimana kita sama samaa capek dengan keadaan.Tapii justruu di situlahh akuu makinn yakinn cinta ternyataa bukan cumaa soal tawa bahagiaa di hari harii gampangg, melainkan tetap saling tinggal dan saling menguatkan di hari-hari yang nggak sempurnaa.
    terimakasihhh acaaaa, sudahh mauu bertahann dan jalann bareng akuu sampaii sekarangg apapunn yangg bakall kita hadapii di depann, kita haruss salingg genggam dann nggak pernah capek buat milih satu sama lainn.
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
st.subheader("💌 isi hatiikuuu buatt acaa")
st.markdown("""
<div class="cerita">
   Ada satu hal yang rasanya belum cukup sering aku ucapin secara utuh ke kamu terima kasih ya, aCaaaa.
Terima kasih sudah hadir dengan cara yang sederhana, tapi pelan-pelan jadi bagian paling nyaman di hari-hariku. Aku tahu aku nggak selalu sempurna dan kadang masih sering bikin acaa capek atau bingung. Tapi makasih sudah mau sabar, mau ngertiin, dan tetap milih bertahan bareng aku sejauh ini.
Semoga ke depannya aku juga bisa selalu jadi tempat pulang yang nyamann buat acaaa. soal yang kemarinn aku benerann gaa marahh, jangann anggap akuu marahh yahh.
Dari aku, yang selalu bersyukur punya kamu.
</div>
""", unsafe_allow_html=True)

if st.button("Klik untuk Buka Surat & Kejutan ❤️", use_container_width=True):
    st.balloons()
    st.success("Akuu sayangg bangett samaa acaaa! Terima kasih sudah hadir di hidupkuu yaa. 🥰")
    st.markdown("""
    <div class="cerita">
        <i>for my favorite person,</i><br><br>
        Halooo, Acaaa.<br><br>
        untukkk favoritee personn akuuu yangg akuuuuu sayangg bangett eakkk, tapii seriuss benerann sayangnyaa, di sinii akuu gaa tauu kapann waktu acaa bacaa inii di teks terakhir inii akuu nggak mauu bahass hall lainn, jadii akuu mauu acaa jugaa bisaa perlahan-lahan mengertii dan pahamm maksudd dan arahh pembicaraan ini.<br><br>
        akuu tauu jalaninn inii semuaanyaa bakall beratt bangett di manaaa kita hanyaa berpegang padaa kepercayaan satu sama lainn bahwaa kitaa sama-sama memiliki rasa cintaa yang tulus, sama-sama berjanjii untuk menutup hati, sisanyaa kita serahkan pada jalur langit, saat kita memutuskann buatt tidak lagi chattan atau lost contact mungkin awalnyaa aku sepertii anak kecill yang takutt kehilangann orang yang ku sayangg tapii setiap waktuu akuu belajar dann haruss mengertii bahwa akuu dann acaa jugaa manusiaa yang beranjak tumbuh buat belajar dan mencari tauu tentang kehidupan.<br><br>
        Di masa-masa kita jalan sendirii akuu nggak pernahh lupaa sama semua janji dan wishlist yang pernahh kita susunn barengg, kitaa masih punyaa utang perjalanan ke gunung merbabu, melihat indahnya banda neira, menatap pagi di ranu kumbolo, lalu berkeliling jawa tengah buat ngeliat candi, masih banyakk lagi tempat serta impian yang harus kita wujudin berdua, pokoknyaa kitaa bikinn hal hal indahh haruss bahagiaaaa.<br><br>
        Jujurr kalau ngelihatt kedepann, ada satuu hal yang kadang bikin aku kepikiran dan takutt sendiri, di mana aku haruss kejar-kejaran sama waktu dan jarak umur dua tahun di antara kitaa, akuu gaa mau rasa takutt ituu bikin akuu jalan di tempatt, tapii ituu haruss jadii alasan kuat agarr akuu berjuang lebih kerass darii sekarangg. akuu selaluu berdoa agarr pintuu rezeki dan finansialkuu di mudahkann agarr bisaa menghalalkanmu, menepatii semua janjii kitaa, membukaa lembaran baru berduaa. akuu jugaa nyiapinn plan dan apa saja yang haruss kita lakuinn nanti kalau sudah dapat restu nanti bakal kita bahas bareng di saat yang tepatt nanti. aku berdoa agar kita berdua benar-benar bisa sampai di posisi ituu. Aamiin Allahumma Aamiin...<br><br>
        jadii, selamaa kita menepii sebentarr dan berhenti saling berkabarr. jaga diri baik baikk yaaa akuu mau dengarr kabarr baikmuu, yaa acaaa, fokuss samaa langkahmuu, aku juga bakal melakukan hal yang sama bakal fokuss berjuang nyiapin versi terbaikku buat kitaa nantii. kalaupunn kemarinn kita di pertemukan dengan cara yang paling sederhana, nantii saat kita kembali di pertemukan oleh jalur langitt, kita sudah sama sama jadi versi terbaikk, akhirnyaa kita buatt jadii ceritaa yang istimewaa yaaa.<br><br>
        <i>Darii akuuu, favoritee personn kamuuu.</i>
    </div>
    """, unsafe_allow_html=True)
