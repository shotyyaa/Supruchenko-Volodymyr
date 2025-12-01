import tkinter as tk
from tkinter import messagebox


def change_extension():
    new_ext = entry.get().strip()
    if not new_ext:
        messagebox.showwarning("Chyba", "Zadajte novú príponu!")
        return

    # 10 názvov súborov
    filenames = [
        "dokument1.txt", "obrazok2.jpg", "hudba3.mp3", "video4.mp4",
        "archiv5.zip", "tabulka6.xls", "prezentacia7.ppt", "skript8.py",
        "poznámky9.doc", "projekt10.java"
    ]

    # zmena prípony
    new_files = []
    for f in filenames:
        name = f.split('.')[0]  # vezme časť pred bodkou
        new_files.append(f"{name}.{new_ext}")

    # vypíše nový zoznam
    output.delete(0, tk.END)
    for nf in new_files:
        output.insert(tk.END, nf)


# GUI
root = tk.Tk()
root.title("Zmena prípony súborov")

tk.Label(root, text="Nová prípona:").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)
entry.insert(0, "EXT")  # predvolený vstup

tk.Button(root, text="Zmeniť prípony", command=change_extension).pack(pady=5)

output = tk.Listbox(root, width=40)
output.pack(pady=10)

root.mainloop()
