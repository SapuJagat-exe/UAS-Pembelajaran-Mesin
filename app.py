import os

import joblib
import pandas as pd
import streamlit as st

# Aplikasi Streamlit UAS Pembelajaran Mesin
# Framework Felder-Silverman untuk kedua proyek
# Tab Klasifikasi memuat Model_klasifikasi.joblib
# Tab Regresi memuat Model_regresi.joblib
# Kedua model menerima 32 item Felder-Silverman yang sama dengan nilai
# Likert 1 sampai 5, tetapi nama kolomnya berbeda mengikuti notebook
# masing-masing. Model klasifikasi dilatih dengan kolom fs_x_01 sampai
# fs_x_32, sedangkan model regresi dilatih dengan kolom X1 sampai X32.
# Nilai jawaban yang sama dipetakan ke dua nama kolom itu di bawah.

NAMA_FITUR_REGRESI = [f'X{i}' for i in range(1, 33)]
NAMA_FITUR_KLASIFIKASI = [f'fs_x_{i:02d}' for i in range(1, 33)]

DIMENSI = [
    ('Active', 0),
    ('Reflective', 4),
    ('Sensing', 8),
    ('Intuitive', 12),
    ('Visual', 16),
    ('Verbal', 20),
    ('Sequential', 24),
    ('Global', 28),
]

PERTANYAAN = [
    'Saya memahami materi lebih cepat ketika dapat mendiskusikannya atau mengerjakan sesuatu secara aktif.',
    'Belajar bersama atau memecahkan masalah secara kolaboratif membantu saya memahami konsep.',
    'Saya suka mencoba segera setelah mendapatkan penjelasan baru.',
    'Saya sering memperoleh pemahaman ketika menjelaskan ide kepada orang lain.',
    'Saya lebih suka memikirkan materi secara mendalam sebelum membicarakan atau menerapkannya.',
    'Saya membutuhkan waktu sendiri untuk memahami konsep baru.',
    'Saya cenderung mengamati dan menganalisis sebelum ikut mencoba.',
    'Saya lebih nyaman menyusun pemahaman secara internal sebelum berdiskusi.',
    'Saya lebih menyukai fakta, data, contoh nyata, dan prosedur yang jelas.',
    'Saya merasa terbantu ketika tugas memiliki langkah dan kriteria yang konkret.',
    'Saya cenderung memperhatikan detail dan kondisi praktis dari suatu masalah.',
    'Saya menyukai materi yang menunjukkan hubungan langsung dengan aplikasi nyata.',
    'Saya tertarik pada kemungkinan, pola, konsep baru, atau pendekatan yang belum biasa.',
    'Saya menikmati pertanyaan yang menuntut interpretasi dan pemikiran abstrak.',
    'Saya senang menemukan hubungan konseptual yang tidak langsung terlihat.',
    'Saya cukup nyaman dengan gagasan teoritis meskipun belum ada contoh praktisnya.',
    'Diagram, grafik, peta konsep, dan representasi visual membantu saya memahami materi.',
    'Saya lebih cepat mengingat informasi ketika ditampilkan secara visual.',
    'Saya suka melihat hubungan antarkonsep melalui gambar atau skema.',
    'Saya merasa visualisasi membantu mengurangi kerumitan suatu topik.',
    'Penjelasan verbal atau teks tertulis membantu saya memahami materi dengan baik.',
    'Saya suka membaca uraian atau mendengarkan penjelasan rinci tentang suatu konsep.',
    'Saya dapat membangun pemahaman dari penjelasan kata-kata tanpa selalu membutuhkan gambar.',
    'Saya sering mengandalkan catatan tertulis atau penjelasan lisan ketika belajar.',
    'Saya lebih nyaman belajar ketika materi disusun langkah demi langkah secara berurutan.',
    'Saya biasanya memahami bagian-bagian kecil terlebih dahulu sebelum melihat keseluruhan.',
    'Saya merasa progres belajar lebih mudah diikuti bila urutannya jelas.',
    'Saya suka menyelesaikan satu tahap sebelum beralih ke tahap berikutnya.',
    'Kadang saya baru memahami suatu topik ketika tiba-tiba melihat gambaran besarnya.',
    'Saya dapat melompat antarbagian materi dan kemudian menghubungkannya menjadi satu pemahaman.',
    'Saya sering memerlukan gambaran keseluruhan sebelum detail-detailnya terasa bermakna.',
    'Saya nyaman memahami materi melalui hubungan luas antar topik, meskipun urutannya tidak selalu linear.',
]

PENJELASAN_KATEGORI = {
    'Active': 'Skor Active lebih tinggi dari skor Reflective. Kecenderungan belajar dengan cara mencoba, berdiskusi, dan terlibat langsung dalam aktivitas.',
    'Reflective': 'Skor Reflective lebih tinggi dari skor Active. Kecenderungan belajar dengan cara mengamati, memikirkan, dan menyusun pemahaman secara internal terlebih dahulu.',
    'Setara': 'Skor Active dan skor Reflective sama besar. Tidak ada kecenderungan yang lebih menonjol pada sumbu Active dan Reflective.',
}


@st.cache_resource
def muat_model(nama_file):
    if not os.path.exists(nama_file):
        return None
    return joblib.load(nama_file)


st.set_page_config(page_title='Prediksi Preferensi Belajar dan IPK', layout='wide')
st.title('Prediksi Preferensi Belajar dan IPK')
st.write('Framework yang digunakan adalah Felder-Silverman. Isi 32 pernyataan pada panel di sebelah kiri dengan skala 1 sampai 5, lalu buka tab Klasifikasi atau tab Regresi dan tekan tombol prediksinya. Aplikasi ini tidak meminta nama, NPM, email, atau identitas lain.')

with st.sidebar:
    st.header('Jawaban Survei Felder-Silverman')
    st.write('Skala jawaban adalah 1 untuk sangat tidak sesuai sampai 5 untuk sangat sesuai.')
    jawaban = []
    for nama_dimensi, awal in DIMENSI:
        with st.expander(nama_dimensi, expanded=(nama_dimensi == 'Active')):
            for j in range(4):
                nomor = awal + j + 1
                nilai = st.radio(
                    f'{nomor}. {PERTANYAAN[awal + j]}',
                    options=[1, 2, 3, 4, 5],
                    index=None,
                    horizontal=True,
                    key=f'fs_{nomor}',
                )
                jawaban.append(nilai)

jawaban_kosong = [i + 1 for i, nilai in enumerate(jawaban) if nilai is None]
input_klasifikasi = pd.DataFrame(
    [[float(nilai) if nilai is not None else None for nilai in jawaban]],
    columns=NAMA_FITUR_KLASIFIKASI,
)
input_regresi = pd.DataFrame([jawaban], columns=NAMA_FITUR_REGRESI)

tab_klasifikasi, tab_regresi = st.tabs(['Klasifikasi', 'Regresi'])

with tab_klasifikasi:
    st.subheader('Klasifikasi Preferensi Belajar, Felder-Silverman')
    st.write('Target klasifikasi adalah kategori pada sumbu Active dan Reflective, yaitu Active, Reflective, atau Setara. Prediksi berasal dari model tersimpan pada file Model_klasifikasi.joblib, bukan dari aturan yang ditulis langsung di aplikasi.')
    model_klasifikasi = muat_model('Model_klasifikasi.joblib')
    if model_klasifikasi is None:
        st.warning('File Model_klasifikasi.joblib belum ada pada folder aplikasi ini. Tab ini akan langsung bekerja begitu file model klasifikasi diletakkan satu folder dengan app.py.')
    elif st.button('Prediksi Kategori'):
        if jawaban_kosong:
            nomor = ', '.join(str(n) for n in jawaban_kosong)
            st.warning(f'Masih ada {len(jawaban_kosong)} pernyataan yang belum dijawab: nomor {nomor}.')
        else:
            hasil = str(model_klasifikasi.predict(input_klasifikasi)[0])
            st.success(f'Kategori prediksi adalah {hasil}')
            st.write(PENJELASAN_KATEGORI.get(hasil, ''))
            with st.expander('Rincian skor (untuk pemeriksaan, bukan sumber prediksi)'):
                skor_active = sum(jawaban[0:4])
                skor_reflective = sum(jawaban[4:8])
                st.write(f'Skor Active (item 1-4): {skor_active}')
                st.write(f'Skor Reflective (item 5-8): {skor_reflective}')
                st.write(f'Selisih: {skor_active - skor_reflective:+d}')
                st.caption('Label di atas berasal dari model tersimpan pada Model_klasifikasi.joblib. Rincian skor ini hanya untuk membandingkan prediksi model dengan aturan skoring di panduan.')
            st.caption('Kategori ini adalah hasil model yang meniru aturan skoring tugas pada framework Felder-Silverman. Kategori ini bukan vonis gaya belajar seseorang.')

with tab_regresi:
    st.subheader('Regresi Prediksi IPK, Felder-Silverman')
    st.write('Target regresi adalah IPK numerik pada skala 0 sampai 4. Prediksi berasal dari model tersimpan pada file Model_regresi.joblib, yaitu Random Forest Regressor yang dipilih lewat cross-validation pada data training di Notebook B.')
    model_regresi = muat_model('Model_regresi.joblib')
    if model_regresi is None:
        st.warning('File Model_regresi.joblib belum ada pada folder aplikasi ini. Tab ini akan langsung bekerja begitu file model regresi diletakkan satu folder dengan app.py.')
    elif st.button('Prediksi IPK'):
        if jawaban_kosong:
            nomor = ', '.join(str(n) for n in jawaban_kosong)
            st.warning(f'Masih ada {len(jawaban_kosong)} pernyataan yang belum dijawab: nomor {nomor}.')
            st.stop()
        prediksi_ipk = float(model_regresi.predict(input_regresi)[0])
        st.metric('Prediksi IPK', f'{prediksi_ipk:.2f}')
        if prediksi_ipk < 0 or prediksi_ipk > 4:
            st.warning('Prediksi berada di luar rentang IPK yang sah, yaitu 0 sampai 4. Nilai ini menunjukkan keterbatasan model dan tidak boleh dibaca sebagai IPK yang masuk akal.')
        st.caption('Prediksi ini bukan IPK resmi dan bukan jaminan akademik. Pada pengujian di Notebook B model ini mempunyai MAE sekitar 0,36 poin IPK, sehingga hasil prediksi hanya layak dibaca sebagai perkiraan kasar dari jawaban survei.')
