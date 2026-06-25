# ==========================================================
# CAMPUSGPT PREMIUM FINAL V3
# PART 1
# ==========================================================

import streamlit as st
import pandas as pd
import google.generativeai as genai
from PyPDF2 import PdfReader
from datetime import datetime

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="CampusGPT Premium",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# GEMINI CONFIG
# ==========================================================

GEMINI_API_KEY = "AQ.Ab8RN6KgvpoUCtfO32ER1yKMlfU5BxhQz2C_wAnrVY5IIZlVsw"
try:

    genai.configure(
        api_key=GEMINI_API_KEY
    )

    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )

    GEMINI_STATUS = True

except Exception as e:

    GEMINI_STATUS = False
    GEMINI_ERROR = str(e)

# ==========================================================
# SESSION STATE
# ==========================================================

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": """
Halo 👋

Saya adalah CampusGPT Premium.


"""
        }
    ]

if "chat_count" not in st.session_state:
    st.session_state.chat_count = 0

if "document_count" not in st.session_state:
    st.session_state.document_count = 0

if "question_count" not in st.session_state:
    st.session_state.question_count = 0

if "thesis_count" not in st.session_state:
    st.session_state.thesis_count = 0

if "last_summary" not in st.session_state:
    st.session_state.last_summary = ""

if "last_question" not in st.session_state:
    st.session_state.last_question = ""

if "last_thesis" not in st.session_state:
    st.session_state.last_thesis = ""

# ==========================================================
# GEMINI FUNCTION
# ==========================================================

def ask_gemini(prompt):
    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        error_text = str(e)

        if "429" in error_text:

            return """
⚠️ Kuota Gemini API habis.

Silakan:

1. Tunggu beberapa menit
2. Atau gunakan API Key baru
3. Atau upgrade plan Gemini API

Kemudian coba lagi.
"""

        return f"❌ Error Gemini\n\n{error_text}"

# ==========================================================
# PDF READER
# ==========================================================

def read_pdf(uploaded_file):

    text = ""

    try:

        pdf = PdfReader(uploaded_file)

        total_pages = len(pdf.pages)

        for i in range(total_pages):

            page = pdf.pages[i]

            page_text = page.extract_text()

            if page_text:

                text += (
                    f"\n\n=== HALAMAN {i+1} ===\n\n"
                )

                text += page_text

    except Exception as e:

        return f"Gagal membaca PDF: {e}"

    return text

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fc;
    color: #000000;
}

h1,h2,h3,h4,h5,h6,p,span,label,div {
    color: #111827 !important;
}

section[data-testid="stSidebar"] {
    background: #0f172a;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

.stMetric{
    background:white;
    padding:15px;
    border-radius:15px;
    box-shadow:0 4px 15px rgba(0,0,0,0.08);
}

[data-testid="stDataFrame"]{
    border-radius:15px;
    overflow:hidden;
}

.stAlert{
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
        width=120
    )

    st.markdown("## 🎓 CampusGPT")

    st.caption("""
AI Academic Assistant

Powered by Kel 2 AI
""")

    st.divider()

    if GEMINI_STATUS:
        st.success("🟢 Gemini Connected")
    else:
        st.error("🔴 Gemini Offline")

    st.divider()

    menu = st.radio(
        "Pilih Menu",
        [
            "🏠 Dashboard",
            "🤖 AI Chatbot",
            "📄 Ringkas Dokumen",
            "❓ Generator Soal",
            "🎓 Asisten Skripsi",
            "📚 Materi Kuliah",
            "📊 Statistik",
            "⚙️ Pengaturan"
        ]
    )

# ==========================================================
# DASHBOARD MODERN
# ==========================================================

if menu == "🏠 Dashboard":

    st.markdown("""
    <div style="
        background:linear-gradient(135deg,#2563eb,#7c3aed);
        padding:40px;
        border-radius:25px;
        color:white;
        margin-bottom:20px;
    ">
        <h1 style="margin:0;">🎓 CampusGPT Premium</h1>
        <p style="font-size:18px;">
            AI Academic Assistant Berbasis Gemini AI
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ===============================
    # STATISTIK
    # ===============================

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "💬 Total Chat",
            st.session_state.chat_count
        )

    with c2:
        st.metric(
            "📄 Dokumen",
            st.session_state.document_count
        )

    with c3:
        st.metric(
            "❓ Soal",
            st.session_state.question_count
        )

    with c4:
        st.metric(
            "🎓 Draft Skripsi",
            st.session_state.thesis_count
        )

    st.divider()

    kiri, kanan = st.columns([2,1])

    # ===============================
    # KOLOM KIRI
    # ===============================

    with kiri:

        st.markdown("## 📌 Aktivitas Sistem")

        st.success("🤖 AI Chatbot Online")
        st.success("📄 Ringkasan PDF Siap Digunakan")
        st.success("🎓 Asisten Skripsi Aktif")
        st.success("❓ Generator Soal Aktif")

        st.write("")

        st.markdown("## 📅 Jadwal Kuliah Mingguan")

        jadwal = pd.DataFrame({

            "Hari":[
                "Senin",
                "Senin",
                "Selasa",
                "Selasa",
                "Kamis",
                "Jumat"
            ],

            "Mulai":[
                "10:00",
                "13:00",
                "07:30",
                "15:30",
                "07:30",
                "15:30"
            ],

            "Selesai":[
                "12:00",
                "15:30",
                "10:00",
                "18:00",
                "10:00",
                "18:00"
            ],

            "Mata Kuliah":[
                "Metodologi Penelitian",
                "Technopreneur",
                "Pemrograman Sistem Bergerak",
                "Internet Of Things",
                "Kecerdasan Buatan",
                "Geography Information System"
            ],

            "Ruang":[
                "D.303 INF",
                "Labor Institusi",
                "D.303 INF",
                "Labor RPL",
                "D.409 INF",
                "Labor Geo"
            ],

            "Dosen":[
                "Heri Mulyono",
                "Irfan Fadhli",
                "Ami Anggraini Samudra",
                "Heri Mulyono",
                "Satrio Junaidi",
                "Rika Despica"
            ]
        })

        st.dataframe(
            jadwal,
            width="stretch",
            hide_index=True
        )

        st.info(
            "📢 Hari Rabu tidak terdapat jadwal perkuliahan."
        )

    # ===============================
    # KOLOM KANAN
    # ===============================

    with kanan:

        st.markdown("## 🎯 Target IPK")

        ipk = 4.00
        target = 4.00

        st.progress(1.0)

        st.metric(
            "IPK Saat Ini",
            ipk
        )

        st.metric(
            "Target IPK",
            target
        )

        st.divider()

        st.markdown("## 🔥 Progress Semester")

        st.progress(0.78)

        st.success("78% Semester Berjalan")

        st.divider()

        st.markdown("## ⏰ Waktu Saat Ini")

        st.info(
            datetime.now().strftime(
                "%d %B %Y\n%H:%M:%S"
            )
        )

        st.divider()

        st.markdown("## 📚 Mata Kuliah Aktif")

        st.write("• Metodologi Penelitian")
        st.write("• Technopreneur")
        st.write("• Pemrograman Sistem Bergerak")
        st.write("• Internet Of Things")
        st.write("• Kecerdasan Buatan")
        st.write("• GIS")

    st.divider()

    # ===============================
    # RIWAYAT CHAT
    # ===============================

    st.markdown("## 📜 Riwayat Chat Terakhir")

    history_data = st.session_state.messages[-5:]

    for msg in history_data:

        text = msg["content"]

        if len(text) > 150:
            text = text[:150] + "..."

        if msg["role"] == "user":
            st.info(f"👤 {text}")
        else:
            st.success(f"🤖 {text}")
# ==========================================================
# PART 2 DIMULAI SETELAH BARIS INI
# ==========================================================
# ==========================================================
# AI CHATBOT
# ==========================================================

# ==========================================================
# AI CHATBOT PREMIUM WHATSAPP STYLE
# ==========================================================

# ==========================================================
# AI CHATBOT PREMIUM
# ==========================================================

elif menu == "🤖 AI Chatbot":

    st.title("🤖 CampusGPT Premium")

    st.caption(
        "Asisten AI untuk Mahasiswa Informatika"
    )

    st.divider()

    # ==========================================
    # QUICK PROMPT
    # ==========================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button(
            "🧠 Machine Learning",
            use_container_width=True
        ):

            prompt = "Jelaskan Machine Learning secara lengkap."

            reply = ask_gemini(prompt)

            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

            st.rerun()

    with col2:
        if st.button(
            "🤖 Artificial Intelligence",
            use_container_width=True
        ):

            prompt = "Apa itu Artificial Intelligence?"

            reply = ask_gemini(prompt)

            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

            st.rerun()

    with col3:
        if st.button(
            "📱 Flutter",
            use_container_width=True
        ):

            prompt = "Jelaskan Flutter dan kegunaannya."

            reply = ask_gemini(prompt)

            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

            st.rerun()

    with col4:
        if st.button(
            "🎓 Ide Skripsi AI",
            use_container_width=True
        ):

            prompt = "Berikan 10 ide skripsi AI terbaru."

            reply = ask_gemini(prompt)

            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

            st.rerun()

    st.divider()

    # ==========================================
    # TOMBOL HAPUS CHAT
    # ==========================================

    if st.button("🗑️ Hapus Riwayat Chat"):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": """
Halo 👋

Saya adalah CampusGPT Premium.

Saya dapat membantu:

✅ Artificial Intelligence
✅ Machine Learning
✅ Deep Learning
✅ Flutter
✅ Python
✅ Penelitian
✅ Skripsi
✅ Ringkasan Dokumen
✅ Generator Soal
"""
            }
        ]

        st.rerun()

    # ==========================================
    # CHAT HISTORY
    # ==========================================

    for msg in st.session_state.messages:

        role = msg.get("role", "assistant")

        content = str(
            msg.get("content", "")
        )

        with st.chat_message(
            "user" if role == "user"
            else "assistant"
        ):
            st.markdown(content)

    # ==========================================
    # CHAT INPUT
    # ==========================================

    user_prompt = st.chat_input(
        "Tanyakan sesuatu kepada CampusGPT..."
    )

    if user_prompt:

        st.session_state.chat_count += 1

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_prompt
            }
        )

        with st.spinner(
            "🤖 CampusGPT sedang berpikir..."
        ):

            prompt = f"""
Anda adalah CampusGPT Premium.

Anda adalah asisten akademik profesional.

Fokus:
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Data Mining
- Flutter
- Python
- Skripsi
- Penelitian
- Informatika

Jawablah menggunakan bahasa Indonesia yang jelas,
profesional, dan mudah dipahami mahasiswa.

Pertanyaan:
{user_prompt}
"""

            response = ask_gemini(prompt)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.rerun()

# ==========================================================
# RINGKAS DOKUMEN
# ==========================================================

elif menu == "📄 Ringkas Dokumen":

    st.title("📄 Ringkas Dokumen AI")

    st.info(
        "Upload PDF lalu CampusGPT akan membuat ringkasan otomatis."
    )

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file:

        st.success(
            f"File berhasil diupload: {uploaded_file.name}"
        )

        if st.button("📄 Ringkas Dokumen"):

            st.session_state.document_count += 1

            with st.spinner("Membaca PDF..."):

                pdf_text = read_pdf(uploaded_file)

            with st.spinner("Membuat Ringkasan..."):

                prompt = f"""
                Ringkas dokumen berikut.

                Berikan:

                1. Ringkasan Utama
                2. Poin Penting
                3. Kesimpulan
                4. Saran

                Dokumen:

                {pdf_text[:12000]}
                """

                result = ask_gemini(prompt)

            st.subheader("📑 Hasil Ringkasan")

            st.markdown(result)

# ==========================================================
# GENERATOR SOAL
# ==========================================================

elif menu == "❓ Generator Soal":

    st.title("❓ Generator Soal AI")

    topik = st.text_input(
        "Topik Soal"
    )

    jumlah = st.slider(
        "Jumlah Soal",
        5,
        30,
        10
    )

    jenis = st.selectbox(
        "Jenis Soal",
        [
            "Pilihan Ganda",
            "Essay"
        ]
    )

    if st.button("🚀 Generate Soal"):

        if topik == "":

            st.warning(
                "Masukkan topik terlebih dahulu."
            )

        else:

            st.session_state.question_count += jumlah

            with st.spinner(
                "Membuat soal..."
            ):

                prompt = f"""
                Buatkan {jumlah} soal.

                Topik:
                {topik}

                Jenis:
                {jenis}

                Sertakan kunci jawaban.
                """

                result = ask_gemini(prompt)

            st.markdown(result)

# ==========================================================
# ASISTEN SKRIPSI
# ==========================================================

elif menu == "🎓 Asisten Skripsi":

    st.title("🎓 Asisten Skripsi AI")

    fitur = st.selectbox(
        "Pilih Fitur",
        [
            "Judul Skripsi",
            "Latar Belakang",
            "Rumusan Masalah",
            "Tujuan Penelitian",
            "Hipotesis",
            "Metode Penelitian",
            "Kerangka Berpikir"
        ]
    )

    topik = st.text_input(
        "Masukkan Topik Penelitian"
    )

    if st.button("🚀 Generate Draft"):

        if topik == "":

            st.warning(
                "Masukkan topik penelitian."
            )

        else:

            st.session_state.thesis_count += 1

            with st.spinner(
                "Menyusun draft..."
            ):

                prompt = f"""
                Buatkan:

                {fitur}

                Untuk penelitian:

                {topik}

                Gunakan format akademik Indonesia.
                """

                result = ask_gemini(prompt)

            st.markdown(result)
            # ==========================================================
# MATERI KULIAH AI
# ==========================================================

elif menu == "📚 Materi Kuliah":

    st.title("📚 Materi Kuliah AI")

    matkul = st.selectbox(
        "Pilih Mata Kuliah",
        [
            "Kecerdasan Buatan",
            "Machine Learning",
            "Deep Learning",
            "Flutter",
            "Internet of Things",
            "Basis Data",
            "Data Mining",
            "Rekayasa Perangkat Lunak",
            "Algoritma dan Pemrograman"
        ]
    )

    st.divider()

    if st.button("📖 Jelaskan Materi"):

        with st.spinner("Menyiapkan materi..."):

            prompt = f"""
            Jelaskan materi berikut secara lengkap:

            {matkul}

            Untuk mahasiswa Informatika.

            Sertakan:

            1. Pengertian
            2. Konsep Dasar
            3. Cara Kerja
            4. Contoh Implementasi
            5. Kelebihan dan Kekurangan
            6. Kesimpulan
            """

            hasil = ask_gemini(prompt)

            st.markdown(hasil)

# ==========================================================
# STATISTIK
# ==========================================================

elif menu == "📊 Statistik":

    st.title("📊 Statistik Penggunaan")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "💬 Total Chat",
            st.session_state.chat_count
        )

    with col2:
        st.metric(
            "📄 Dokumen",
            st.session_state.document_count
        )

    with col3:
        st.metric(
            "❓ Soal",
            st.session_state.question_count
        )

    with col4:
        st.metric(
            "🎓 Draft Skripsi",
            st.session_state.thesis_count
        )

    st.divider()

    statistik = pd.DataFrame(
        {
            "Kategori": [
                "Chat",
                "Dokumen",
                "Soal",
                "Skripsi"
            ],
            "Jumlah": [
                st.session_state.chat_count,
                st.session_state.document_count,
                st.session_state.question_count,
                st.session_state.thesis_count
            ]
        }
    )

    st.subheader("📈 Grafik Aktivitas")

    st.bar_chart(
        statistik.set_index("Kategori")
    )

    st.divider()

    st.subheader("📋 Detail Statistik")

    st.dataframe(
        statistik,
        use_container_width=True,
        hide_index=True
    )

# ==========================================================
# PENGATURAN
# ==========================================================

elif menu == "⚙️ Pengaturan":

    st.title("⚙️ Pengaturan")

    dark_mode = st.toggle(
        "🌙 Dark Mode",
        value=False
    )

    notification = st.toggle(
        "🔔 Aktifkan Notifikasi",
        value=True
    )

    save_history = st.toggle(
        "💾 Simpan Riwayat Chat",
        value=True
    )

    auto_backup = st.toggle(
        "☁️ Auto Backup",
        value=True
    )

    st.divider()

    st.success(
        "Pengaturan berhasil diperbarui."
    )

    st.write(
        f"Dark Mode : {'Aktif' if dark_mode else 'Nonaktif'}"
    )

    st.write(
        f"Notifikasi : {'Aktif' if notification else 'Nonaktif'}"
    )

    st.write(
        f"Riwayat Chat : {'Aktif' if save_history else 'Nonaktif'}"
    )

    st.write(
        f"Auto Backup : {'Aktif' if auto_backup else 'Nonaktif'}"
    )

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

footer_col1, footer_col2 = st.columns([3, 1])

with footer_col1:

    st.caption(
        f"""
🎓 CampusGPT Premium

AI Academic Assistant Berbasis NLP dan Gemini AI

Dibangun menggunakan:
• Streamlit
• Python
• Google Gemini
• NLP

Tanggal:
{datetime.now().strftime('%d-%m-%Y')}
"""
    )

with footer_col2:

    st.success(
        "🟢 Gemini Online"
    )

# ==========================================================
# RIWAYAT CHAT DASHBOARD
# ==========================================================

if menu == "🏠 Dashboard":

    st.divider()

    st.subheader(
        "📜 Riwayat Chat Terakhir"
    )

    history_data = st.session_state.messages[-5:]

    for msg in history_data:

        role = msg["role"]

        text = msg["content"]

        if len(text) > 150:
            text = text[:150] + "..."

        if role == "assistant":
            st.success(
                f"🤖 {text}"
            )
        else:
            st.info(
                f"👤 {text}"
            )

# ==========================================================
# FINAL VERSION
# ==========================================================