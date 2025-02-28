import tkinter as tk
from tkinter import simpledialog,filedialog,messagebox
import E2
import E1
#testing part

stri=simpledialog.askstring("Hash Generater","Enter string which one you want to generate hash code: ")
Hash=E1.enc1(stri)
Hash=E2.enc2(Hash)
messagebox.showinfo("Hash Generator",Hash)