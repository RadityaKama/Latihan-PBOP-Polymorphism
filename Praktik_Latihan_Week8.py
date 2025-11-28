class Employee:
    def __init__(self, name, position, gaji_pokok):
        self.name = name
        self.position = position
        self.gaji_pokok = gaji_pokok

    def bonus(self):
        return self.gaji_pokok * 0.05

    def display_info(self):
        print(f"Nama: {self.name}")
        print(f"Jabatan: {self.position}")
        print(f"Gaji Pokok: Rp{int(self.gaji_pokok):}")
        print(f"Bonus: Rp{int(self.bonus()):}")

class Programmer(Employee):
    def __init__(self, name, gaji_pokok, jumlah_projek):
        super().__init__(name, "Programmer", gaji_pokok)
        self.jumlah_projek_selesai = jumlah_projek

    def bonus(self):
        return (0.10 * self.gaji_pokok) + (self.jumlah_projek_selesai * 50000)

class Designer(Employee):
    def __init__(self, name, gaji_pokok, jumlah_desain):
        super().__init__(name, "Designer", gaji_pokok)
        self.jumlah_desain_selesai = jumlah_desain

    def bonus(self):
        return (0.08 * self.gaji_pokok) + (self.jumlah_desain_selesai * 30000)

class Intern(Employee):
    def __init__(self, name, gaji_pokok, jumlah_tugas):
        super().__init__(name, "Intern", gaji_pokok)
        self.jumlah_tugas_selesai = jumlah_tugas

    def bonus(self):
        return (0.02 * self.gaji_pokok) + (self.jumlah_tugas_selesai * 10000)

gaji = [
    Employee("Rudi", "Employee", 5000000),
    Programmer("Radit", 8000000, 5),
    Designer("Rahul", 7000000, 10),
    Intern("Rusman", 2000000, 20)
]

for g in gaji:
    g.display_info()