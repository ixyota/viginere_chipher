from tkinter import *
from tkinter import messagebox, ttk  
from PIL import Image, ImageTk
import string
import ctypes
from tkinter.ttk import Combobox
import pyperclip
import os
ctypes.windll.shcore.SetProcessDpiAwareness(1)


class vigenere:
    def __init__(self, root):

        image_path = os.path.join(os.path.dirname(os.path.realpath(__file__)), "assets")

        self.root = root
        self.root.geometry("950x800")
        self.root.title("Виженер шифры бойынша шифрлау")
        self.root.iconbitmap(os.path.join(image_path, "cc.ico"))

        self.alphabets = {
        "Ағылшын тілі": string.ascii_lowercase,
        "Орыс тілі": "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        }

           
        def delete_dec():
            dec_text_box.delete("1.0", "end")
            d_key.delete("0", "end")
            decrypted_text_box.delete("1.0", "end")

        def delete_enc():
            plain_text_box.delete("1.0", "end")
            e_key.delete("0", "end")
            cipher_text_box.delete("1.0", "end")


        def get_text_encrypt():
            plain_text = list((plain_text_box.get("1.0", END)).lower().strip())
            key = e_key.get().lower().strip()

            if not plain_text:
                messagebox.showerror(")Қате", "Шифрлау үшін мәтінді еңгізеңіз!")
                return

            encrypted = encrypt(plain_text, key)
            if encrypted:
                cipher_text_box.delete("1.0", END)
                cipher_text_box.insert("1.0", encrypted)

        def get_text_decrypt():
            cipher_text = (dec_text_box.get("1.0", END)).lower().strip()
            key = d_key.get().lower().strip()
            if not cipher_text or not key:
                messagebox.showerror("!", "Шифрды шешу үшін кілт пен мәтінді еңгізіңіз!")
            else:
                decrypted = decrypt(cipher_text, key)
                decrypted_text_box.insert("1.0", decrypted)

        #шифрования
        def encrypt(plain_text, key):
            
            current_language = self.language_var.get()
            alphabets = self.alphabets[current_language]
            alphabets = alphabets + alphabets  

            key = key.strip()  
            if not key:
                messagebox.showerror("Қате", "Шифрлау үшін кілтті еңгізіңіз!")
                return

            key_as_int = []
            for k in key:
                if k in alphabets:
                    key_as_int.append(alphabets.index(k))
                else:
                    messagebox.showerror("Қате", f"Кілтте рұқсат етілмейтін символ: {k}")
                    return

            key_len = len(key_as_int)

            if key_len == 0:
                messagebox.showerror("Қате", "Кілт тек қана алфавит әріптерін қамту керек!")
                return

            result = []
            for i, char in enumerate(plain_text):
                if char in alphabets:
                    shift = key_as_int[i % key_len]
                    index = (alphabets.index(char) + shift) % len(alphabets)
                    result.append(alphabets[index])
                else:
                    result.append(char) 

            return ''.join(result)

        #дешифрования
        def decrypt(cipher_text, key):
            current_language = self.language_var.get()
            alphabets = self.alphabets[current_language]
            alphabets = alphabets + alphabets  

            if not key:
                messagebox.showerror("Қате", "Шифрды шешу үшін кілтті еңгізіңіз!")
                return

            key_as_int = [alphabets.index(k) for k in key if k in alphabets]
            key_len = len(key_as_int)

            if key_len == 0:
                messagebox.showerror("Қате", "Кілт тек қана алфавит әріптерін қамту керек!")
                return

            result = []
            for i, char in enumerate(cipher_text):
                if char in alphabets:
                    shift = key_as_int[i % key_len]
                    index = (alphabets.index(char) - shift) % len(alphabets)
                    result.append(alphabets[index])
                else:
                    result.append(char) 
            return ''.join(result)
        
        #очистка полей
        def on_language_change(event):
            delete_enc()
            delete_dec()
        
        #копировать
        def copy_text(text_box):
            try:
                text = text_box.get("1.0", "end").strip()  
                if text:
                    pyperclip.copy(text) 
                    messagebox.showinfo("Сәтті", "Мәтін алмасу буферіне көшірілді!")
                else:
                    messagebox.showwarning("Назар аударыңыз!", "Көшіру үшін мәтін табылмады!")
            except Exception as e:
                messagebox.showerror("Қате", f"Мәтінді көшіру мүмкін болмады: {str(e)}")

        #вставить
        def paste_to_textbox(textbox):
            try:
                clipboard_text = root.clipboard_get()
                textbox.insert("1.0", clipboard_text) 
            except:
                messagebox.showerror("Ошибка", "Буфер обмена пуст или содержит недопустимые данные.")
        
        style = ttk.Style()
        style.theme_use('clam')  
        style.configure("TCombobox",
            fieldbackground="#39B54A", 
            background="#39B54A",      
            foreground="black",        
            arrowcolor="black")        
        
        #шифрлау бетіне арналған суреттерді жүктеу
        e_img = Image.open(os.path.join(image_path, "enc.png"))
        e_img = e_img.resize((50, 50), Image.LANCZOS)
        clr_img_en = Image.open(os.path.join(image_path, "12.png"))  
        clr_img_en = clr_img_en.resize((50, 50), Image.LANCZOS)
        copy_enc_img = Image.open(os.path.join(image_path, "copy_enc.png"))
        copy_enc_img= copy_enc_img.resize((50, 50), Image.LANCZOS)
        paste_plain_img = Image.open(os.path.join(image_path, "paste_plain.png"))
        paste_plain_img = paste_plain_img.resize((50, 50), Image.LANCZOS)

        self.e_img = ImageTk.PhotoImage(e_img)
        self.clr_img_en = ImageTk.PhotoImage(clr_img_en)
        self.copy_enc_img = ImageTk.PhotoImage(copy_enc_img)
        self.paste_plain_img = ImageTk.PhotoImage(paste_plain_img)

        #шифрдан шешу бетіне арналған суреттерді жүктеу
        d_img = Image.open(os.path.join(image_path, "dec.png"))
        d_img = d_img.resize((50, 50), Image.LANCZOS)
        clr_img = Image.open(os.path.join(image_path, "13.png"))
        clr_img = clr_img.resize((50, 50), Image.LANCZOS)
        copy_dec_img= Image.open(os.path.join(image_path, "copy_dec.png"))
        copy_dec_img= copy_dec_img.resize((50, 50), Image.LANCZOS)
        paste_cipher_img = Image.open(os.path.join(image_path, "paste_cipher.png"))
        paste_cipher_img = paste_cipher_img.resize((50, 50), Image.LANCZOS)

        self.clr_img = ImageTk.PhotoImage(clr_img)
        self.d_img = ImageTk.PhotoImage(d_img)
        self.copy_dec_img = ImageTk.PhotoImage(copy_dec_img)
        self.paste_cipher_img = ImageTk.PhotoImage(paste_cipher_img)

        # фон
        background = Image.open(os.path.join(image_path, "bg.png"))
        background = background.resize((950, 800), Image.LANCZOS)
        self.ph_img = ImageTk.PhotoImage(background)
        label_bg = Label(self.root, image=self.ph_img)
        label_bg.place(x=0, y=0, width=950, height=800)

        # логотип
        logo = Image.open(os.path.join(image_path, "vigenere_cipher.png"))
        logo = logo.resize((360, 100), Image.LANCZOS)
        self.logo_img = ImageTk.PhotoImage(logo)
        label_logo = Label(self.root, image=self.logo_img, bd=0)
        label_logo.place(x=0, y=0, width=360, height=100)

        #ШИФРЛАУ

        #шифрлау үшін кілт пен жапсырма
        e_key = Entry(root, justify=CENTER, font=("Comfortaa", 12, "bold"))
        e_key.place(x=150, y=430, width=200, height=50)

        enc = Label(root, text="Шифрлау", fg="white", bg="#0071BC",
                    font=("Comfortaa", 17, "bold"), relief="groove")
        enc.place(x=100, y=140, width=300, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрлау мәтіндік өрістері
        plain_text_box = Text(root, width=300, bd=3,
                              font=("Comfortaa", 12, "bold"))
        plain_text_box.place(x=100, y=200, width=300, height=200)

        cipher_text_box = Text(root, width=300, bd=3,
                               font=("Comfortaa", 12, "bold"))
        cipher_text_box.place(x=100, y=510, width=300, height=200)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрлау батырмасы
        e_enc = Button(root, image=self.e_img, bd=1, cursor="hand2", command=get_text_encrypt)
        e_enc.place(x=100, y=430, width=50, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрлау мәтіндік өрісін тазалау батырмасы
        e_clr = Button(root, image=self.clr_img_en, bd=1, cursor="hand2", command=delete_enc)
        e_clr.place(x=350, y=430, width=50, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрлау мәтіндік өрісінен көшіру батырмасы
        copy_enc_button = Button(root, image=self.copy_enc_img, bd=1, cursor="hand2",
                         command=lambda: copy_text(cipher_text_box))
        copy_enc_button.place(x=350, y=660, width=50, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрлау мәтіндік өрісіне қою батырмасы
        paste_plain_btn = Button(root, image=self.paste_plain_img, bd=1, cursor="hand2", 
                                 command=lambda: paste_to_textbox(plain_text_box))
        paste_plain_btn.place(x=350, y=350, width=50, height=50)
#----------------------------------------------------------------------------------------------------------------------------------

        #ШИФРДЕН ШЕШУ

        #шифрден үшін кілт пен жапсырма
        d_key = Entry(root, justify=CENTER, font=("Comfortaa", 12, "bold"))
        d_key.place(x=570, y=430, width=200, height=50)

        dec = Label(root, text="Шифрды шешу", fg="white", bg="#39B54A",
                    font=("Comfortaa", 17, "bold"), relief="groove")
        dec.place(x=520, y=140, width=300, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрден шешу мәтіндік өрістері
        dec_text_box = Text(root, width=300, bd=3, font=(
            "Comfortaa", 12, "bold"))
        dec_text_box.place(x=520, y=200, width=300, height=200)

        decrypted_text_box = Text(root, width=300, bd=3,
                                  font=("Comfortaa", 12, "bold"))
        decrypted_text_box.place(x=520, y=510, width=300, height=200)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрден шешу батырмасы
        d_dec = Button(root, image=self.d_img, bd=1, cursor="hand2", command=get_text_decrypt)
        d_dec.place(x=520, y=430, width=50, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрден шешу мәтіндік өрісін тазалау батырмасы
        d_clr = Button(root, image=self.clr_img, bd=1, cursor="hand2", command=delete_dec)
        d_clr.place(x=770, y=430, width=50, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрден шешу мәтіндік өрісінен көшіру батырмасы
        copy_dec_button = Button(root, image=self.copy_dec_img, bd=1, cursor="hand2",
                         command=lambda: copy_text(decrypted_text_box))
        copy_dec_button.place(x=770, y=660, width=50, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #шифрден шешу мәтіндік өрісіне қою батырмасы
        paste_cipher_btn = Button(root, image=self.paste_cipher_img, bd=1, cursor="hand2", command=lambda: paste_to_textbox(dec_text_box))
        paste_cipher_btn.place(x=770, y=350, width=50, height=50)
#----------------------------------------------------------------------------------------------------------------------------------
        #тіл таңдау
        language_label = Label(root, text="Тілді таңдаңыз", font=("Comfortaa", 12, "bold"), bg="#39B54A")
        language_label.place(x=650, y=30, width=175, height=30)

        self.language_var = StringVar(value="Ағылшын тілі")  
        language_combobox = Combobox(root, textvariable=self.language_var, state="readonly", font=("Comfortaa", 10),
                                     style="TCombobox")
        language_combobox['values'] = ("Ағылшын тілі", "Орыс тілі")
        language_combobox.place(x=650, y=60, width=175, height=30)
        language_combobox.bind("<<ComboboxSelected>>", on_language_change)  

if __name__ == '__main__':
    root = Tk()
    obj = vigenere(root)
    root.resizable(False, False)
    root.mainloop()