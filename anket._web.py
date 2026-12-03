import streamlit as st
import csv
import os

st.set_page_config(page_title="Toplantı Memnuniyet Anketi", page_icon="📋")

st.title("📋 Toplantı Memnuniyet Anketi")
st.write("Görüşleriniz tamamen anonim olarak kaydedilmektedir.")

# --- Katılımcıların Göreceği Anket Formu ---
with st.form("anket_formu", clear_on_submit=True):
    uzunluk = st.slider("1. Toplantının uzunluğu (1: Çok kötü - 5: Çok iyi)", 1, 5, 3)
    icerik = st.slider("2. İçeriğinin yeterliliği (1: Çok yetersiz - 5: Çok yeterli)", 1, 5, 3)
    mekan = st.slider("3. Toplantının mekanı (1: Çok kötü - 5: Çok iyi)", 1, 5, 3)
    oneri = st.text_area("4. İstek, fikir ve önerileriniz (İsteğe bağlı)")
    
    gonder = st.form_submit_button("Yanıtı Gönder")

if gonder:
    dosya_adi = "anket_verileri.csv"
    dosya_var_mi = os.path.isfile(dosya_adi)
    
    with open(dosya_adi, "a", newline="", encoding="utf-8") as dosya:
        yazici = csv.writer(dosya)
        if not dosya_var_mi:
            yazici.writerow(["Uzunluk", "Icerik", "Mekan", "Oneri"])
        yazici.writerow([uzunluk, icerik, mekan, oneri])
        
    st.success("✅ Teşekkürler! Anonim yanıtınız başarıyla kaydedildi.")

# --- Sadece Yöneticinin Göreceği Şifreli Sonuç Alanı ---
st.divider()
with st.expander("🔒 Yönetici Girişi (Sonuçları Görüntüle)"):
    sifre = st.text_input("Yönetici Şifresi:", type="password")
    
    if sifre == "1842":  # Buradaki şifreyi istediğin gibi değiştirebilirsin
        if os.path.isfile("anket_verileri.csv"):
            uzunluklar, icerikler, mekanlar, oneriler = [], [], [], []
            
            with open("anket_verileri.csv", "r", encoding="utf-8") as dosya:
                okuyucu = csv.DictReader(dosya)
                for satir in okuyucu:
                    uzunluklar.append(int(satir["Uzunluk"]))
                    icerikler.append(int(satir["Icerik"]))
                    mekanlar.append(int(satir["Mekan"]))
                    if satir["Oneri"] != "":
                        oneriler.append(satir["Oneri"])
                        
            kisi = len(uzunluklar)
            if kisi > 0:
                st.subheader(f"Toplam Katılımcı: {kisi} kişi")
                col1, col2, col3 = st.columns(3)
                col1.metric("Uzunluk Ort.", f"{sum(uzunluklar)/kisi:.1f} / 5")
                col2.metric("İçerik Ort.", f"{sum(icerikler)/kisi:.1f} / 5")
                col3.metric("Mekan Ort.", f"{sum(mekanlar)/kisi:.1f} / 5")
                
                if oneriler:
                    st.write("**Gelen Anonim Öneriler:**")
                    for o in oneriler:
                        st.info(o)
        else:
            st.warning("Henüz hiç yanıt gönderilmemiş.")
    elif sifre != "":
        st.error("Hatalı şifre!")
