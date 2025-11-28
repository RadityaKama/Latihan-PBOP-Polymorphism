class Hewan:
    def suara(self):
        print("Ini suara hewan.")

class Anjing(Hewan):
    def suara(self):
        print("Guk guk!")

class Kucing(Hewan):
    def suara(self):
        print("Rawrrr!")

class Sapi(Hewan):
    def suara(self):
        print("Moo moo!")

for hewan in [Anjing(), Kucing(), Sapi()]:
     hewan.suara()

def buat_suara(hewan):
    hewan.suara()

buat_suara(Anjing())
buat_suara(Kucing())
buat_suara(Sapi())    

class Math:
    def tambah(self, *args):
        total = 0
        for i in args:
            total += i
        return total
    
m = Math()
print(m.tambah(1,2,3,4,5))
print(m.tambah(10,20,30))
print(m.tambah(7,14,21,28,35,42))

class Kendaraan:
    def suara(self):
        print("Ini suara kendaraan.")
class Motor(Kendaraan):
    def suara(self):
        print("Brum brum!")
class Mobil(Kendaraan):
    def suara(self):
        print("Broom broom!")

suara = [Motor(), Mobil()]
for k in suara:
    k.suara()

def jalan(kendaraan):
    kendaraan.suara()

jalan(Motor())
jalan(Mobil())    