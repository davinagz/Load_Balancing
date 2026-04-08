import time

beban_tugas = [11, 23, 35, 47, 52, 64, 78, 83]
jumlah_processor = 2

print("=== STATIC UNEVEN DISTRIBUTION ===")

# 1. STATIC (CYCLIC)
processor = [[] for _ in range(jumlah_processor)]

for i in range(len(beban_tugas)):
    processor[i % jumlah_processor].append(beban_tugas[i])

total_load = [sum(p) for p in processor]

print("\nUNEVEN DISTRIBUTION:")
for i in range(jumlah_processor):
    print(f"Processor {i+1}: {processor[i]} | Total Load: {total_load[i]}")

# 2. IDEAL CONDITION
total_semua = sum(beban_tugas)
ideal_load = total_semua / jumlah_processor

print(f"\nIdeal Load per Processor: {ideal_load}")

# 3. IDEAL DISTRIBUTION
ideal_processor = [[] for _ in range(jumlah_processor)]

sorted_tasks = sorted(beban_tugas)
idx = 0
for task in sorted_tasks:
    ideal_processor[idx].append(task)
    idx = (idx + 1) % jumlah_processor

ideal_total = [sum(p) for p in ideal_processor]

print("\nIDEAL DISTRIBUTION:")
for i in range(jumlah_processor):
    print(f"Processor {i+1}: {ideal_processor[i]} | Total Load: {ideal_total[i]}")

# 4. ANALISIS
print("\n=== ANALISIS ===")

for i in range(jumlah_processor):
    selisih = abs(total_load[i] - ideal_load)
    print(f"Processor {i+1} selisih terhadap ideal: {selisih}")

if all(abs(load - ideal_load) <= 1 for load in total_load):
    print("\nIdeal distribution tercapai pada pembagian awal.")
else:
    print("\nIdeal distribution TIDAK tercapai pada static distribution.")
    print("Ideal tercapai pada kondisi IDEAL DISTRIBUTION di atas.")

# 5. SIMULASI EKSEKUSI
print("\n=== SIMULASI EKSEKUSI ===")

start_time = time.time()

max_len = max(len(p) for p in processor)

for i in range(max_len):
    for j in range(jumlah_processor):
        if i < len(processor[j]):
            print(f"Processor {j+1} menjalankan task {processor[j][i]}")
            time.sleep(0.2)

end_time = time.time()

# 6. EXECUTION TIME
print(f"\nTotal Execution Time: {round(end_time - start_time, 2)} seconds")