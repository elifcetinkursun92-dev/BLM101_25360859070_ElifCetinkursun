 # BLM101_25360859070_ElifCetinkursun
BLM101 Proje Ödevi

## Öğrenci Bilgileri
* **Ad Soyad:** Elif Çetinkursun
* **Öğrenci Numarası:** 25360859070
* **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş (Bursa Teknik Üniversitesi)

## Proje Konusu ve Amacı
**Sayısal Mantık ve Aritmetik Devreler (4-Bit Full Adder Simülatörü)**

Bu projede Python'ın hazır `+` toplama operatörünü kullanmadan temel mantık kapılarını (`NOT`, `AND`, `OR`, `XOR`) ayrı fonksiyonlar olarak yazdım. Ardından bu kapıları birleştirerek önce **Half Adder**, sonra **Full Adder** devrelerini oluşturdum ve 4-bitlik iki ikilik (binary) sayıyı toplayan bir simülatör geliştirdim.

## Nasıl Çalıştırılır?
1. Bilgisayarda **Python 3** kurulu olmalıdır.
2. `src/` klasörü içindeki `full_adder_simulator.py` dosyasını indirin.
3. Terminal veya komut istemcisini (CMD) dosyanın bulunduğu klasörde açıp şu komutu çalıştırın:
   `python full_adder_simulator.py`

## Algoritmik Mantık
1. **Mantık Kapıları:** En alt katmanda `0` ve `1` değerleriyle çalışan temel lojik kapı fonksiyonları tanımlanır.
2. **Half Adder ve Full Adder:** İki biti toplayan Half Adder devresi yazılır; ardından elde girişini (`carry_in`) de hesaba katan Full Adder devresi iki Half Adder ve bir `OR` kapısı ile kurulur.
3. **4-Bit Toplama Döngüsü:** Kullanıcıdan alınan 4-bitlik iki ikilik sayı en sağdaki (en düşük anlamlı) bitten başlanarak sırayla Full Adder fonksiyonuna gönderilir. Her adımda üretilen elde biti (`carry_out`) bir sonraki basamağa aktarılır ve sonuç ekrana yazdırılır.

