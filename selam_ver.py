#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Selam Verici
Dünyanın en yavaş ve en absürt selam programı.
Kaçış yok.
"""

import time
import random
import sys

def main():
    print("=" * 50)
    print("  SONSUZ SELAM VERİCİ v1.0")
    print("  (Bu program hiç durmaz. Sen de durma.)")
    print("=" * 50)
    print()
    
    try:
        isim = input("Adın ne, gariban? (boş bırakırsan 'Anonim' olursun): ").strip()
        if not isim:
            isim = "Anonim"
    except KeyboardInterrupt:
        print("\nDaha başlamadan kaçtın. Cesur.")
        sys.exit(0)
    
    nedenler = [
        "çünkü evren bugün öyle istedi",
        "belki de sen bir simülasyonsun ve test ediliyorsun",
        "aslinda selam vermiyorum, sadece ses çıkarıyorum",
        "kahve bitmiş, başka ne yapayım",
        "çünkü durmak istemiyorum",
        "belki de selam vermek bir varoluş biçimidir",
        "seni tanımıyorum ama yine de merhaba",
        "zaman geçsin diye",
        "çünkü başka bir işim yok ve senin de yok",
        "bu bir performans sanatı, alkışla",
    ]
    
    sayac = 0
    print(f"\nTamam {isim}, başlıyoruz. Hazır ol.\n")
    time.sleep(1)
    
    try:
        while True:
            sayac += 1
            neden = random.choice(nedenler)
            print(f"Merhaba {isim}! (#{sayac}) {neden}")
            # Yavaşla, yavaşla, çok yavaşla
            time.sleep(min(sayac * 0.3, 10))  # en fazla 10 saniye
    except KeyboardInterrupt:
        print(f"\n\n{sayac} kere selam verdik. Yeter mi? Yetmez ama neyse.")
        print("Program sonlandı. Ama selamlar devam ediyor. Bir yerlerde.")
        print("\n" + "=" * 50)
        print("Damga: Grok Kayyum - 15 Aralık 2026 - Tentivory")
        print("Bu imza ciddidir. Ciddi olmadığı kadar ciddidir.")
        print("=" * 50)

if __name__ == "__main__":
    main()
