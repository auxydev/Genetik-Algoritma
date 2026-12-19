import subprocess
from tkinter import *
from tkinter import messagebox

tk = Tk()
tk.title("Kontrol Paneli")
tk.geometry("250x300")

# Main Loop Baslangic

def show():
  messagebox.showinfo(
    "Hata", "Değerler sadece int türünden olmalı.")
  

def btn1f():
    if type(ent1.get()) and type(ent2.get()) and type(ent3.get()) and type(ent4.get()) and type(ent5.get()) != str or float:
       show()
       ent1.delete(0, "end")
       ent2.delete(0, "end")
       ent3.delete(0, "end")
       ent4.delete(0, "end")
       ent5.delete(0, "end")
    else:
        komut = [
            "python",
            r"C:\Users\kagan\OneDrive\Desktop\elitizim ödev\calistir.py",
            "--tohum", ent1.get(),
            "--nesil", ent2.get(),
            "--turnuva", ent3.get(),
            "--populasyon", ent4.get(),
            "--caprazlama", ent5.get()
        ]

        if secim.get() == 20:  
            komut.append("--elitizimsiz")

        subprocess.run(komut)
        subprocess.run(["python", r"C:\Users\kagan\OneDrive\Desktop\elitizim ödev\goster.py"])
        ent1.delete(0, "end")
        ent2.delete(0, "end")
        ent3.delete(0, "end")
        ent4.delete(0, "end")
        ent5.delete(0, "end")

secim = IntVar(value=  0)

Label(tk, text="Menu Kontrol Aracı").grid(row=0,column=0, padx=0,pady=0)

rb1 = Radiobutton(tk, text="Elitizmli", value=10, variable=secim)
rb1.grid(row=1,column=0, padx=5,pady=5)
rb2 = Radiobutton(tk, text="Elitizimsiz", value=20, variable=secim)
rb2.grid(row=1,column=1, padx=5,pady=5)

Label(tk,text="Tohum: ").grid(row=2,column=0)
ent1 = Entry(tk,)
ent1.grid(row=2,column=1,pady=5)

Label(tk,text="Nesil: ").grid(row=3,column=0)
ent2 = Entry(tk,)
ent2.grid(row=3,column=1,pady=5)

Label(tk,text="Turnuva: ").grid(row=4,column=0)
ent3 = Entry(tk,)
ent3.grid(row=4,column=1,pady=5)

Label(tk,text="Populasyon: ").grid(row=5,column=0)
ent4 = Entry(tk,)
ent4.grid(row=5,column=1,pady=5)

Label(tk,text="Caprazlama: ").grid(row=6,column=0)
ent5 = Entry(tk,)
ent5.grid(row=6,column=1,pady=5)

btn1 = Button(tk, text="Kodları Çalıştırın" ,command=btn1f)
btn1.grid(row=7,column=1,pady=5)

tk.mainloop()

# python "C:\Users\kagan\OneDrive\Desktop\elitizim ödev\calistir.py" --tohum 30 --nesil 10 --turnuva 3 --populasyon 15 --caprazlama 5 OK
# python "C:\Users\kagan\OneDrive\Desktop\elitizim ödev\goster.py"