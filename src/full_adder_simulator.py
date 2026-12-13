"""
Bursa Teknik Üniversitesi - Bilgisayar Mühendisliği
BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi
1. Grup: Sayısal Mantık ve Aritmetik Devreler (4-Bit Full Adder Simülatörü)
"""

# ==============================================================================
# 1. TEMEL MANTIK KAPILARI (LOGIC GATES)
# ==============================================================================

def gate_not(a: int) -> int:
    """
    NOT (DEĞİL) Kapısı: Giriş 1 ise 0, 0 ise 1 döndürür.
    """
    return 1 if a == 0 else 0


def gate_and(a: int, b: int) -> int:
    """
    AND (VE) Kapısı: Her iki giriş de 1 ise 1, diğer durumlarda 0 döndürür.
    """
    return 1 if (a == 1 and b == 1) else 0


def gate_or(a: int, b: int) -> int:
    """
    OR (VEYA) Kapısı: Girişlerden en az biri 1 ise 1, ikisi de 0 ise 0 döndürür.
    """
    return 1 if (a == 1 or b == 1) else 0


def gate_xor(a: int, b: int) -> int:
    """
    XOR (ÖZEL VEYA) Kapısı: Girişler birbirinden farklıysa 1, aynıysa 0 döndürür.
    Temel kapılar cinsinden ifadesi: (A AND NOT B) OR (NOT A AND B)
    """
    part1 = gate_and(a, gate_not(b))
    part2 = gate_and(gate_not(a), b)
    return gate_or(part1, part2)


# ==============================================================================
# 2. TOPLAYICI DEVRELER (HALF ADDER & FULL ADDER)
# ==============================================================================

def half_adder(a: int, b: int) -> tuple[int, int]:
    """
    Yarı Toplayıcı (Half Adder):
    İki adet 1-bitlik sayıyı toplar. Elde girişi (Carry-In) yoktur.
    - Toplam (Sum) = A XOR B
    - Elde (Carry) = A AND B
    Dönüş: (sum_bit, carry_bit)
    """
    sum_bit = gate_xor(a, b)
    carry_bit = gate_and(a, b)
    return sum_bit, carry_bit


def full_adder(a: int, b: int, cin: int) -> tuple[int, int]:
    """
    Tam Toplayıcı (Full Adder):
    İki adet 1-bitlik sayıyı (a, b) ve bir önceki basamaktan gelen eldeyi (cin) toplar.
    İki adet Half Adder ve bir adet OR kapısı birleştirilerek kurulur.
    - İlk Half Adder: a ve b'yi toplar -> (s1, c1)
    - İkinci Half Adder: s1 ve cin'i toplar -> (sum_out, c2)
    - Çıkış Eldesi (cout): c1 OR c2
    Dönüş: (sum_out, cout)
    """
    s1, c1 = half_adder(a, b)
    sum_out, c2 = half_adder(s1, cin)
    cout = gate_or(c1, c2)
    return sum_out, cout


# ==============================================================================
# 3. GİRDİ DOĞRULAMA VE 4-BİT RIPPLE-CARRY SİMÜLATÖRÜ
# ==============================================================================

def validate_4bit_binary(bin_str: str) -> bool:
    """
    Kullanıcının girdiği metnin tam olarak 4 karakterli ve sadece '0' ile '1'
    rakamlarından oluşan geçerli bir ikilik sayı olup olmadığını kontrol eder.
    """
    if len(bin_str) != 4:
        return False
    for char in bin_str:
        if char not in ('0', '1'):
            return False
    return True


def ripple_carry_adder_4bit(bin_a: str, bin_b: str) -> tuple[str, int]:
    """
    4-Bit Dalgalı Elde Toplayıcı (4-Bit Ripple-Carry Adder):
    İki 4-bitlik ikilik sayıyı hazır '+' operatörü kullanmadan, sağdan sola
    (LSB'den MSB'ye) doğru full_adder devresine sokarak toplar.
    """
    carry = 0  # Başlangıçta elde girişi (Cin) 0'dır
    result_bits = ['0', '0', '0', '0']

    print("\n" + "=" * 68)
    print(f"4-BİT TAM TOPLAYICI (FULL ADDER) ADIM ADIM SİMÜLASYON")
    print("=" * 68)
    print(f"{'Basamak':<12} | {'Bit A':<6} | {'Bit B':<6} | {'Cin':<5} || {'Toplam (S)':<10} | {'Cout (Elde)':<11}")
    print("-" * 68)

    # Sağdan sola doğru indeksler: 3 (en anlamsız bit - LSB), 2, 1, 0 (en anlamlı bit - MSB)
    for i in range(3, -1, -1):
        bit_a = int(bin_a[i])
        bit_b = int(bin_b[i])
        cin_current = carry

        # Tam toplayıcı devresini çalıştır
        sum_bit, carry = full_adder(bit_a, bit_b, cin_current)
        result_bits[i] = str(sum_bit)

        bit_position = 3 - i  # 0. bit (2^0), 1. bit (2^1), 2. bit (2^2), 3. bit (2^3)
        print(f"2^{bit_position} (Bit {bit_position})  |   {bit_a:<4} |   {bit_b:<4} |   {cin_current:<3} ||     {sum_bit:<6} |      {carry:<6}")

    print("-" * 68)
    result_4bit = "".join(result_bits)
    return result_4bit, carry


def binary_to_decimal_manual(bin_str: str) -> int:
    """
    Sonucun onluk (decimal) karşılığını doğrulama amaçlı hesaplar.
    """
    decimal_val = 0
    power = len(bin_str) - 1
    for bit in bin_str:
        if bit == '1':
            decimal_val += (2 ** power)
        power -= 1
    return decimal_val


def main():
    """
    Ana program döngüsü: Kullanıcıdan iki adet 4-bit ikilik sayı alır,
    simülasyonu çalıştırır ve sonuçları ekrana raporlar.
    """
    print("*" * 68)
    print("  SANAL MANTIK KAPILARI İLE 4-BİT FULL ADDER SİMÜLATÖRÜ")
    print("*" * 68)
    print("Not: Lütfen 4 haneli ikilik (binary) sayılar giriniz (Örn: 1011).\n")

    while True:
        num1 = input("1. Sayıyı giriniz (4-bit binary): ").strip()
        if validate_4bit_binary(num1):
            break
        print("[HATA] Geçersiz giriş! Lütfen sadece 0 ve 1'den oluşan 4 haneli bir sayı girin.\n")

    while True:
        num2 = input("2. Sayıyı giriniz (4-bit binary): ").strip()
        if validate_4bit_binary(num2):
            break
        print("[HATA] Geçersiz giriş! Lütfen sadece 0 ve 1'den oluşan 4 haneli bir sayı girin.\n")

    # 4-bit toplama simülasyonunu başlat
    sum_4bit, final_carry = ripple_carry_adder_4bit(num1, num2)

    # Taşma (Overflow) biti dahil 5-bit tam sonuç
    full_5bit_result = f"{final_carry}{sum_4bit}"

    # Onluk tabanda kontrol değerleri
    dec_a = binary_to_decimal_manual(num1)
    dec_b = binary_to_decimal_manual(num2)
    dec_total = binary_to_decimal_manual(full_5bit_result)

    print("\nSONUÇ RAPORU:")
    print(f"  Giriş A               : {num1} (Onluk: {dec_a})")
    print(f"  Giriş B               : {num2} (Onluk: {dec_b})")
    print(f"  4-Bit Toplam Çıkışı   : {sum_4bit}")
    print(f"  Nihai Elde (Cout/Taşma): {final_carry} {'(TAŞMA / OVERFLOW VAR!)' if final_carry == 1 else '(Taşma Yok)'}")
    print(f"  Tam Sonuç (5-Bit)     : {full_5bit_result} (Onluk: {dec_a} + {dec_b} = {dec_total})")
    print("=" * 68)


if __name__ == "__main__":
    main()
