import customtkinter as ctk
from tkinter import messagebox
import secrets
import string
import pyperclip
from datetime import datetime
import os

# Başlangıç tema ayarları
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

sifre_gizli = True

def tema_degistir():
    if tema_switch.get() == 1:
        ctk.set_appearance_mode("dark")
        tema_switch.configure(text="🌙 Koyu Mod")
    else:
        ctk.set_appearance_mode("light")
        tema_switch.configure(text="☀️ Açık Mod")

def sifre_olustur():
    uzunluk = int(uzunluk_slider.get())
    karakter_havuzu = ""
    secilen_turler = 0

    if buyuk_harf_var.get():
        karakter_havuzu += string.ascii_uppercase
        secilen_turler += 1
    if kucuk_harf_var.get():
        karakter_havuzu += string.ascii_lowercase
        secilen_turler += 1
    if rakam_var.get():
        karakter_havuzu += string.digits
        secilen_turler += 1
    if ozel_karakter_var.get():
        karakter_havuzu += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        secilen_turler += 1

    if benzer_haric_var.get():
        benzerler = "0O1lI"
        karakter_havuzu = "".join(c for c in karakter_havuzu if c not in benzerler)

    if not karakter_havuzu:
        messagebox.showwarning("Uyarı", "En az bir karakter türü seçmelisin!")
        return

    sifre = "".join(secrets.choice(karakter_havuzu) for _ in range(uzunluk))
    sifre_entry.configure(state="normal")
    sifre_entry.delete(0, "end")
    sifre_entry.insert(0, sifre)
    sifre_entry.configure(state="readonly")
    guc_hesapla(uzunluk, secilen_turler)

def uzunluk_guncelle(deger):
    uzunluk_label.configure(text=f"Şifre Uzunluğu: {int(deger)}")

def guc_hesapla(uzunluk, cesitlilik):
    if uzunluk >= 12 and cesitlilik >= 3:
        guc_label.configure(text="Şifre Gücü: Güçlü", text_color="#2e7d32")
    elif uzunluk >= 8 and cesitlilik >= 2:
        guc_label.configure(text="Şifre Gücü: Orta", text_color="#ef6c00")
    else:
        guc_label.configure(text="Şifre Gücü: Zayıf", text_color="#c62828")

def gorunurluk_degistir():
    global sifre_gizli
    sifre_gizli = not sifre_gizli
    if sifre_gizli:
        sifre_entry.configure(show="*")
        goz_btn.configure(text="👁️")
    else:
        sifre_entry.configure(show="")
        goz_btn.configure(text="🙈")

def panoya_kopyala():
    sifre = sifre_entry.get()
    if sifre:
        pyperclip.copy(sifre)
        kopyala_btn.configure(text="Kopyalandı!")
        pencere.after(1500, lambda: kopyala_btn.configure(text="Kopyala"))

def sifreyi_kaydet():
    platform = platform_entry.get().strip()
    sifre = sifre_entry.get()

    if not platform:
        messagebox.showwarning("Eksik Bilgi", "Lütfen şifrenin hangi site/uygulama için olduğunu yazın!")
        return
    if not sifre:
        return

    tarih = datetime.now().strftime("%d.%m.%Y %H:%M")
    with open("kayitli_sifreler.txt", "a", encoding="utf-8") as dosya:
        dosya.write(f"[{tarih}] {platform} -> {sifre}\n")

    platform_entry.delete(0, "end")
    messagebox.showinfo("Kaydedildi", f"'{platform}' için şifre başarıyla kaydedildi!")

def gecmisi_goster():
    if not os.path.exists("kayitli_sifreler.txt"):
        messagebox.showinfo("Şifre Geçmişi", "Henüz kaydedilmiş bir şifre bulunmuyor.")
        return

    gecmis_pencere = ctk.CTkToplevel(pencere)
    gecmis_pencere.title("Kayıtlı Şifreler")
    gecmis_pencere.geometry("450x320")
    gecmis_pencere.attributes("-topmost", True)

    ctk.CTkLabel(gecmis_pencere, text="📜 Kayıtlı Şifre Geçmişi", font=("Segoe UI", 16, "bold")).pack(pady=12)

    metin_alani = ctk.CTkTextbox(gecmis_pencere, font=("Consolas", 12), width=400, height=220, corner_radius=10)
    metin_alani.pack(padx=20, pady=5)

    with open("kayitli_sifreler.txt", "r", encoding="utf-8") as dosya:
        metin_alani.insert("0.0", dosya.read())
    metin_alani.configure(state="disabled")

# Ana Pencere
pencere = ctk.CTk()
pencere.title("Şifre Oluşturucu Pro")
pencere.geometry("480x540")
pencere.resizable(False, False)

# Üst Bar (Başlık + Tema Anahtarı)
ust_bar = ctk.CTkFrame(pencere, fg_color="transparent")
ust_bar.pack(fill="x", padx=25, pady=(15, 5))

ctk.CTkLabel(ust_bar, text="🔒 Şifre Oluşturucu", font=("Segoe UI", 20, "bold"), text_color="#d81b60").pack(side="left")

tema_switch = ctk.CTkSwitch(ust_bar, text="☀️ Açık Mod", command=tema_degistir, progress_color="#d81b60")
tema_switch.pack(side="right")

# Şifre Kutusu ve Butonlar
sifre_frame = ctk.CTkFrame(pencere, fg_color="transparent")
sifre_frame.pack(pady=12)

sifre_entry = ctk.CTkEntry(sifre_frame, font=("Consolas", 15, "bold"), width=240, height=38, justify="center", state="readonly", show="*", corner_radius=10)
sifre_entry.pack(side="left", padx=4)

goz_btn = ctk.CTkButton(sifre_frame, text="👁️", command=gorunurluk_degistir, width=42, height=38, fg_color="#fce4ec", text_color="#880e4f", hover_color="#f8bbd0", corner_radius=10)
goz_btn.pack(side="left", padx=3)

kopyala_btn = ctk.CTkButton(sifre_frame, text="Kopyala", command=panoya_kopyala, width=80, height=38, fg_color="#fce4ec", text_color="#880e4f", hover_color="#f8bbd0", font=("Segoe UI", 12, "bold"), corner_radius=10)
kopyala_btn.pack(side="left", padx=3)

# Güç Göstergesi
guc_label = ctk.CTkLabel(pencere, text="Şifre Gücü: -", font=("Segoe UI", 13, "bold"))
guc_label.pack(pady=2)

# Uzunluk Kaydırıcısı
uzunluk_label = ctk.CTkLabel(pencere, text="Şifre Uzunluğu: 16", font=("Segoe UI", 13))
uzunluk_label.pack(pady=(10, 2))

uzunluk_slider = ctk.CTkSlider(pencere, from_=6, to=32, number_of_steps=26, command=uzunluk_guncelle, width=300, button_color="#d81b60", button_hover_color="#ad1457", progress_color="#f48fb1")
uzunluk_slider.set(16)
uzunluk_slider.pack(pady=4)

# Seçenekler Kartı
secenek_frame = ctk.CTkFrame(pencere, corner_radius=12)
secenek_frame.pack(pady=14, padx=30, fill="x")

buyuk_harf_var = ctk.BooleanVar(value=True)
kucuk_harf_var = ctk.BooleanVar(value=True)
rakam_var = ctk.BooleanVar(value=True)
ozel_karakter_var = ctk.BooleanVar(value=True)
benzer_haric_var = ctk.BooleanVar(value=False)

ctk.CTkCheckBox(secenek_frame, text="Büyük harf (A-Z)", variable=buyuk_harf_var, fg_color="#d81b60", hover_color="#ad1457").grid(row=0, column=0, sticky="w", padx=20, pady=(12, 6))
ctk.CTkCheckBox(secenek_frame, text="Küçük harf (a-z)", variable=kucuk_harf_var, fg_color="#d81b60", hover_color="#ad1457").grid(row=1, column=0, sticky="w", padx=20, pady=6)
ctk.CTkCheckBox(secenek_frame, text="Rakam (0-9)", variable=rakam_var, fg_color="#d81b60", hover_color="#ad1457").grid(row=0, column=1, sticky="w", padx=20, pady=(12, 6))
ctk.CTkCheckBox(secenek_frame, text="Özel karakter (!@#$)", variable=ozel_karakter_var, fg_color="#d81b60", hover_color="#ad1457").grid(row=1, column=1, sticky="w", padx=20, pady=6)
ctk.CTkCheckBox(secenek_frame, text="Benzer karakterleri hariç tut (0, O, 1, l, I)", variable=benzer_haric_var, fg_color="#d81b60", hover_color="#ad1457").grid(row=2, column=0, columnspan=2, pady=(6, 12))

# Oluştur Butonu
ctk.CTkButton(pencere, text="🔀 Yeni Şifre Oluştur", command=sifre_olustur, fg_color="#d81b60", hover_color="#ad1457", font=("Segoe UI", 14, "bold"), height=42, width=240, corner_radius=12).pack(pady=8)

# Kayıt ve Geçmiş Kartı
kayit_frame = ctk.CTkFrame(pencere, corner_radius=12)
kayit_frame.pack(pady=10, padx=30, fill="x")

platform_entry = ctk.CTkEntry(kayit_frame, placeholder_text="Platform / Site (örn: GitHub)", width=210, height=34, corner_radius=8)
platform_entry.pack(side="left", padx=(12, 6), pady=12)

ctk.CTkButton(kayit_frame, text="💾 Kaydet", command=sifreyi_kaydet, width=85, height=34, fg_color="#880e4f", hover_color="#560027", font=("Segoe UI", 12, "bold"), corner_radius=8).pack(side="left", padx=3)
ctk.CTkButton(kayit_frame, text="📜 Geçmiş", command=gecmisi_goster, width=85, height=34, fg_color="#fce4ec", text_color="#880e4f", hover_color="#f8bbd0", font=("Segoe UI", 12, "bold"), corner_radius=8).pack(side="left", padx=(3, 12))

sifre_olustur()
pencere.mainloop()