import heapq

antrian = []

heapq.heappush(antrian, (2, "Pasien B - luka ringan"))
heapq.heappush(antrian, (1, "Pasien A - gawat darurat"))
heapq.heappush(antrian, (3, "Pasien C - gawat darurat"))

print("Antrian Saat ini:")
print(antrian)

yang_dilayani = heapq.heappop(antrian)

print("\nPasien yang dilayani:")
print(yang_dilayani)

print("\nSisa antrian:")
print(antrian)