# Arsitektur Sistem Sinkronisasi Terdistribusi

## 1. Pendahuluan

Dokumen ini menjelaskan arsitektur tingkat tinggi dari Sistem Sinkronisasi Terdistribusi. Tujuan dari sistem ini adalah untuk menyediakan tiga layanan inti dalam lingkungan terdistribusi: Distributed Lock Manager, Distributed Queue System, dan Distributed Cache Coherence. Sistem ini dirancang untuk menjadi tangguh terhadap kegagalan (fault-tolerant) dan dapat diskalakan (scalable).

## 2. Diagram Arsitektur Umum

Sistem ini terdiri dari beberapa node identik yang dapat menjalankan satu atau lebih peran (Lock Manager, Queue Node, Cache Node). Semua node berkomunikasi satu sama lain dan menggunakan Redis sebagai *shared state store* untuk komponen tertentu seperti sistem antrian.



**Alur Interaksi:**
1.  **Klien**: Berinteraksi dengan node manapun melalui API publik (REST API).
2.  **Node**: Setiap node menjalankan server HTTP. Permintaan dari klien akan diproses atau diteruskan (forwarded) ke node yang bertanggung jawab.
3.  **Komunikasi Antar-Node**: Node berkomunikasi secara internal untuk proses konsensus (Raft), replikasi, dan deteksi kegagalan.
4.  **Redis**: Digunakan sebagai backend persisten untuk sistem antrian, memastikan tidak ada pesan yang hilang saat node gagal.

---

## 3. Komponen Inti

### 3.1. Distributed Lock Manager

-   **Tujuan**: Menyediakan mekanisme *mutual exclusion* untuk sumber daya bersama di seluruh klaster.
-   **Algoritma**: Menggunakan **Raft Consensus Algorithm** untuk memastikan semua node setuju pada state lock yang sama.
-   **Proses**:
    1.  Permintaan `acquire` atau `release` dari klien diterima oleh node mana pun.
    2.  Jika node tersebut bukan Leader Raft, permintaan akan diteruskan ke Leader.
    3.  Leader menambahkan perintah ke log-nya dan mereplikasikannya ke mayoritas Follower.
    4.  Setelah perintah di-*commit*, Leader menerapkan perubahan ke *state machine* lock-nya dan merespons klien.
-   **Ketahanan Kegagalan**: Jika Leader gagal, pemilihan baru akan dipicu secara otomatis untuk memilih Leader baru dari Follower yang memiliki log paling *up-to-date*.



### 3.2. Distributed Queue System

-   **Tujuan**: Menyediakan sistem antrian pesan yang terdistribusi dan tahan banting.
-   **Algoritma**: Menggunakan **Consistent Hashing** untuk memetakan pesan ke node yang bertanggung jawab menyimpannya.
-   **Proses**:
    1.  Seorang *Producer* mengirim pesan dengan *routing key*.
    2.  Node yang menerima permintaan menggunakan *consistent hashing ring* untuk menentukan node mana yang bertanggung jawab atas *key* tersebut.
    3.  Pesan disimpan di antrian Redis yang dikelola oleh node yang bertanggung jawab.
    4.  Seorang *Consumer* dapat mengambil pesan dari antrian yang relevan.
-   **Ketahanan Kegagalan**: Jika sebuah node gagal, *consistent hashing ring* akan secara otomatis memetakan ulang *key* ke node berikutnya yang aktif, meminimalkan disrupsi.



### 3.3. Distributed Cache Coherence

-   **Tujuan**: Menjaga konsistensi data di antara beberapa cache node lokal.
-   **Protokol**: Mengimplementasikan protokol **MESI (Modified, Exclusive, Shared, Invalid)**.
-   **Proses**:
    1.  Setiap node memiliki cache lokal.
    2.  Node "mengintip" (snoop) bus komunikasi (disimulasikan dengan Redis Pub/Sub) untuk semua operasi baca/tulis.
    3.  Ketika sebuah node menulis ke data yang berada dalam state `Shared`, ia akan menyiarkan pesan `Invalidate` ke semua node lain.
    4.  Node lain yang menerima pesan `Invalidate` akan menandai salinan cache lokal mereka sebagai `Invalid`. Ini memaksa mereka untuk mengambil data segar pada pembacaan berikutnya.

---

## 4. Pilihan Teknologi

-   **Python (asyncio)**: Dipilih karena ekosistemnya yang matang untuk operasi I/O non-blocking, ideal untuk menangani banyak koneksi jaringan secara bersamaan.
-   **AIOHTTP**: Digunakan sebagai server dan klien HTTP asinkron karena ringan dan performanya tinggi.
-   **Redis**: Digunakan karena kecepatannya sebagai *in-memory data store*, dan fitur Pub/Sub-nya berguna untuk simulasi bus komunikasi cache.
-   **Docker & Docker Compose**: Untuk standarisasi lingkungan deployment, simplifikasi orkestrasi, dan skalabilitas.