from random import sample

pool = ('1','2','3','4','5','6','7','8','9','10','a','b','c','d','e')

while True:
    my_ticket = input('Masukan tiket kamu (4 karakter, tanpa duplikat): ').split()
    if len(my_ticket) != 4:
        print("Harus 4 item!")
        continue

    if any(x not in pool for x in my_ticket):
        print("Karakter tidak valid!")
        continue

    if len(set(my_ticket)) != 4:
        print("Tidak boleh duplikat!")
        continue

    break

my_word = '10abc'.join(my_ticket)
print("Tiket kamu:", my_word)

tries = 0
lottery_word = ''

while lottery_word != my_word:
    lottery = sample(pool, 4)
    lottery_word = ''.join(lottery)
    tries += 1

print("Undian menang:", lottery_word)
print("Jumlah undian:", tries)