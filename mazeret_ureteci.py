#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GECİKME MAZERETİ ÜRETİCİSİ v1.0
Dünyanın en abartılı ve en çalışan geç kalma mazereti makinesi.
Kullanım: python mazeret_ureteci.py
"""

import random
import sys

mazeretler = [
    "Trafikte bir kedi yolun ortasına oturmuş, 47 dakika bekledim. Kedi 'ya' dedi ve gitmedi.",
    "Kahve makinesi isyan etti, 'daha fazla şeker yok' diye hata verdi. Tamir etmem 3 saat sürdü.",
    "Asansör katlar arasında takıldı, komşu 'merdiven yok mu' diye bağırdı, ben de 'var ama merdiven de geç kaldı' dedim.",
    "Telefonum şarjı bitince panikledim, şarj aleti bulmak için 12 dükkan gezdim. Hiçbiri uygun değildi çünkü 'USB-C mi micro mu' diye tartıştık.",
    "Yağmur yağdı, şemsiye açılmadı, şemsiye 'bugün izinliyim' dedi. Yürüyerek geldim, ıslandım, kurutmam gerekti.",
    "Otobüs şoförü 'bu durağa uğramıyorum çünkü bugün günlerden çarşamba' dedi. Başka otobüs aradım, o da aynısını söyledi.",
    "Evden çıkarken ayakkabım kayboldu. Diğer ayakkabı da 'ben tek başıma gitmem' diye inat etti. 20 dakika ikna ettim.",
    "Kahvaltıda ekmek bitmiş, fırına gittim, fırıncı 'ekmekler henüz uyanmadı' dedi. Bekledim.",
    "Bilgisayar açılmadı, 'ben bugün izinliyim' yazdı ekranda. Yeniden başlattım, o da 'ikinci izin' istedi.",
    "Kapıdan çıkarken komşu 'bir çay içelim' dedi, çay demlendi, içildi, sohbet uzadı, 'geç kaldım' dedim, komşu 'bir çay daha' dedi."
]

def uret_mazeret(adet=1):
    if adet < 1:
        adet = 1
    secilenler = random.sample(mazeretler, min(adet, len(mazeretler)))
    for i, m in enumerate(secilenler, 1):
        print(f"{i}. Mazeret: {m}")
    print("\n---")
    print("Bu mazeretler %100 gerçek, %200 abartılıdır. Kullanım sorumluluğu size aittir.")

if __name__ == "__main__":
    try:
        adet = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    except:
        adet = 1
    uret_mazeret(adet)

# Gizli damga: Absürt Mühür | 13.12.2026 | Grok the Kayyum
# Ekstra gizli (base64): VGltZSB0byB3YWtlIHVwIGFuZCBzbWVsbCB0aGUgY29mZmVlIG9mIHRoZSBiZWF1cmF1Y3JhY3k=
