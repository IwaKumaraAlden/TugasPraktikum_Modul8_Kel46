"""Antrean Cuci Kendaraan - Kelompok46_Shift7"""
import tkinter as tk
from tkinter import messagebox

WATERMARK = "Kelompok46_Shift7"          # Modul 1: variabel
JENIS_KENDARAAN = ["Motor", "Mobil"]     # Modul 1: array (list)


class Kendaraan:                         # Modul 5: class dan constructor
    def __init__(self, plat, tarif):
        self.__plat = plat               # Modul 6: encapsulation
        self.__tarif = tarif

    def get_plat(self):
        return self.__plat

    def get_tarif(self):
        return self.__tarif

    def info(self):
        return f"{self.get_plat()} - Rp{self.get_tarif()}"


class Motor(Kendaraan):                  # Modul 5: inheritance
    def __init__(self, plat):
        super().__init__(plat, 15000)

    def info(self):                      # Modul 6: polymorphism
        return "Motor " + super().info()


class Mobil(Kendaraan):
    def __init__(self, plat):
        super().__init__(plat, 40000)

    def info(self):
        return "Mobil " + super().info()


antrean = []    # Modul 7: queue (yang datang pertama dilayani pertama)
riwayat = []    # Modul 7: stack (yang selesai terakhir ada di atas)


def tampilkan():                         # Modul 4: function
    list_antrean.delete(0, tk.END)
    for kendaraan in antrean:            # Modul 3: perulangan
        list_antrean.insert(tk.END, kendaraan.info())

    list_riwayat.delete(0, tk.END)
    total = 0
    for kendaraan in reversed(riwayat):
        list_riwayat.insert(tk.END, kendaraan.info())
        total += kendaraan.get_tarif()
    label_total.config(text=f"Total pendapatan: Rp{total}")


def tambah():
    plat = entry_plat.get().strip().upper()
    if plat == "":                       # Modul 2: pengkondisian
        messagebox.showerror("Error", "Plat nomor wajib diisi!")
        return
    for kendaraan in antrean:
        if kendaraan.get_plat() == plat:
            messagebox.showerror("Error", "Kendaraan sudah ada di antrean!")
            return

    if var_jenis.get() == "Motor":
        antrean.append(Motor(plat))      # enqueue
    else:
        antrean.append(Mobil(plat))
    entry_plat.delete(0, tk.END)
    tampilkan()


def selesai():
    if len(antrean) == 0:
        messagebox.showinfo("Info", "Antrean kosong.")
        return
    riwayat.append(antrean.pop(0))       # dequeue, lalu push
    tampilkan()


def batalkan():
    if len(riwayat) == 0:
        messagebox.showinfo("Info", "Riwayat kosong.")
        return
    antrean.insert(0, riwayat.pop())     # pop, kembali ke antrean terdepan
    tampilkan()


# Tampilan GUI
root = tk.Tk()
root.title(f"Cuci Kendaraan - {WATERMARK}")
root.resizable(False, False)

tk.Label(root, text="ANTREAN CUCI KENDARAAN", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Plat Nomor:").pack()
entry_plat = tk.Entry(root, width=25)
entry_plat.pack(pady=3)

var_jenis = tk.StringVar(value=JENIS_KENDARAAN[0])
frame_jenis = tk.Frame(root)
frame_jenis.pack()
for jenis in JENIS_KENDARAAN:
    tk.Radiobutton(frame_jenis, text=jenis, value=jenis, variable=var_jenis).pack(side="left")

tk.Button(root, text="Tambah ke Antrean", width=22, command=tambah).pack(pady=5)

tk.Label(root, text="Antrean (paling atas dilayani dulu):").pack()
list_antrean = tk.Listbox(root, width=40, height=5)
list_antrean.pack(padx=15)
tk.Button(root, text="Selesai Dicuci", width=22, command=selesai).pack(pady=5)

tk.Label(root, text="Riwayat Selesai:").pack()
list_riwayat = tk.Listbox(root, width=40, height=5)
list_riwayat.pack(padx=15)
tk.Button(root, text="Batalkan Selesai Terakhir", width=22, command=batalkan).pack(pady=5)

label_total = tk.Label(root, font=("Arial", 11, "bold"))
label_total.pack()
tk.Label(root, text=f"© {WATERMARK}", fg="gray").pack(anchor="e", padx=10, pady=5)

tampilkan()
root.mainloop()
