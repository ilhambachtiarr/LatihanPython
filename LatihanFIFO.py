from collections import deque

queue = deque()

queue.append("Pasien A")
queue.append("Pasien B")
queue.append("Pasien C")

print("Antrian saat ini:", list(queue))

keluar = queue.popleft()
print("Yang Dilayani", keluar)
print("Antrian setelah pelatihan", list(queue))
