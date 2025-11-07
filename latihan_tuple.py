day_1 = ("Andi", "Lukman", "Soleh", "Putri") 
day_2 = ("Soleh", "Putri", "Andi")
gabung = day_1 + day_2

#a
print(day_1)

#b
print(day_2)

#c
print(day_1[2])

#d
print(day_1 + day_2)

#e
print(gabung.count("Putri"))

#f
member = "Lukman" in day_2
print(member)

#g
member_2 = "Andi" in gabung
print(member_2)

#h
for x in gabung:
    print(x)