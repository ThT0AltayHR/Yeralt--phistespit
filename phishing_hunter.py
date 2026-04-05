import os
import sys
import time
import requests
from bs4 import BeautifulSoup
import whois
from datetime import datetime
from colorama import Fore, Back, Style, init

init(autoreset=True)

R = Fore.RED
G = Fore.GREEN
Y = Fore.YELLOW
B = Fore.BLUE
M = Fore.MAGENTA
C = Fore.CYAN
W = Fore.WHITE
X = Style.RESET_ALL

def pro_banner():
    """Profesyonel banner"""
    os.system('clear' if os.name == 'posix' else 'cls')
    print(f"{R}{'='*70}{X}")
    print(f"{C}HIZIR FRAMEWORK - PHISHING HUNTER v1.0{X}")
    print(f"{R}{'='*70}{X}\n")

def seperator(text):
    """Ayırıcı"""
    print(f"\n{M}{'='*70}{X}")
    print(f"{C}{text.center(70)}{X}")
    print(f"{M}{'='*70}{X}\n")

def animasyon(text, delay):
    """Yazı yazma animasyonu"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

class PhishingHunter:
    """
    [OPERASYONAL MİSYON]
    THT@YERALTI İstihbarat Timleri'nin emri ile
    Sahte (Phishing) sitelerini tespit eden agresif analiz sistemi
    """
    
    def __init__(self):
        self.target_list = []
    
    def banner(self):
        """Agresif açılış bannerı"""
        pro_banner()
        
        ascii_art = f"""
{R}
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║        >>> SİBER İSTİHBARAT - PHISHING AVCI SİSTEMİ <<<       ║
║                                                               ║
║              [KOD ADI: HIZIR-HUNTER v1.0]                     ║
║                                                               ║
║        ⚔️  HEDEF: SAHTE DEVLET SİTESİ TESPİTİ ⚔️              ║
║        🎯  MİSYON: BUL - ANALİZ ET - RAPORLA 🎯              ║
║                                                               ║
║        THT@YERALTI İstihbarat Timleri'nin Emri ile            ║
║        Operasyonel Talimata Uygun Çalışmaktadır              ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
{X}
        """
        
        print(ascii_art)
        animasyon(f"{Y}[*] Sistem başlatılıyor... Analiz moduna geçiliyor...{X}\n", 0.05)
        time.sleep(1)
    
    def check_domain_age(self, domain):
        """WHOIS ile sitenin yaşını kontrol et"""
        try:
            print(f"{Y}[*] Domain yaşı kontrol ediliyor: {domain}{X}")
            w = whois.whois(domain)
            
            creation_date = w.creation_date
            if isinstance(creation_date, list):
                creation_date = creation_date[0]
            
            today = datetime.now()
            age_days = (today - creation_date).days
            
            print(f"{C}[+] Domain Yaşı: {age_days} gün{X}\n")
            
            if age_days < 30:
                print(f"{R}[!!!] KRİTİK: YENİ KAYIT TESPIT EDİLDİ - {age_days} günlük domain!{X}")
                return 40
            elif age_days < 90:
                print(f"{Y}[!] UYARI: Genç domain - {age_days} gün{X}")
                return 25
            else:
                print(f"{G}[+] Domain yaşı normale yakın - {age_days} gün{X}")
                return 0
            
        except Exception as e:
            print(f"{Y}[!] WHOIS kontrol başarısız: {str(e)}{X}\n")
            return 10
    
    def check_typosquatting(self, url):
        """Şüpheli kelime ve typosquatting analizi"""
        print(f"\n{Y}[*] Typosquatting taraması yapılıyor...{X}\n")
        
        suspicious_keywords = [
            "edevlet", "login", "turkiye.gov", "banka", "sorgula",
            "doğrula", "güncelleştir", "kontrol", "hareket",
            "gümrük", "vergi", "emekli", "sağlık", "eğitim",
            "e-imza", "kimlik", "pasaport", "ehliyet"
        ]
        
        risk_score = 0
        found_keywords = []
        
        url_lower = url.lower()
        
        for keyword in suspicious_keywords:
            if keyword in url_lower:
                found_keywords.append(keyword)
                risk_score += 15
                print(f"{R}[!] ŞÜPHELİ KELİME BULUNDU: '{keyword}'{X}")
        
        if not found_keywords:
            print(f"{G}[+] Açık typosquatting tespit edilmedi{X}")
        
        return risk_score, found_keywords
    
    def check_ssl_certificate(self, domain):
        """SSL sertifika kontrolü"""
        try:
            print(f"\n{Y}[*] SSL sertifika kontrol ediliyor...{X}\n")
            
            response = requests.get(f"https://{domain}", timeout=5, verify=True)
            print(f"{G}[+] SSL sertifikası geçerli{X}")
            return 0
            
        except requests.exceptions.SSLError:
            print(f"{R}[!!!] SSL UYARISI: Geçersiz veya kendi imzalı sertifika!{X}")
            return 30
        except:
            print(f"{Y}[!] SSL kontrol yapılamadı{X}")
            return 10
    
    def check_content(self, url):
        """Sayfanın HTML içeriğini tarayıp veri giriş alanları bul"""
        try:
            print(f"\n{Y}[*] Sayfa içeriği taranıyor...{X}\n")
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(f"http://{url}", timeout=5, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            risk_score = 0
            found_fields = []
            
            inputs = soup.find_all('input')
            
            for input_field in inputs:
                input_type = input_field.get('type', '').lower()
                input_name = input_field.get('name', '').lower()
                input_placeholder = input_field.get('placeholder', '').lower()
                
                if 'password' in input_type or 'password' in input_name:
                    found_fields.append('Password Alanı')
                    risk_score += 30
                    print(f"{R}[!!!] TEHLİKE: PASSWORD GİRİŞ ALANI BULUNDU{X}")
                
                if 'tc' in input_name or 'kimlik' in input_name:
                    found_fields.append('Kimlik Numarası')
                    risk_score += 30
                    print(f"{R}[!!!] TEHLİKE: KİMLİK NUMARASI GİRİŞ ALANI{X}")
                
                if 'banka' in input_placeholder or 'kredi' in input_placeholder or 'kart' in input_placeholder:
                    found_fields.append('Banka/Kredi Kartı')
                    risk_score += 35
                    print(f"{R}[!!!] AĞIR TEHLİKE: BANKA BİLGİSİ GİRİŞİ{X}")
                
                if 'otp' in input_type or 'pin' in input_type:
                    found_fields.append('OTP/PIN')
                    risk_score += 25
                    print(f"{R}[!!!] TEHLİKE: OTP/PIN GİRİŞ ALANI{X}")
            
            forms = soup.find_all('form')
            
            if forms:
                print(f"\n{Y}[*] {len(forms)} form alanı bulundu{X}")
                for form in forms:
                    action = form.get('action', '').lower()
                    if 'javascript' not in action and action:
                        print(f"{R}[!] Form hedefi: {action}{X}")
                        risk_score += 10
            
            if not found_fields:
                print(f"{G}[+] Şüpheli veri giriş alanı bulunamadı{X}")
            
            return risk_score, found_fields
            
        except Exception as e:
            print(f"{Y}[!] İçerik taraması başarısız: {str(e)}{X}")
            return 0, []
    
    def calculate_risk_score(self, domain_risk, typo_risk, ssl_risk, content_risk):
        """Toplam risk puanını hesapla"""
        total_risk = domain_risk + typo_risk + ssl_risk + content_risk
        
        if total_risk > 100:
            total_risk = 100
        
        return total_risk
    
    def get_threat_level(self, risk_score):
        """Risk puanına göre tehdit seviyesi"""
        if risk_score >= 80:
            return f"{R}[KIRMIZI] AYAKKABILI TEHLİKE - Sahte Site Olasılığı ÇOOK YÜKSEK!{X}", "KRITIK"
        elif risk_score >= 60:
            return f"{R}[KIRMIZI] CIDDI TEHLİKE - Sahte Site İhtimali Yüksek{X}", "YÜKSEK"
        elif risk_score >= 40:
            return f"{Y}[SARI] UYARI - Şüpheli Aktiviteler Tespit Edildi{X}", "ORTA"
        elif risk_score >= 20:
            return f"{Y}[SARI] DİKKAT - Bazı Risk İşaretleri{X}", "DÜŞÜK"
        else:
            return f"{G}[YEŞİL] NORMAL - Risk Düşük{X}", "ÇOK DÜŞÜK"
    
    def save_target(self, url, risk_score, report):
        """Tehlikeli siteyi target listesine kaydet"""
        if risk_score >= 60:
            with open('target_phish_list.txt', 'a', encoding='utf-8') as f:
                f.write(f"\n{'='*70}\n")
                f.write(f"[TARIH]: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"[URL]: {url}\n")
                f.write(f"[RİSK SKORU]: {risk_score}%\n")
                f.write(f"[RAPOR]:\n{report}\n")
                f.write(f"{'='*70}\n")
            
            print(f"\n{R}[HEDEF TESPİT EDİLDİ]{X}")
            print(f"{C}[+] Dosyaya kaydedildi: target_phish_list.txt{X}\n")
            self.target_list.append((url, risk_score))
    
    def analyze_url(self, url):
        """URL'yi tam olarak analiz et"""
        
        seperator(f"PHISHING ANALİZİ: {url}")
        
        if url.startswith('http'):
            domain = url.split('/')[2]
        else:
            domain = url.split('/')[0]
        
        print(f"\n{C}[HEDEF DOMAIN]: {domain}{X}\n")
        
        domain_risk = self.check_domain_age(domain)
        typo_risk, keywords = self.check_typosquatting(url)
        ssl_risk = self.check_ssl_certificate(domain)
        content_risk, fields = self.check_content(url)
        
        total_risk = self.calculate_risk_score(domain_risk, typo_risk, ssl_risk, content_risk)
        threat_msg, threat_level = self.get_threat_level(total_risk)
        
        print(f"\n{M}{'='*70}{X}")
        print(f"{G}[ANALİZ TAMAMLANDI]{X}\n")
        
        print(f"Domain Yaşı Riski: {domain_risk}%")
        print(f"Typosquatting Riski: {typo_risk}%")
        print(f"SSL Riski: {ssl_risk}%")
        print(f"İçerik Riski: {content_risk}%")
        print(f"\n{B}TEHDİT SEVİYESİ: {threat_msg}")
        print(f"{B}TOPLAM RİSK: {total_risk}%{X}\n")
        
        report = f"""
PHISHING HUNTER ANALİZ RAPORU
Tarih: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Hedef: {url}
Domain: {domain}

RİSK FAKTÖRLERI:
- Domain Yaşı Riski: {domain_risk}%
- Typosquatting Riski: {typo_risk}%
  Bulunan Kelimeler: {', '.join(keywords) if keywords else 'Hiçbiri'}
- SSL Sertifikası Riski: {ssl_risk}%
- İçerik Riski: {content_risk}%
  Bulunan Alanlar: {', '.join(fields) if fields else 'Hiçbiri'}

TOPLAM RİSK: {total_risk}%
TEHDİT SEVİYESİ: {threat_level}

OPERASYONEL DURUM: {'HEDEF TESPİT' if total_risk >= 60 else 'MONITÖR ET'}
        """
        
        self.save_target(url, total_risk, report)
        print(f"{M}{'='*70}{X}\n")
    
    def run(self):
        """Ana çalıştırma"""
        self.banner()
        
        while True:
            print(f"\n{W}[OPERASYONEL MENU]{X}\n")
            print(f"{Y}[1] {W}URL Analiz Et")
            print(f"{Y}[2] {W}Target Listesini Göster")
            print(f"{Y}[3] {W}Çıkış{X}\n")
            
            choice = input(f"{R}THT{W}@{R}YERALTI{W}:~# {X}").strip()
            
            if choice == '1':
                url = input(f"\n{W}Analiz edilecek URL: {X}").strip()
                if url:
                    self.analyze_url(url)
                else:
                    print(f"{R}[!] URL boş olamaz!{X}")
            
            elif choice == '2':
                if os.path.exists('target_phish_list.txt'):
                    print(f"\n{G}[+] TARGET LİSTESİ:{X}\n")
                    with open('target_phish_list.txt', 'r', encoding='utf-8') as f:
                        print(f.read())
                else:
                    print(f"{Y}[!] Henüz hedef tespit edilmedi{X}")
            
            elif choice == '3':
                print(f"\n{R}[!] Sistem kapatılıyor... Operasyon sona erdi.{X}\n")
                break
            
            else:
                print(f"{R}[!] Geçersiz seçim!{X}")

def run_phishing_hunter():
    """Ana fonksiyon"""
    hunter = PhishingHunter()
    hunter.run()

if __name__ == "__main__":
    try:
        run_phishing_hunter()
    except KeyboardInterrupt:
        print(f"\n{R}[!] Program kapatıldı.{X}")
    except Exception as e:
        print(f"{R}[!] Hata: {e}{X}")
