
n = int(input("Masukkan angka: "))
total = {}

for i in range(n):
    data = input().split()
    name = data[0]
    nominal = int(data[1])

    if name in total:
        total[name] += nominal
    else:
        total[name] = nominal

total_cash = 0
top_name = ""
top_total = 0

for name, nominal in total.items():
    print(f"{name}: {nominal}")
    total_cash += nominal

    if nominal > top_total:
        top_total = nominal
        top_name = name

print(f"Total cash: {total_cash}")
print(f"Top contributor: {top_name} ({top_total})")