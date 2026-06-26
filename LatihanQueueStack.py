#Contoh kombinasi Queue dan Stack menggunakan deque dari modul collections

from collections import deque

#Mengawali antrian kosong
queue = deque()

#Menambahkan elemen ke antrian (enqueue)
queue.append("Pasien A")
queue.append("Pasien B")
queue.append("Pasien C")

#Menampilkan isi antrian
print("Isi antrian", list(queue))

#Mengeluarkan elemen dari depan antrian
yang_dilayani = queue.popleft()
print("Yang Dilayani:", yang_dilayani)
print("Antrian tersisa", list (queue))