
import tkinter as tk

def ekranayaz(deger):
    e1.insert(tk.END,deger)



ekran=tk.Tk()
ekran.title("hesaplama")
e1=tk.Entry(ekran,width=20)
e1.pack()
ekran.geometry("400x400")

b1=tk.Button(ekran,text="1",bg="blue", fg="white",command=lambda:ekranayaz("1"))

b1.pack(side="left", anchor="n", padx=10,pady=10)

b2=tk.Button(ekran,text="2",bg="blue", fg="white",command=lambda:ekranayaz("2"))

b2.pack(side="left", anchor="n", padx=10,pady=10)

b3=tk.Button(ekran,text="3",bg="blue", fg="white",command=lambda:ekranayaz("3"))

b3.pack(side="left", anchor="n", padx=10,pady=10)

b4=tk.Button(ekran,text="4",bg="blue", fg="white",command=lambda:ekranayaz("4"))

b4.pack(side="left", anchor="n", padx=10,pady=10)

b5=tk.Button(ekran,text="5",bg="blue", fg="white",command=lambda:ekranayaz("5"))

b5.pack(side="left", anchor="n", padx=10,pady=10)

b6=tk.Button(ekran,text="6",bg="blue", fg="white",command=lambda:ekranayaz("6"))

b6.pack(side="left", anchor="n", padx=10,pady=10)

b7=tk.Button(ekran,text="7",bg="blue", fg="white",command=lambda:ekranayaz("7"))

b7.pack(side="left", anchor="n", padx=10,pady=10)

b8=tk.Button(ekran,text="8",bg="blue", fg="white",command=lambda:ekranayaz("8"))

b8.pack(side="left", anchor="n", padx=10,pady=10)

b9=tk.Button(ekran,text="9",bg="blue", fg="white",command=lambda:ekranayaz("9"))

b9.pack(side="left", anchor="n", padx=10,pady=10)

b0=tk.Button(ekran,text="0",bg="blue", fg="white",command=lambda:ekranayaz("0"))

b0.pack(side="left", anchor="n", padx=10,pady=10)




ekran.mainloop()