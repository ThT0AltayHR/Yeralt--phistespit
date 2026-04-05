# 🔥 THT@YERALTI#ISTIHBARAT - AGRESİF PHISHING AVCI SİSTEMİ (HIZIR-HUNTER v1.0) 🚩

<p align="center">
  <img src="https://img.shields.io/badge/OPERASYON-AKT%C4%B0F-red?style=for-the-badge&logo=opsgenie" alt="Operasyon Durumu">
  <img src="https://img.shields.io/badge/GEL%C4%B0%C5%9ET%C4%B0R%C4%B0C%C4%B0-COMM@NDER%20NEON-blue?style=for-the-badge&logo=python" alt="Geliştirici">
  <img src="https://img.shields.io/badge/KUVVET-T%C3%9CRK%20HACK%20TEAM-white?style=for-the-badge&logo=powershell" alt="Kuvvet">
</p>

---

### 🕵️ MİSYON VE VİZYON

**"HIZIR-HUNTER"**, Türk Hack Team Yeraltı İstihbarat Timleri'nin operasyonel ihtiyaçları doğrultusunda geliştirilmiş, internet üzerindeki **sahte (phishing) sitelerini** anlık, otomatik ve agresif bir şekilde tespit edebilen gelişmiş bir siber istihbarat aracıdır.

Sistem, Google arama sonuçları veya verilen şüpheli link listeleri üzerinden gerçek zamanlı analiz yaparak:
* **[!] KRİTİK:** Sitenin kayıt tarihini (Whois yaşını) kontrol eder. (30 günden yeniyse büyük risk!)
* **[!] UYARI:** URL içinde "edevlet", "login", "sorgula" gibi şüpheli kelimeleri yakalar.
* **[!!!] TEHLİKE:** Sayfa içeriğini tarayarak "T.C. Kimlik No", "Şifre", "Giriş Yap" gibi hassas veri alanlarını tespit eder.

**Bu araç, yeraltının oltalama sitelerine karşı en büyük 'Hızır' hamlesidir.** Tespit edilen her sahte site, imha aşamasına (Kırmızı Takım) hazır hale getirilerek raporlanır.

---

### 🛡️ MİSYON KURALLARI VE YASAL UYARI (ÖNEMLİ!)

Bu araç, **Siber Olaylara Müdahale (SOM)** ve siber istihbarat odaklıdır. Saldırı (DDoS, SQLi) kodları içermez. Sadece bilgi toplama (OSINT) ve analiz odaklıdır.

**Operasyonlarımız, Türk Hack Team misyonuna ve forum kurallarına tam sadakat içinde yürütülür.** Bu aracın kötüye kullanılması veya yasadışı işlerde kullanılması, forum disiplin kurallarına göre cezalandırılacaktır. Amacımız, siber vatanın sahtekarlardan temizlenmesidir.

---

### 💻 KURULUM VE KULLANIM (HIZIR HIZIYLA)

Aracın çalışması için sisteminizde Python 3 yüklü olmalıdır. Termux veya Linux terminalinde şu komutları sırasıyla uygulayın:

#### 🛠️ Adım 1: Depoları Güncelle ve Pip Aracını Kur
```bash
apt update && apt upgrade -y
apt install python3-pip -y
