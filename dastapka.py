# Yetkazib berish narxi dasturi

def yetkazish_narxi(summa, masofa):
    """Yetkazib berish narxini hisoblash."""
    if masofa < 0:
        return "Masofa noto'g'ri"
    if summa >= 200_000:
        return 0
    if masofa <= 5:
        return 10_000
    return 20_000


def asosiy():   
    """Foydalanuvchidan ma'lumot olish va natijani chiqarish."""
    print("=" * 45)
    print("   YETKAZIB BERISH NARXINI HISOBLASH")
    print("=" * 45)

    summa = float(input("Buyurtma summasi (so'm): "))
    masofa = float(input("Masofa (km):             "))

    natija = yetkazish_narxi(summa, masofa)

    print("-" * 45)
    if isinstance(natija, str):
        print(f"⚠  {natija}")
    elif natija == 0:
        print(f"✅ Yetkazish BEPUL (buyurtma >= 200 000 so'm)")
    else:
        print(f"🚚 Yetkazish narxi: {natija:,.0f} so'm")
    print("-" * 45)


# ——— Chegara sinovlari ———
def testlar():
    print("\n" + "=" * 45)
    print("   CHEGARA SINOVLARI")
    print("=" * 45)

    testlar = [
        # (summa, masofa, kutilgan_natija, izoh)
        (200_000,  3,  0,                  "200 000 so'm, 3 km  → bepul"),
        (200_000,  7,  0,                  "200 000 so'm, 7 km  → bepul"),
        (199_000,  3,  10_000,             "199 000 so'm, 3 km  → 10 000"),
        (199_000,  7,  20_000,             "199 000 so'm, 7 km  → 20 000"),
        (199_000,  5,  10_000,             "199 000 so'm, 5 km  → 10 000 (chegara)"),
        (250_000,  5,  0,                  "250 000 so'm, 5 km  → bepul"),
        (100_000, -2,  "Masofa noto'g'ri", "100 000 so'm, -2 km → xato"),
    ]

    hammasi_otdi = True
    for summa, masofa, kutilgan, izoh in testlar:
        natija = yetkazish_narxi(summa, masofa)
        holat = "✅" if natija == kutilgan else "❌"
        if natija != kutilgan:
            hammasi_otdi = False
        print(f"  {holat} {izoh}")
        if natija != kutilgan:
            print(f"       Kutilgan: {kutilgan}, Olingan: {natija}")

    print("-" * 45)
    if hammasi_otdi:
        print("🎉 Barcha testlar muvaffaqiyatli o'tdi!")
    else:
        print("⚠  Ba'zi testlar MUVAFFAQIYATSIZ!")
    print()


if __name__ == "__main__":
    testlar()
    asosiy()
