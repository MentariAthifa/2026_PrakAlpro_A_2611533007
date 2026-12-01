absen = input("Masukkan angka: ").split()
kumpul = input("Masukkan angka: ").split()
unique_absen = set(absen)
unique_kumpul = set(kumpul)

submitted = len(unique_absen & unique_kumpul)
not_submitted = len(unique_absen - unique_kumpul)

print("Submitted: ", submitted, "students")
print("Not submitted: ", not_submitted, "students")

for number in absen:
    if number not in unique_kumpul:
        print(number)