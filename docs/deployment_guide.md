# Panduan Deployment

Panduan ini akan memandu Anda melalui proses penyiapan dan menjalankan sistem di lingkungan lokal menggunakan Docker dan Docker Compose.

## Prasyarat

Pastikan perangkat lunak berikut terinstal di mesin Anda:
-   [Docker](https://www.docker.com/get-started)
-   [Docker Compose](https://docs.docker.com/compose/install/) (biasanya sudah termasuk dalam Docker Desktop)

## Langkah 1: Kloning Repositori

```bash
git clone [https://github.com/your-username/distributed-sync-system.git](https://github.com/your-username/distributed-sync-system.git)
cd distributed-sync-system
```

## Langkah 2: Konfigurasi Lingkungan

Sistem ini dikonfigurasi menggunakan variabel lingkungan.

1.  Salin file contoh `.env.example` menjadi `.env`:
    ```bash
    cp .env.example .env
    ```

2.  Buka file `.env` dan sesuaikan nilainya jika perlu. Konfigurasi default sudah diatur untuk menjalankan 3 node secara lokal.
    ```
    # .env
    LOG_LEVEL=INFO
    NODE_LIST=node1:8001,node2:8002,node3:8003
    REDIS_HOST=redis
    REDIS_PORT=6379
    ```

## Langkah 3: Bangun dan Jalankan Sistem

Gunakan Docker Compose untuk membangun image dan memulai semua layanan (3 node aplikasi + 1 node Redis).

```bash
# -f menunjuk ke file compose, --build memaksa rebuild image jika ada perubahan
docker-compose -f docker/docker-compose.yml up --build -d

# Argumen -d (detached) menjalankan kontainer di background.
```

## Langkah 4: Verifikasi Sistem

Setelah semua kontainer berjalan, Anda dapat memverifikasi bahwa sistem berfungsi dengan baik.

1.  **Cek Log Kontainer**:
    Anda dapat melihat output log dari semua layanan untuk memastikan tidak ada error saat startup.
    ```bash
    docker-compose -f docker/docker-compose.yml logs -f
    ```
    Atau untuk satu node spesifik:
    ```bash
    docker-compose -f docker/docker-compose.yml logs -f node1
    ```
    Anda akan melihat log pemilihan leader Raft di awal.

2.  **Kirim Permintaan API**:
    Gunakan `curl` atau alat API lainnya untuk berinteraksi dengan sistem. Contoh: meminta lock.
    ```bash
    curl -X POST http://localhost:8001/api/lock/acquire \
    -H "Content-Type: application/json" \
    -d '{
        "resource": "resource-1",
        "client_id": "client-A"
    }'
    ```

## Langkah 5: Menghentikan Sistem

Untuk menghentikan semua kontainer, jalankan perintah berikut:
```bash
docker-compose -f docker/docker-compose.yml down
```
Untuk menghapus volume data (seperti data Redis), tambahkan flag `-v`:
```bash
docker-compose -f docker/docker-compose.yml down -v
```

## Troubleshooting

-   **Error "Connection Refused"**: Pastikan semua kontainer sudah `running` dengan `docker-compose ps`. Mungkin salah satu kontainer gagal start. Cek log-nya untuk detail.
-   **Perubahan Kode Tidak Terlihat**: Jika Anda memodifikasi kode saat kontainer berjalan, Docker Compose dengan konfigurasi `volumes` akan me-reload beberapa aplikasi Python secara otomatis (tergantung framework). Jika tidak, restart layanan spesifik: `docker-compose restart node1`.