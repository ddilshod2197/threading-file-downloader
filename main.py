import threading
import time
import random

# Foydalanuvchi uchun yuklash funksiyasi
def yuklash(fayl_ismi):
    print(f"Fayl {fayl_ismi} yuklanmoqda...")
    time.sleep(random.randint(2, 5))  # Foydalanuvchi uchun yuklash davomiyligi
    print(f"Fayl {fayl_ismi} yuklangan.")

# Threading yordamida bir vaqtda 5 ta fayl yuklanishini simulyatsiya qilish uchun funksiya
def yuklash_simulyatsiyasi():
    fayl_ismolari = ["fayl1.txt", "fayl2.txt", "fayl3.txt", "fayl4.txt", "fayl5.txt"]
    threadlar = []

    # Har bir fayl uchun yangi thread yaratib, yuklash funksiyasini boshlash
    for fayl_ismi in fayl_ismolari:
        thread = threading.Thread(target=yuklash, args=(fayl_ismi,))
        threadlar.append(thread)
        thread.start()

    # Har bir thread tugaganini kutish
    for thread in threadlar:
        thread.join()

# Yuklash simulyatsiyasini boshlash
yuklash_simulyatsiyasi()
```

Kodda quyidagilar qo'llangan:

1. `threading` moduli yordamida threading yordamida bir vaqtda 5 ta fayl yuklanishini simulyatsiya qilish uchun funksiya yaratildi.
2. `yuklash` funksiyasi foydalanuvchi uchun yuklash davomiyligini simulyatsiya qiladi.
3. `yuklash_simulyatsiyasi` funksiyasi har bir fayl uchun yangi thread yaratib, yuklash funksiyasini boshlash uchun ishlatildi.
4. Har bir thread tugaganini kutish uchun `thread.join()` metodi ishlatildi.
