import streamlit as st
import google.generativeai as genai
import os
import json
from data import (
    SCHOOL_INFO, STUDENTS, TEACHERS, BOOKS,
    EXTRACURRICULARS, SCHEDULE,
    get_all_students_flat, search_student_by_name,
    search_teacher_by_role, search_book
)


st.set_page_config(
    page_title="SMA Nusantara Bangsa - AI Assistant",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Merriweather:wght@400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(160deg, #0f2027, #203a43, #2c5364) !important;
    border-right: 1px solid rgba(255,255,255,0.08);
}
[data-testid="stSidebar"] * {
    color: #e0f2fe !important;
}
[data-testid="stSidebar"] .stRadio label {
    font-size: 0.95rem !important;
    font-weight: 500 !important;
    padding: 6px 4px;
    border-radius: 6px;
    transition: all 0.2s;
}
[data-testid="stSidebar"] .stRadio label:hover {
    color: #38bdf8 !important;
}

/* Main area */
.main .block-container {
    padding-top: 1.5rem;
    max-width: 1100px;
}

/* School banner */
.school-banner {
    background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 40%, #075985 100%);
    color: white;
    padding: 1.6rem 2rem;
    border-radius: 16px;
    margin-bottom: 1.4rem;
    display: flex;
    align-items: center;
    gap: 1.2rem;
    box-shadow: 0 8px 32px rgba(14,165,233,0.25);
}
.school-banner h1 {
    font-size: 1.7rem;
    font-weight: 800;
    margin: 0;
    line-height: 1.2;
}
.school-banner p {
    margin: 0.2rem 0 0;
    font-size: 0.9rem;
    opacity: 0.85;
}
.school-badge {
    font-size: 3rem;
    line-height: 1;
}

/* Section header */
.section-header {
    font-size: 1.3rem;
    font-weight: 700;
    color: #0369a1;
    border-left: 4px solid #0ea5e9;
    padding-left: 10px;
    margin: 1.2rem 0 0.8rem;
}

/* Cards */
.card-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 1rem;
    margin-bottom: 1rem;
}
.card {
    background: white;
    border: 1px solid #e0f2fe;
    border-radius: 12px;
    padding: 1rem 1.1rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    transition: transform 0.2s, box-shadow 0.2s;
}
.card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 18px rgba(14,165,233,0.15);
}
.card-title {
    font-weight: 700;
    color: #0c4a6e;
    font-size: 1rem;
    margin-bottom: 0.3rem;
}
.card-sub {
    color: #64748b;
    font-size: 0.82rem;
}
.badge {
    display: inline-block;
    background: #e0f2fe;
    color: #0369a1;
    font-size: 0.75rem;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 99px;
    margin-top: 0.3rem;
}
.badge-green { background: #dcfce7; color: #166534; }
.badge-amber { background: #fef9c3; color: #854d0e; }
.badge-red   { background: #fee2e2; color: #991b1b; }

/* Chat bubbles */
.chat-user {
    background: #0ea5e9;
    color: white;
    padding: 0.75rem 1rem;
    border-radius: 16px 16px 4px 16px;
    margin: 0.5rem 0 0.5rem 2rem;
    font-size: 0.93rem;
    line-height: 1.5;
}
.chat-bot {
    background: #f1f5f9;
    color: #1e293b;
    padding: 0.75rem 1rem;
    border-radius: 16px 16px 16px 4px;
    margin: 0.5rem 2rem 0.5rem 0;
    font-size: 0.93rem;
    line-height: 1.6;
    border: 1px solid #e2e8f0;
}
.chat-label {
    font-size: 0.72rem;
    font-weight: 600;
    color: #94a3b8;
    margin-bottom: 2px;
}

/* Table */
.styled-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.88rem;
}
.styled-table th {
    background: #0ea5e9;
    color: white;
    padding: 8px 12px;
    text-align: left;
    font-weight: 600;
}
.styled-table td {
    padding: 7px 12px;
    border-bottom: 1px solid #e2e8f0;
    color: #334155;
}
.styled-table tr:nth-child(even) td { background: #f8fafc; }
.styled-table tr:hover td { background: #e0f2fe; }

/* Input area */
.stTextInput input {
    border-radius: 10px !important;
    border: 1.5px solid #bae6fd !important;
    font-size: 0.93rem !important;
}
.stTextInput input:focus {
    border-color: #0ea5e9 !important;
    box-shadow: 0 0 0 3px rgba(14,165,233,0.15) !important;
}

/* Streamlit buttons */
.stButton button {
    background: linear-gradient(135deg, #0ea5e9, #0284c7) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    transition: all 0.2s !important;
}
.stButton button:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
}

/* Suggestion chips */
.chip-container {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 0.5rem 0 1rem;
}
.chip {
    background: #e0f2fe;
    color: #0369a1;
    padding: 6px 14px;
    border-radius: 99px;
    font-size: 0.82rem;
    font-weight: 500;
    cursor: pointer;
    border: 1px solid #bae6fd;
    transition: all 0.2s;
    display: inline-block;
}
.chip:hover {
    background: #0ea5e9;
    color: white;
}

hr.divider {
    border: none;
    border-top: 1px solid #e2e8f0;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0 1.5rem;'>
        <div style='font-size:3rem'>🏫</div>
        <div style='font-weight:800; font-size:1.1rem; line-height:1.3;'>SMA Nusantara<br>Bangsa</div>
        <div style='font-size:0.78rem; opacity:0.7; margin-top:4px;'>AI Assistant v1.0</div>
    </div>
    <hr style='border-color:rgba(255,255,255,0.15); margin-bottom:1.2rem;'>
    """, unsafe_allow_html=True)

    page = st.radio(
        "📌 Navigasi",
        options=[
            "🤖 AI Chatbot",
            "👨‍🎓 Data Siswa",
            "👩‍🏫 Data Guru",
            "📚 Perpustakaan",
            "🎯 Ekstrakurikuler",
            "📅 Jadwal Pelajaran",
            "🏫 Profil Sekolah",
        ],
        label_visibility="visible"
    )

    st.markdown("""
    <hr style='border-color:rgba(255,255,255,0.15); margin: 1.2rem 0;'>
    <div style='font-size:0.75rem; opacity:0.55; line-height:1.6;'>
    Powered by Claude AI<br>
    © 2026 SMA Nusantara Bangsa
    </div>
    """, unsafe_allow_html=True)


st.markdown(f"""
<div class="school-banner">
    <div class="school-badge">🏫</div>
    <div>
        <h1>SMA Nusantara Bangsa</h1>
        <p>📍 {SCHOOL_INFO['alamat']} &nbsp;|&nbsp; ✅ Akreditasi {SCHOOL_INFO['akreditasi']}</p>
    </div>
</div>
""", unsafe_allow_html=True)


if page == "🤖 AI Chatbot":
    st.markdown('<div class="section-header">💬 AI Chatbot Sekolah</div>', unsafe_allow_html=True)
    st.markdown("Tanyakan apa saja tentang **siswa, guru, buku, jadwal, atau ekskul** — AI siap membantu!")

    # Build school context for system prompt
    school_context = f"""
Kamu adalah asisten AI resmi SMA Nusantara Bangsa. Jawab pertanyaan dengan ramah, sopan, dan informatif dalam Bahasa Indonesia.

=== PROFIL SEKOLAH ===
{json.dumps(SCHOOL_INFO, ensure_ascii=False, indent=2)}

=== DATA SISWA (ringkasan per kelas) ===
{json.dumps({k: [s['nama'] for s in v] for k, v in STUDENTS.items()}, ensure_ascii=False, indent=2)}

=== DETAIL SISWA LENGKAP ===
{json.dumps(get_all_students_flat(), ensure_ascii=False, indent=2)}

=== DATA GURU ===
{json.dumps(TEACHERS, ensure_ascii=False, indent=2)}

=== BUKU PERPUSTAKAAN ===
{json.dumps(BOOKS, ensure_ascii=False, indent=2)}

=== EKSTRAKURIKULER ===
{json.dumps(EXTRACURRICULARS, ensure_ascii=False, indent=2)}

=== JADWAL PELAJARAN ===
{json.dumps(SCHEDULE, ensure_ascii=False, indent=2)}

Instruksi:
- Jawab HANYA berdasarkan data di atas. Jangan mengarang data.
- Untuk pencarian siswa: tampilkan nama, kelas, nomor absen, dan NISN.
- Untuk pencarian guru: tampilkan nama, peran, dan mata pelajaran.
- Untuk buku: tampilkan judul, pengarang, penerbit, dan stok tersedia.
- Jika data tidak ditemukan, katakan dengan sopan bahwa data tidak tersedia.
- Format jawaban dengan rapi menggunakan emoji yang sesuai.
"""

    # Chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Suggestion chips
    suggestions = [
        "Siapa wali kelas X-A?",
        "Daftar siswa kelas XII-IPA",
        "Buku fisika tersedia?",
        "Guru mata pelajaran matematika",
        "Jadwal ekskul basket",
        "Absen 5 kelas XI-IPS siapa?",
    ]

    st.markdown('<div class="chip-container">' +
        ''.join([f'<span class="chip" onclick="void(0)">💡 {s}</span>' for s in suggestions]) +
        '</div>', unsafe_allow_html=True)

    # Quick suggestion buttons (functional)
    cols = st.columns(3)
    for i, s in enumerate(suggestions):
        if cols[i % 3].button(f"💡 {s}", key=f"chip_{i}"):
            st.session_state.pending_message = s

    # Chat display
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.markdown(f'<div class="chat-label">🧑 Anda</div><div class="chat-user">{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-label">🤖 AI Asisten</div><div class="chat-bot">{msg["content"]}</div>', unsafe_allow_html=True)

    st.markdown('<hr class="divider">', unsafe_allow_html=True)

    # Input
    col_input, col_btn = st.columns([5, 1])
    with col_input:
        user_input = st.text_input(
            "Ketik pertanyaan...",
            value=st.session_state.get("pending_message", ""),
            placeholder="Contoh: Siapa guru Kimia? atau Buku apa yang tersedia untuk kelas X?",
            label_visibility="collapsed",
            key="chat_input"
        )
    with col_btn:
        send = st.button("Kirim 🚀", use_container_width=True)

    # Clear pending
    if "pending_message" in st.session_state:
        del st.session_state.pending_message

    # Clear chat
    if st.button("🗑️ Hapus Riwayat Chat"):
        st.session_state.chat_history = []
        st.rerun()

    # Process
    if send and user_input.strip():
        st.session_state.chat_history.append({"role": "user", "content": user_input})

        with st.spinner("AI sedang memproses..."):
            try:
                api_key = os.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY", "")
                if not api_key:
                    raise ValueError("GEMINI_API_KEY belum diset. Tambahkan ke environment variable atau .streamlit/secrets.toml")

                genai.configure(api_key=api_key)
                model = genai.GenerativeModel(
                    model_name="gemini-1.5-flash",
                    system_instruction=school_context
                )

                # Build history for Gemini (exclude last user message, send separately)
                gemini_history = []
                for m in st.session_state.chat_history[:-1]:
                    role = "user" if m["role"] == "user" else "model"
                    gemini_history.append({"role": role, "parts": [m["content"]]})

                chat = model.start_chat(history=gemini_history)
                response = chat.send_message(user_input)
                bot_reply = response.text

            except Exception as e:
                bot_reply = f"⚠️ Terjadi kesalahan: {str(e)}\n\nPastikan **GEMINI_API_KEY** sudah diset dengan benar."

        st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})
        st.rerun()


elif page == "👨‍🎓 Data Siswa":
    st.markdown('<div class="section-header">👨‍🎓 Data Siswa</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 2])
    with col1:
        kelas_filter = st.selectbox("Filter Kelas", ["Semua Kelas"] + list(STUDENTS.keys()))
    with col2:
        search_query = st.text_input("🔍 Cari nama siswa...", placeholder="Ketik nama siswa...")

    # Display
    if search_query:
        results = search_student_by_name(search_query)
        st.markdown(f"**{len(results)} siswa ditemukan untuk '{search_query}'**")
        if results:
            table_html = """<table class="styled-table"><thead><tr>
                <th>No. Absen</th><th>Nama Siswa</th><th>Kelas</th><th>JK</th><th>NISN</th>
            </tr></thead><tbody>"""
            for s in results:
                jk_icon = "👦" if s["jenis_kelamin"] == "L" else "👧"
                table_html += f"<tr><td>{s['absen']}</td><td><b>{s['nama']}</b></td><td><span class='badge'>{s['kelas']}</span></td><td>{jk_icon} {s['jenis_kelamin']}</td><td>{s['nisn']}</td></tr>"
            table_html += "</tbody></table>"
            st.markdown(table_html, unsafe_allow_html=True)
        else:
            st.info("Siswa tidak ditemukan.")
    else:
        kelas_list = list(STUDENTS.keys()) if kelas_filter == "Semua Kelas" else [kelas_filter]
        for kelas in kelas_list:
            st.markdown(f"**📋 Kelas {kelas}** — {len(STUDENTS[kelas])} siswa")
            table_html = """<table class="styled-table"><thead><tr>
                <th>#</th><th>Nama Siswa</th><th>JK</th><th>NISN</th>
            </tr></thead><tbody>"""
            for s in STUDENTS[kelas]:
                jk_icon = "👦" if s["jenis_kelamin"] == "L" else "👧"
                table_html += f"<tr><td>{s['absen']}</td><td>{s['nama']}</td><td>{jk_icon} {s['jenis_kelamin']}</td><td>{s['nisn']}</td></tr>"
            table_html += "</tbody></table>"
            st.markdown(table_html, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)



elif page == "👩‍🏫 Data Guru":
    st.markdown('<div class="section-header">👩‍🏫 Data Guru & Staf</div>', unsafe_allow_html=True)

    search_guru = st.text_input("🔍 Cari guru berdasarkan nama, peran, atau mata pelajaran...")
    teachers_to_show = search_teacher_by_role(search_guru) if search_guru else TEACHERS

    st.markdown(f"**Menampilkan {len(teachers_to_show)} dari {len(TEACHERS)} guru/staf**")
    st.markdown('<div class="card-grid">', unsafe_allow_html=True)
    for t in teachers_to_show:
        peran_icon = "👑" if "Kepala" in t["peran"] else ("📋" if "Wali" in t["peran"] else "📖")
        st.markdown(f"""
        <div class="card">
            <div style='font-size:1.8rem; margin-bottom:6px;'>{peran_icon}</div>
            <div class="card-title">{t['nama']}</div>
            <div class="card-sub">📌 {t['peran']}</div>
            <div class="card-sub">📚 {t['mapel']}</div>
            <div class="card-sub" style='margin-top:4px;'>☎️ {t['hp']}</div>
            <span class="badge">{t['nip']}</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


elif page == "📚 Perpustakaan":
    st.markdown('<div class="section-header">📚 Perpustakaan Sekolah</div>', unsafe_allow_html=True)
    st.markdown(f"**Kepala Perpustakaan:** Bambang Eko, S.Pd. &nbsp;|&nbsp; **Total Koleksi:** {len(BOOKS)} judul")

    col1, col2 = st.columns([2, 1])
    with col1:
        search_buku = st.text_input("🔍 Cari buku berdasarkan judul, pengarang, atau kategori...")
    with col2:
        categories = ["Semua"] + sorted(list(set(b["kategori"] for b in BOOKS)))
        cat_filter = st.selectbox("Kategori", categories)

    books_to_show = BOOKS
    if search_buku:
        books_to_show = search_book(search_buku)
    if cat_filter != "Semua":
        books_to_show = [b for b in books_to_show if b["kategori"] == cat_filter]

    st.markdown(f"**{len(books_to_show)} buku ditemukan**")

    table_html = """<table class="styled-table"><thead><tr>
        <th>Kode</th><th>Judul Buku</th><th>Pengarang</th><th>Penerbit</th><th>Tahun</th><th>Kategori</th><th>Stok</th>
    </tr></thead><tbody>"""
    for b in books_to_show:
        stok_badge = "badge-green" if b["stok"] >= 4 else ("badge-amber" if b["stok"] >= 2 else "badge-red")
        stok_icon = "✅" if b["stok"] >= 4 else ("⚠️" if b["stok"] >= 2 else "❌")
        table_html += f"""<tr>
            <td><code>{b['kode']}</code></td>
            <td><b>{b['judul']}</b></td>
            <td>{b['pengarang']}</td>
            <td>{b['penerbit']}</td>
            <td>{b['tahun']}</td>
            <td><span class='badge'>{b['kategori']}</span></td>
            <td><span class='{stok_badge} badge'>{stok_icon} {b['stok']}</span></td>
        </tr>"""
    table_html += "</tbody></table>"
    st.markdown(table_html, unsafe_allow_html=True)


elif page == "🎯 Ekstrakurikuler":
    st.markdown('<div class="section-header">🎯 Kegiatan Ekstrakurikuler</div>', unsafe_allow_html=True)
    st.markdown(f"SMA Nusantara Bangsa memiliki **{len(EXTRACURRICULARS)} kegiatan ekskul** aktif.")

    st.markdown('<div class="card-grid">', unsafe_allow_html=True)
    icons = {"OSIS":"🏅","Pramuka":"⛺","Basket":"🏀","Futsal":"⚽","KIR (Karya Ilmiah Remaja)":"🔬","Paduan Suara":"🎵","Jurnalistik":"📰","Coding Club":"💻"}
    for e in EXTRACURRICULARS:
        icon = icons.get(e["nama"], "⭐")
        st.markdown(f"""
        <div class="card">
            <div style='font-size:2rem; margin-bottom:6px;'>{icon}</div>
            <div class="card-title">{e['nama']}</div>
            <div class="card-sub">👤 Pembina: {e['pembina']}</div>
            <div class="card-sub">🕐 {e['jadwal']}</div>
            <div class="card-sub">📍 {e['ruang']}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


elif page == "📅 Jadwal Pelajaran":
    st.markdown('<div class="section-header">📅 Jadwal Pelajaran</div>', unsafe_allow_html=True)

    kelas_jadwal = st.selectbox("Pilih Kelas", list(SCHEDULE.keys()))
    jadwal = SCHEDULE[kelas_jadwal]

    hari_icon = {"Senin":"🟦","Selasa":"🟩","Rabu":"🟨","Kamis":"🟧","Jumat":"🟥"}
    cols = st.columns(len(jadwal))
    for i, (hari, mapel_list) in enumerate(jadwal.items()):
        with cols[i]:
            st.markdown(f"""
            <div class="card" style='text-align:center;'>
                <div style='font-size:1.5rem;'>{hari_icon.get(hari,'📅')}</div>
                <div class="card-title">{hari}</div>
            """, unsafe_allow_html=True)
            for j, m in enumerate(mapel_list, 1):
                if m == "Istirahat":
                    st.markdown(f"<div style='background:#fef9c3;border-radius:6px;padding:3px 6px;font-size:0.78rem;color:#854d0e;margin:2px 0;text-align:center;'>☕ Istirahat</div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div style='background:#e0f2fe;border-radius:6px;padding:3px 6px;font-size:0.78rem;color:#0369a1;margin:2px 0;text-align:center;'>📖 {m}</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)


elif page == "🏫 Profil Sekolah":
    st.markdown('<div class="section-header">🏫 Profil Sekolah</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="card">
            <div class="card-title" style='font-size:1.1rem;'>📋 Informasi Umum</div>
            <br>
            <div class="card-sub">🏫 <b>Nama:</b> {SCHOOL_INFO['nama']}</div>
            <div class="card-sub">📍 <b>Alamat:</b> {SCHOOL_INFO['alamat']}</div>
            <div class="card-sub">👤 <b>Kepala Sekolah:</b> {SCHOOL_INFO['kepala_sekolah']}</div>
            <div class="card-sub">📞 <b>Telepon:</b> {SCHOOL_INFO['telepon']}</div>
            <div class="card-sub">✉️ <b>Email:</b> {SCHOOL_INFO['email']}</div>
            <div class="card-sub">🌐 <b>Website:</b> {SCHOOL_INFO['website']}</div>
            <div class="card-sub">⭐ <b>Akreditasi:</b> {SCHOOL_INFO['akreditasi']}</div>
            <div class="card-sub">📅 <b>Tahun Berdiri:</b> {SCHOOL_INFO['tahun_berdiri']}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="card">
            <div class="card-title" style='font-size:1.1rem;'>🌟 Visi</div>
            <div class="card-sub" style='font-style:italic; color:#0369a1; margin-top:6px;'>"{SCHOOL_INFO['visi']}"</div>
            <br>
            <div class="card-title" style='font-size:1.1rem;'>🎯 Misi</div>
        """ + "".join([f"<div class='card-sub' style='margin-top:4px;'>✅ {m}</div>" for m in SCHOOL_INFO['misi']]) + "</div>",
        unsafe_allow_html=True)

    # Stats
    st.markdown('<br><div class="card-grid">', unsafe_allow_html=True)
    total_siswa = sum(len(v) for v in STUDENTS.values())
    stats = [
        ("👨‍🎓", "Total Siswa", total_siswa, "dari 6 kelas"),
        ("👩‍🏫", "Tenaga Pengajar", len(TEACHERS), "guru & staf"),
        ("📚", "Koleksi Buku", len(BOOKS), "judul tersedia"),
        ("🎯", "Ekstrakurikuler", len(EXTRACURRICULARS), "kegiatan aktif"),
    ]
    for icon, label, value, sub in stats:
        st.markdown(f"""
        <div class="card" style='text-align:center;'>
            <div style='font-size:2rem;'>{icon}</div>
            <div style='font-size:1.8rem; font-weight:800; color:#0ea5e9;'>{value}</div>
            <div class='card-title'>{label}</div>
            <div class='card-sub'>{sub}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
