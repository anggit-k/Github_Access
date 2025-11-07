hari_1 = {"keju", "tepung", "garam", "gula", "coklat"}
hari_2 = {"garam", "gula", "coklat", "kecap"}

print(hari_1.union(hari_2))

hari_2.add("keju")
print(hari_2)

print(hari_1.intersection(hari_2))

print(hari_1.difference(hari_2))

hari_1.remove("garam")
print(hari_1)

print(hari_2.difference(hari_1))

print(hari_1.symmetric_difference(hari_2))

print(hari_1)

print(hari_2)