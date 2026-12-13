# Proyek UAS Pembelajaran Mesin, Preferensi Belajar dan Prediksi IPK

Repository ini berisi aplikasi Streamlit proyek UAS Pembelajaran Mesin tentang survei preferensi belajar mahasiswa. Framework yang dipilih kelompok adalah Felder-Silverman untuk kedua proyek, sehingga 32 item yang sama dipakai sebagai fitur pada klasifikasi dan regresi.

## Isi repository

- `app.py` adalah aplikasi Streamlit dengan dua tab, yaitu tab Klasifikasi dan tab Regresi. Input 32 pernyataan Felder-Silverman diisi satu kali pada panel kiri dan dipakai bersama oleh kedua tab. Kedua tab memuat model tersimpan dan tidak menampilkan hasil yang ditulis manual.
- `Model_klasifikasi.joblib` adalah model klasifikasi terpilih beserta pipelinenya. Targetnya kategori Active, Reflective, atau Setara pada sumbu Active dan Reflective. Model yang dibandingkan pada notebook adalah Support Vector Machine dan Random Forest Classifier.
- `Model_regresi.joblib` adalah model regresi terpilih beserta pipelinenya, yaitu Random Forest Regressor. Targetnya IPK numerik dan model pembandingnya adalah Linear Regression.
- `requirements.txt` adalah daftar library yang dibutuhkan aplikasi.

Notebook, dataset modeling, laporan, dan daftar anggota kelompok dikumpulkan terpisah pada paket pengumpulan tugas. File Excel sumber tidak diunggah ke repository ini karena berisi respons survei mentah yang tidak boleh dipublikasikan.

## Hasil utama Proyek B

Data awal berjumlah 194 baris. Dua baris kosong total dibuang dan 19 baris tanpa IPK yang sah dikeluarkan tanpa imputasi target, sehingga dataset modeling regresi berisi 173 baris. Pembagian data adalah 80 persen training dan 20 persen testing dengan random_state 42.

Random Forest Regressor terpilih lewat cross-validation pada data training dengan MAE 0,346, mengalahkan Linear Regression dengan MAE 0,418. Pada data testing Random Forest Regressor memperoleh MAE 0,364 dan RMSE 0,444 dengan R2 sebesar minus 0,013. Hasil ini menunjukkan bahwa jawaban survei Felder-Silverman pada data ini tidak cukup kuat untuk memprediksi IPK, dan kesimpulan itu dibahas secara terbuka pada notebook dan laporan.

## Cara menjalankan aplikasi secara lokal

1. Pastikan Python 3.12 terpasang.
2. Pasang library dengan perintah `pip install -r requirements.txt`.
3. Jalankan aplikasi dengan perintah `streamlit run app.py`.
4. Buka alamat lokal yang ditampilkan Streamlit pada browser.

## Cara deploy

Repository ini dapat dihubungkan ke Streamlit Community Cloud dengan memilih file `app.py` sebagai file utama. Kedua file model dengan ekstensi joblib wajib ikut diunggah karena aplikasi memuat model dari file tersebut.

## Catatan penggunaan

Prediksi IPK pada aplikasi bukan IPK resmi dan bukan jaminan akademik. Prediksi kategori gaya belajar adalah hasil model yang meniru aturan skoring tugas dan bukan vonis gaya belajar seseorang. Aplikasi tidak meminta identitas langsung responden.
