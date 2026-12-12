
import streamlit as st
import random
import html


# =====================================================
# DATABASE PROGRES PERMANEN
# =====================================================
import sqlite3
from datetime import datetime
from pathlib import Path

DB_NAME = str(Path(__file__).with_name("science_fun.db"))

def koneksi():
    return sqlite3.connect(DB_NAME)

def siapkan_database():
    with koneksi() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS progres (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT NOT NULL,
                jenis TEXT NOT NULL,
                bab TEXT,
                skor INTEGER NOT NULL,
                benar INTEGER,
                total INTEGER,
                tanggal TEXT NOT NULL
            )
        """)

def simpan_progres(nama, jenis, bab, skor, benar=None, total=None):
    with koneksi() as conn:
        conn.execute("""
            INSERT INTO progres
            (nama, jenis, bab, skor, benar, total, tanggal)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            nama, jenis, bab, skor, benar, total,
            datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        ))

def ambil_progres(nama):
    with koneksi() as conn:
        return conn.execute("""
            SELECT jenis, bab, skor, benar, total, tanggal
            FROM progres
            WHERE nama = ?
            ORDER BY id DESC
        """, (nama,)).fetchall()

def total_game(nama):
    with koneksi() as conn:
        hasil = conn.execute("""
            SELECT COALESCE(SUM(skor), 0)
            FROM progres
            WHERE nama = ? AND jenis = 'Game'
        """, (nama,)).fetchone()
    return hasil[0]

siapkan_database()

st.set_page_config(
    page_title="SCIENCE FUN | Petualangan IPA",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.title("TES SCIENCE FUN")
st.write("Jika tulisan ini muncul, Python berhasil menjalankan tampilan Streamlit.")

# =====================================================
# DATA MATERI IPA KELAS IX
# =====================================================

bab = [
    {
        "icon": "🧠",
        "title": "Sistem Koordinasi dan Homeostasis Tubuh Manusia",
        "intro": "Mengenal cara tubuh menerima rangsangan, mengatur respons, dan menjaga keseimbangan internal.",
        "sections": [
            ("Sistem Saraf", "Sistem saraf menerima rangsangan, mengolah informasi, dan mengatur respons tubuh. Neuron merupakan sel utama penyusun sistem saraf. Dendrit menerima impuls, sedangkan akson meneruskannya dari badan sel."),
            ("Sistem Hormon", "Hormon merupakan zat kimia yang dihasilkan kelenjar endokrin dan berfungsi mengatur berbagai aktivitas tubuh. Contohnya insulin yang membantu mengatur kadar glukosa darah."),
            ("Homeostasis", "Homeostasis adalah mekanisme tubuh menjaga kondisi internal agar tetap stabil. Contohnya pengaturan suhu tubuh melalui keringat ketika tubuh kepanasan dan menggigil ketika tubuh kedinginan.")
        ],
        "summary": "Tubuh manusia memiliki sistem koordinasi dan homeostasis yang bekerja sama untuk mengatur aktivitas serta menjaga kondisi internal tetap stabil."
    },
    {
        "icon": "🍭",
        "title": "Zat Aditif dan Zat Adiktif",
        "intro": "Mengenali bahan tambahan makanan dan zat yang dapat menimbulkan ketergantungan.",
        "sections": [
            ("Zat Aditif", "Zat aditif adalah bahan yang ditambahkan pada makanan atau minuman untuk memengaruhi rasa, warna, aroma, tekstur, atau daya simpan."),
            ("Jenis Zat Aditif", "Zat aditif meliputi pewarna, pemanis, pengawet, penyedap, dan bahan tambahan lain. Penggunaan bahan harus memperhatikan keamanan serta ketentuan yang berlaku."),
            ("Zat Adiktif", "Zat adiktif dapat menyebabkan ketergantungan. Pencegahannya dapat dilakukan dengan menghindari penggunaan berisiko, memahami informasi kesehatan, dan mencari dukungan dari orang tepercaya.")
        ],
"summary": "Memahami zat aditif dan zat adiktif membantu kita mengambil keputusan yang lebih bijak dalam menjaga kesehatan."
    },
    {
        "icon": "🧬",
        "title": "Sistem Reproduksi Manusia",
        "intro": "Mempelajari organ reproduksi, perubahan pubertas, dan cara menjaga kesehatan reproduksi.",
        "sections": [
            ("Organ Reproduksi", "Sistem reproduksi manusia memiliki organ yang berperan dalam pembentukan sel kelamin dan proses reproduksi. Organ reproduksi laki-laki dan perempuan memiliki struktur serta fungsi yang berbeda."),
            ("Pubertas", "Pubertas merupakan tahap perkembangan ketika tubuh mengalami perubahan fisik dan hormonal menuju kematangan reproduksi. Perubahan ini dapat terjadi pada waktu yang berbeda setiap individu."),
            ("Kesehatan Reproduksi", "Kesehatan reproduksi dijaga melalui kebersihan diri, pemahaman informasi yang benar, kebiasaan hidup sehat, dan konsultasi kepada tenaga kesehatan ketika diperlukan.")
        ],
        "summary": "Pemahaman sistem reproduksi membantu kita mengenali perubahan tubuh dan menjaga kesehatan diri dengan bertanggung jawab."
    },
    {
        "icon": "🧬",
        "title": "Pewarisan Sifat dan Bioteknologi",
        "intro": "Menjelajahi informasi genetik, pewarisan sifat, serta pemanfaatan organisme dalam bioteknologi.",
        "sections": [
            ("DNA, Gen, dan Kromosom", "DNA menyimpan informasi genetik. Gen merupakan bagian DNA yang membawa informasi sifat, sedangkan kromosom merupakan struktur yang tersusun atas DNA dan protein."),
            ("Pewarisan Sifat", "Sifat pada makhluk hidup dapat diwariskan melalui informasi genetik dari induk kepada keturunannya. Genotipe merupakan susunan genetik, sedangkan fenotipe adalah sifat yang dapat diamati."),
            ("Bioteknologi", "Bioteknologi memanfaatkan organisme atau sistem biologis untuk menghasilkan produk dan membantu kehidupan manusia. Contoh bioteknologi konvensional adalah fermentasi pada pembuatan tempe dan yoghurt.")
        ],
        "summary": "Pewarisan sifat menjelaskan bagaimana informasi genetik diteruskan, sedangkan bioteknologi memanfaatkan proses biologis untuk menghasilkan berbagai produk."
    },
    {
        "icon": "⚡",
        "title": "Listrik, Magnet, dan Energi Alternatif",
        "intro": "Mengenal konsep kelistrikan, hubungan listrik dan magnet, serta sumber energi alternatif.",
        "sections": [
            ("Arus dan Tegangan Listrik", "Arus listrik merupakan aliran muatan listrik. Tegangan adalah beda potensial listrik yang mendorong muatan bergerak dalam rangkaian."),
            ("Rangkaian Listrik", "Rangkaian seri memiliki satu jalur arus, sedangkan rangkaian paralel memiliki beberapa cabang. Hukum Ohm menyatakan hubungan tegangan, arus, dan hambatan melalui V = I × R."),
            ("Magnet dan Energi Alternatif", "Arus listrik dapat menghasilkan medan magnet. Energi alternatif seperti energi matahari, angin, dan air dapat dimanfaatkan untuk memenuhi kebutuhan energi dengan mengurangi ketergantungan pada bahan bakar fosil.")
        ],
        "summary": "Listrik dan magnet memiliki hubungan penting dalam teknologi, sedangkan energi alternatif dapat menjadi pilihan sumber energi yang lebih berkelanjutan."
    },
    {
        "icon": "🌍",
        "title": "Isu-Isu Lingkungan",
        "intro": "Memahami permasalahan lingkungan dan tindakan nyata untuk menjaga keberlanjutan bumi.",
        "sections": [
            ("Pencemaran Lingkungan", "Pencemaran terjadi ketika zat atau aktivitas tertentu menurunkan kualitas lingkungan. Pencemaran dapat terjadi pada air, udara, dan tanah."),
            ("Perubahan Iklim", "Perubahan iklim berkaitan dengan perubahan pola iklim dalam jangka panjang. Peningkatan gas rumah kaca akibat aktivitas manusia menjadi salah satu penyebab penting pemanasan global."),
            ("Pelestarian Lingkungan", "Pelestarian lingkungan dapat dilakukan melalui pengurangan sampah, penggunaan energi secara bijak, penghijauan, daur ulang, serta perlindungan ekosistem.")
        ],
        "summary": "Permasalahan lingkungan memerlukan pemahaman ilmiah dan tindakan nyata untuk menjaga kualitas lingkungan serta keberlanjutan kehidupan."
    }
]

bank_soal = {
    0: [
        ("Sistem koordinasi berfungsi untuk ...", ["Mengatur respons tubuh terhadap rangsangan", "Mencerna makanan", "Menghasilkan urine", "Menyimpan lemak"], 0, "Sistem koordinasi menerima informasi, mengolahnya, dan membantu tubuh memberikan respons."),
        ("Homeostasis berarti ...", ["Menjaga kondisi internal tubuh tetap stabil", "Menghentikan kerja organ", "Menaikkan suhu tubuh tanpa batas", "Menghilangkan hormon"], 0, "Homeostasis menjaga kondisi tubuh dalam kisaran yang mendukung fungsi sel."),
        ("Insulin berperan mengatur ...", ["Kadar glukosa darah", "Pendengaran", "Warna kulit", "Gerak refleks"], 0, "Insulin membantu mengatur kadar glukosa darah."),
        ("Bagian neuron yang meneruskan impuls keluar badan sel adalah ...", ["Akson", "Dendrit", "Reseptor", "Kelenjar"], 0, "Akson meneruskan impuls dari badan sel neuron."),
        ("Ketika tubuh kepanasan, respons untuk melepas panas adalah ...", ["Berkeringat", "Menggigil", "Mengurangi aliran darah kulit", "Menghentikan pernapasan"], 0, "Keringat membantu tubuh melepaskan panas.")
    ],
    1: [
        ("Zat aditif ditambahkan pada makanan untuk ...", ["Mengubah rasa, warna, tekstur, atau daya simpan", "Menghilangkan semua nutrisi", "Menghentikan pencernaan", "Mengganti fungsi organ"], 0, "Zat aditif memiliki fungsi tertentu pada makanan."),
        ("Fungsi zat pengawet adalah ...", ["Memperlambat kerusakan makanan", "Membuat makanan bergerak", "Menambah oksigen", "Mengubah makanan menjadi air"], 0, "Pengawet membantu memperlambat kerusakan makanan."),
        ("Zat adiktif dapat menyebabkan ...", ["Ketergantungan", "Pertumbuhan tulang seketika", "Penglihatan selalu tajam", "Tubuh tidak perlu tidur"], 0, "Sebagian zat adiktif dapat menyebabkan ketergantungan."),
        ("Sikap bijak memilih makanan kemasan adalah ...", ["Membaca label kemasan", "Memilih berdasarkan warna", "Mengabaikan kedaluwarsa", "Mengonsumsi sebanyak mungkin"], 0, "Membaca label membantu mengenali bahan dan informasi produk."),
        ("Upaya menghindari zat adiktif adalah ...", ["Menolak ajakan berisiko dan mencari dukungan", "Mengikuti semua ajakan teman", "Menyembunyikan masalah", "Mencoba zat tanpa informasi"], 0, "Kebiasaan positif dan dukungan orang tepercaya membantu mencegah penyalahgunaan.")
    ],
    2: [
        ("Pubertas merupakan tahap ...", ["Perubahan tubuh menuju kematangan reproduksi", "Berhentinya semua hormon", "Hilangnya fungsi organ", "Penuaan semua sel"], 0, "Pubertas melibatkan perubahan fisik dan hormonal."),
        ("Fertilisasi adalah ...", ["Pertemuan sel sperma dan ovum", "Pembentukan urine", "Pencernaan protein", "Pembentukan sel kulit"], 0, "Fertilisasi menghasilkan zigot dari pertemuan sperma dan ovum."),
        ("Menstruasi berkaitan dengan ...", ["Sistem reproduksi dan pengaruh hormon", "Sistem rangka saja", "Paru-paru saja", "Kuku saja"], 0, "Siklus menstruasi dipengaruhi hormon."),
        ("Menjaga kesehatan reproduksi dapat dilakukan dengan ...", ["Menjaga kebersihan dan mencari informasi tepercaya", "Mengabaikan keluhan", "Tidak pernah beristirahat", "Menghindari konsultasi"], 0, "Kebersihan dan informasi yang benar penting bagi kesehatan reproduksi."),
        ("Pertumbuhan terutama berkaitan dengan ...", ["Perubahan ukuran tubuh", "Perubahan warna benda", "Aliran listrik", "Fermentasi"], 0, "Pertumbuhan berkaitan dengan bertambahnya ukuran tubuh.")
    ],
    3: [
        ("DNA berfungsi menyimpan ...", ["Informasi genetik", "Suara", "Cahaya", "Arus listrik"], 0, "DNA membawa informasi genetik."),
        ("Gen merupakan ...", ["Bagian DNA yang membawa informasi sifat", "Organ pencernaan", "Jenis hormon", "Sel darah"], 0, "Gen adalah bagian DNA yang membawa informasi genetik."),
        ("Susunan genetik disebut ...", ["Genotipe", "Fenotipe", "Fermentasi", "Homeostasis"], 0, "Genotipe adalah susunan genetik."),
        ("Contoh bioteknologi konvensional adalah ...", ["Fermentasi untuk membuat tempe", "Membuat magnet dengan listrik", "Mengukur suhu", "Menyusun rangkaian"], 0, "Tempe dibuat dengan memanfaatkan proses fermentasi."),
        ("Bioteknologi perlu mempertimbangkan ...", ["Keamanan, etika, dan dampak lingkungan", "Warna kemasan saja", "Kecepatan tanpa risiko", "Harga saja"], 0, "Penerapan bioteknologi perlu mempertimbangkan manfaat dan risikonya.")
    ],
    4: [
        ("Arus listrik adalah ...", ["Aliran muatan listrik", "Aliran suara", "Perubahan bentuk benda", "Aliran air di akar"], 0, "Arus listrik merupakan aliran muatan."),
        ("Hukum Ohm menghubungkan ...", ["Tegangan, arus, dan hambatan", "Massa, warna, dan bau", "Suhu, suara, dan cahaya", "DNA, gen, dan kromosom"], 0, "Hukum Ohm dinyatakan dengan V = I × R."),
        ("Pada rangkaian seri, komponen berada ...", ["Dalam satu jalur", "Pada cabang terpisah", "Tanpa sumber energi", "Tanpa arus"], 0, "Rangkaian seri memiliki satu jalur arus."),
        ("Arus listrik dapat menghasilkan ...", ["Medan magnet", "DNA", "Hormon insulin", "Oksigen"], 0, "Arus listrik dapat menghasilkan medan magnet."),
        ("Contoh energi alternatif terbarukan adalah ...", ["Energi matahari", "Batu bara", "Bensin", "Minyak bumi"], 0, "Energi matahari merupakan sumber energi terbarukan.")
    ],
    5: [
        ("Pencemaran air dapat terjadi akibat ...", ["Pembuangan limbah ke perairan", "Penanaman pohon", "Penghematan listrik", "Penggunaan energi matahari"], 0, "Limbah dapat menurunkan kualitas air."),
        ("Salah satu gas rumah kaca adalah ...", ["Karbon dioksida", "Oksigen", "Nitrogen", "Helium"], 0, "Karbon dioksida termasuk gas rumah kaca."),
        ("Tindakan mengurangi sampah adalah ...", ["Menggunakan kembali barang yang masih layak", "Membuang sampah ke sungai", "Membakar semua sampah plastik", "Menggunakan barang sekali pakai terus-menerus"], 0, "Penggunaan kembali membantu mengurangi jumlah sampah."),
        ("Reboisasi merupakan kegiatan ...", ["Menanam kembali hutan", "Membuang limbah", "Menguras sungai", "Mengurangi oksigen"], 0, "Reboisasi dilakukan untuk memulihkan kawasan hutan."),
        ("Contoh perilaku ramah lingkungan adalah ...", ["Menghemat energi dan air", "Membuang sampah sembarangan", "Membiarkan keran terbuka", "Menggunakan listrik tanpa kebutuhan"], 0, "Penghematan sumber daya membantu menjaga lingkungan.")
    ]
}

# =====================================================
# SESSION STATE
# =====================================================

if "game_score" not in st.session_state:
    st.session_state.game_score = 0

if "quiz_history" not in st.session_state:
    st.session_state.quiz_history = []

if "game_questions" not in st.session_state:
    st.session_state.game_questions = random.sample(
        [q for group in bank_soal.values() for q in group], 5
    )

if "game_round" not in st.session_state:
    st.session_state.game_round = 1

# =====================================================
# STYLE DAN ILUSTRASI KARTUN SAINS
# =====================================================


st.markdown("""
<style>
/* BACKGROUND UTAMA */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: linear-gradient(135deg,#10182c,#172b46,#10182c) !important;
    color: #ffffff !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    max-width: 1400px !important;
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
}

/* JUDUL */
h1, h2, h3, h4 {
    color: #ffffff !important;
    font-weight: 800 !important;
}

p, li, label, span {
    color: #ffffff;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#132541,#21496a,#182b48) !important;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* KARTU MATERI DAN HERO */
.sf-card {
    background: linear-gradient(135deg,#203c5d,#1c3150) !important;
    border: 1px solid #5288a9;
    border-radius: 22px;
    padding: 25px;
    margin: 15px 0;
    box-shadow: 0 8px 25px #0005;
}

.sf-card h3 {
    color: #65e3ff !important;
}

.sf-card p {
    color: #ffffff !important;
    font-size: 17px;
    line-height: 1.7;
}

.sf-hero {
    background: linear-gradient(120deg,#142c4c,#285a79,#573c82);
    border: 2px solid #78dfff;
    border-radius: 28px;
    padding: 35px;
    margin: 10px 0 30px 0;
    box-shadow: 0 0 30px #2bd9ff33;
    overflow: visible;
}

.sf-hero h1 {
    color: #ffffff !important;
    font-size: clamp(2.5rem,5vw,4.5rem);
    font-weight: 900;
}

.sf-hero h3 {
    color: #9ff3ff !important;
}

.sf-hero p {
    color: #ffffff !important;
    font-size: 18px;
    line-height: 1.7;
}

.sf-chip {
    display: inline-block;
    background: #173e5c;
    color: #9ff3ff !important;
    border: 1px solid #70d9f5;
    border-radius: 50px;
    padding: 7px 15px;
    margin: 4px;
}

/* INPUT PUTIH DENGAN TULISAN HITAM */
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background: #ffffff !important;
    color: #111111 !important;
    border: 1px solid #b8c8d8 !important;
    border-radius: 10px !important;
}

.stTextInput label,
.stSelectbox label,
.stRadio label,
.stCheckbox label {
    color: #ffffff !important;
}

/* SELECTBOX */
.stSelectbox div[data-baseweb="select"] {
    background: #ffffff !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #111111 !important;
}

/* RADIO DAN KUIS */
[data-testid="stRadio"] > div {
    background: #ffffff !important;
    border-radius: 12px;
    padding: 12px 16px;
    margin: 8px 0;
}

[data-testid="stRadio"] label,
[data-testid="stRadio"] label p,
[data-testid="stRadio"] label span {
    color: #111111 !important;
}

/* TOMBOL */
div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg,#00a6bd,#6754d8) !important;
    color: #ffffff !important;
    border: 1px solid #90ecff !important;
    border-radius: 12px !important;
    font-weight: bold !important;
    min-height: 45px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg,#15c9dc,#8068ff) !important;
    border: 1px solid #ffffff !important;
}

/* METRIC */
[data-testid="stMetric"] {
    background: #1c3655 !important;
    border: 1px solid #5d9fbd;
    border-radius: 16px;
    padding: 18px;
}

[data-testid="stMetric"] label,
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: #9ff3ff !important;
}

/* EXPANDER */
[data-testid="stExpander"] {
    background: #ffffff !important;
    border-radius: 14px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] p,
[data-testid="stExpander"] li {
    color: #111111 !important;
}

/* DATAFRAME */
[data-testid="stDataFrame"] {
    background: #ffffff !important;
}

/* NOTIFIKASI */
.stAlert p {
    color: #111111 !important;
}

/* HINDARI KONTEN TERPOTONG */
section.main {
    overflow: visible !important;
}

</style>
""", unsafe_allow_html=True)

# Ilustrasi SVG laboratorium sains, tidak memerlukan gambar eksternal
st.markdown("""
<div class="sf-hero">
<div style="display:flex;flex-wrap:wrap;align-items:center;gap:25px;">
<div style="flex:1;min-width:280px;">
<span class="sf-chip">🔬 VIRTUAL SCIENCE LAB</span>
<h1>SCIENCE FUN</h1>
<h3>Belajar IPA dengan cara yang seru!</h3>
<p>Jelajahi ilmu pengetahuan, lakukan tantangan, mainkan game,
dan uji kemampuanmu di laboratorium virtual.</p>
<span class="sf-chip">📚 Materi</span>
<span class="sf-chip">🎮 Game</span>
<span class="sf-chip">🧠 Kuis</span>
<span class="sf-chip">🏆 Progres</span>
</div>
<div style="flex:1;min-width:260px;text-align:center;">
<svg viewBox="0 0 420 260" width="100%" style="max-width:420px">
<circle cx="210" cy="130" r="115" fill="#9deeff" opacity=".10"/>
<circle cx="55" cy="50" r="6" fill="#ffd86e"/>
<circle cx="350" cy="30" r="8" fill="#a5f3fc"/>
<path d="M95 205 L330 205 L350 230 L75 230 Z" fill="#6bd4e8"/>
<rect x="100" y="155" width="220" height="50" rx="10" fill="#b8e9f7"/>
<rect x="120" y="165" width="180" height="30" rx="5" fill="#284968"/>
<path d="M150 50 L190 50 L185 90 L220 165 Q225 185 205 185 L135 185 Q115 185 125 165 L160 90 Z" fill="#c4f6ff" stroke="#fff" stroke-width="4"/>
<path d="M140 145 L210 145 L225 170 Q230 180 210 180 L135 180 Q120 180 130 160 Z" fill="#36b8d7"/>
<circle cx="160" cy="160" r="5" fill="#e9ffff"/>
<circle cx="190" cy="170" r="4" fill="#e9ffff"/>
<rect x="250" y="65" width="45" height="95" rx="20" fill="#a9f2e2" stroke="#fff" stroke-width="4"/>
<rect x="260" y="50" width="25" height="20" rx="4" fill="#fff"/>
<path d="M252 120 Q270 110 293 125 L293 145 Q270 160 252 145 Z" fill="#27bd9b"/>
<circle cx="272" cy="130" r="5" fill="#eaffff"/>
<path d="M60 130 L80 130 L80 155 L60 155 Z" fill="#ffc56d"/>
<path d="M55 120 L85 120 L80 130 L60 130 Z" fill="#fff0bd"/>
<path d="M320 150 L340 150 L340 180 L320 180 Z" fill="#9bdcff"/>
<path d="M315 140 L345 140 L340 150 L320 150 Z" fill="#fff"/>
<path d="M210 25 L220 45 L240 50 L220 60 L210 80 L200 60 L180 50 L200 45 Z" fill="#ffe27b"/>
</svg>
</div>
</div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# NAVIGASI
# =====================================================

menu = st.sidebar.radio(
    "🧪 MENU SCIENCE FUN",
    ["🏠 Beranda", "📚 Materi", "🎮 Game Sains", "🧠 Kuis IPA", "🏆 Progres"]
)

st.sidebar.markdown("### 👤 Identitas Peserta")
nama_peserta = st.sidebar.text_input("Nama Peserta", value="Siswa").strip()
if not nama_peserta:
    nama_peserta = "Siswa"

st.sidebar.markdown("---")
st.sidebar.caption("SCIENCE FUN • IPA KELAS IX")
st.sidebar.info("Belajar • Bermain • Berprestasi")

# =====================================================
# BERANDA
# =====================================================

if menu == "🏠 Beranda":
    st.markdown("## 🚀 Selamat datang, penjelajah sains!")

    st.markdown("""
    <div class="sf-card">
    <h3>🧑‍🔬 Laboratorium Petualangan</h3>
    <p>Di sini kamu bisa belajar berbagai materi IPA kelas IX,
    menjawab tantangan sains, mengikuti kuis, dan mengumpulkan poin.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("📚 Materi", "6 Bab")
    c2.metric("🎮 Game", "5 Tantangan")
    c3.metric("🧠 Kuis", "Nilai 0–100")

    st.markdown("## 🧪 Jelajahi dunia sains")

    for i, b in enumerate(bab):
        st.markdown(f"""
        <div class="sf-card">
        <h3>{b['icon']} Bab {i+1}: {html.escape(b['title'])}</h3>
        <p>{html.escape(b['intro'])}</p>
        </div>
        """, unsafe_allow_html=True)

# =====================================================
# MATERI
# =====================================================

elif menu == "📚 Materi":
    idx = st.selectbox(
        "Pilih bab materi",
        range(6),
        format_func=lambda i: f"Bab {i+1} — {bab[i]['title']}"
    )

    selected = bab[idx]

    st.markdown(f"""
    <div class="sf-card">
    <h2>{selected['icon']} {html.escape(selected['title'])}</h2>
    <p>{html.escape(selected['intro'])}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 📖 Pelajari submateri")

    for title, content in selected["sections"]:
        with st.expander("🔍 " + title, expanded=True):
            st.write(content)

    st.success("💡 Rangkuman: " + selected["summary"])

# =====================================================
# GAME SAINS
# =====================================================

elif menu == "🎮 Game Sains":
    st.markdown("## 🎮 Tantangan Cepat Sains")

    st.markdown("""
    <div class="sf-card">
    <h3>🎯 Misi Penjelajah Sains</h3>
    <p>Jawab 5 soal acak dari enam bab IPA. Setiap jawaban benar
    mendapatkan 10 poin. Selesaikan tantangan dan lihat hasilmu!</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🎲 Mulai Ronde Baru"):
        st.session_state.game_round += 1
        st.session_state.game_questions = random.sample(
            [q for group in bank_soal.values() for q in group], 5
        )
        st.session_state.pop("game_result", None)
        st.rerun()

    with st.form("game_form"):
        jawaban_game = []

        for i, q in enumerate(st.session_state.game_questions):
            st.markdown(f"### 🧪 Tantangan {i+1}")
            st.write(q[0])
            jawaban_game.append(
                st.radio(
                    "Pilih jawaban:",
                    q[1],
                    key=f"game_{st.session_state.game_round}_{i}"
                )
            )

        submit_game = st.form_submit_button("🏁 Periksa Jawaban")

    if submit_game:
        poin = sum(
            10 for i, q in enumerate(st.session_state.game_questions)
            if jawaban_game[i] == q[1][q[2]]
        )

        simpan_progres(
            nama_peserta,
            "Game",
            f"Tantangan Sains Ronde {st.session_state.game_round}",
            poin
        )
        st.session_state.game_score = total_game(nama_peserta)
        st.session_state.game_result = {
            "poin": poin,
            "jawaban": jawaban_game,
            "soal": st.session_state.game_questions
        }

    if "game_result" in st.session_state:
        hasil = st.session_state.game_result

        st.markdown("## 🏆 Hasil Tantangan")
        c1, c2 = st.columns(2)
        c1.metric("🌟 Poin Ronde", f"{hasil['poin']}/50")
        c2.metric("🎮 Total Poin", total_game(nama_peserta))

        for i, q in enumerate(hasil["soal"]):
            if hasil["jawaban"][i] == q[1][q[2]]:
                st.success(f"Tantangan {i+1}: Benar!")
            else:
                st.error(f"Tantangan {i+1}: Belum tepat.")

                st.write("Jawaban benar:", q[1][q[2]])
            st.info(q[3])

# =====================================================
# KUIS IPA
# =====================================================

elif menu == "🧠 Kuis IPA":
    st.markdown("## 🧠 Kuis Pemahaman IPA")

    st.markdown("""
    <div class="sf-card">
    <h3>📋 Uji Pengetahuanmu</h3>
    <p>Pilih satu bab, jawab lima soal, lalu hitung nilai akhir.
    Setiap soal bernilai 20 poin.</p>
    </div>
    """, unsafe_allow_html=True)

    idx = st.selectbox(
        "Pilih bab kuis",
        range(6),
        format_func=lambda i: f"Bab {i+1} — {bab[i]['title']}",
        key="quiz_chapter"
    )

    questions = bank_soal[idx]

    with st.form(f"quiz_form_{idx}"):
        jawaban_kuis = []

        for i, q in enumerate(questions):
            st.markdown(f"### 📝 Soal {i+1}")
            st.write(q[0])

            jawaban_kuis.append(
                st.radio(
                    "Pilih jawaban:",
                    q[1],
                    key=f"quiz_{idx}_{i}"
                )
            )

        submit_kuis = st.form_submit_button("📊 Hitung Nilai Akhir")

    if submit_kuis:
        benar = sum(
            1 for i, q in enumerate(questions)
            if jawaban_kuis[i] == q[1][q[2]]
        )

        nilai = round(benar / len(questions) * 100)

        simpan_progres(
            nama_peserta,
            "Kuis",
            bab[idx]["title"],
            nilai,
            benar,
            len(questions)
        )

        st.session_state.quiz_result = {
            "bab": idx,
            "nilai": nilai,
            "benar": benar,
            "total": len(questions),
            "jawaban": jawaban_kuis,
            "soal": questions
        }

        st.session_state.quiz_history.append({
            "Bab": bab[idx]["title"],
            "Nilai": nilai,
            "Benar": benar,
            "Total": len(questions)
        })

    if "quiz_result" in st.session_state:
        hasil = st.session_state.quiz_result

        if hasil["bab"] == idx:
            st.markdown("## 🏆 HASIL KUIS")

            c1, c2, c3 = st.columns(3)
            c1.metric("🎯 Nilai Akhir", f"{hasil['nilai']}/100")
            c2.metric("✅ Benar", f"{hasil['benar']}/{hasil['total']}")
            c3.metric("❌ Salah", hasil["total"] - hasil["benar"])

            if hasil["nilai"] >= 80:
                st.success("Hebat! Pemahamanmu sangat baik! 🌟")
            elif hasil["nilai"] >= 60:
                st.info("Bagus! Terus tingkatkan pemahamanmu! 💪")
            else:
                st.warning("Yuk, pelajari kembali materi dan coba lagi! 📚")

            st.markdown("## 📖 Pembahasan Jawaban")

            for i, q in enumerate(hasil["soal"]):
                if hasil["jawaban"][i] == q[1][q[2]]:
                    st.success(f"Soal {i+1}: Jawabanmu benar!")
                else:
                    st.error(f"Soal {i+1}: Jawabanmu belum tepat!")

                st.write("Jawaban benar:", q[1][q[2]])
                st.info(q[3])

# =====================================================
# PROGRES
# =====================================================

elif menu == "🏆 Progres":
    st.markdown("## 🏆 Perjalanan Belajarmu")
    st.write("Nama peserta:", nama_peserta)

    data = ambil_progres(nama_peserta)
    data_kuis = [x for x in data if x[0] == "Kuis"]

    c1, c2 = st.columns(2)
    c1.metric("🎮 Total Poin Game", total_game(nama_peserta))
    c2.metric("🧠 Jumlah Kuis", len(data_kuis))

    if data:
        st.markdown("## 📊 Riwayat Belajar")

        tabel = []
        for x in data:
            tabel.append({
                "Jenis": x[0],
                "Bab / Tantangan": x[1],
                "Skor": x[2],
                "Benar": x[3] if x[3] is not None else "-",
                "Total Soal": x[4] if x[4] is not None else "-",
                "Tanggal": x[5]
            })

        st.dataframe(tabel, use_container_width=True)

        if data_kuis:
            rata = sum(x[2] for x in data_kuis) / len(data_kuis)
            nilai_tertinggi = max(x[2] for x in data_kuis)

            c1, c2 = st.columns(2)
            c1.metric("📈 Rata-rata Nilai Kuis", f"{rata:.1f}")
            c2.metric("🌟 Nilai Tertinggi", nilai_tertinggi)

    else:
        st.info("Belum ada riwayat belajar. Mulai game atau kuis terlebih dahulu!")

    st.markdown("""
    <div class="sf-card">
        <h3>💡 Tetap Semangat!</h3>
        <p>Progres game dan kuismu tersimpan permanen di database lokal.
        Riwayat akan tetap ada meskipun aplikasi ditutup atau dijalankan kembali.</p>
    </div>
    """, unsafe_allow_html=True)