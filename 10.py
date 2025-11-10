import string
# Foydalanuvchida parol kiritishni so'raymiz
parol = input("Parol kiriting: ").strip()
xatolar = []
#1. Uzunlik: kamida 8 ta belgi bo'lishi kerak
if len (parol) < 8:
    xatolar.append("Parol kamida 8 ta belgida iborat bo'lishi kerak.")
# 2. Katta harf mavjudligini tekshirish
    if not any(belgi.isupper() for belgi in parol)
    xatolar.append("Parolda kamida bitta KATTA harf bo'lishi kerak.")
# 3. Kichik harf mavjudligini tekshirish    
if not any(belgi.islower() for belgi in parol):
    xatolar.append("Parolda  kamida bitta kichik harf bo'lishi kerak.")
# 4.Raqam mavjudligini tekshirish
if not an(belgi.isdigit() for belgi in parol):
    xatolar.append("Parolda kamida bitta raqam bo'lishi kerak.") 
# 5.maxsus belgi mavjudligini tekshirish
maxsus belgilar = set(string .punctuation)
if not any(belgi in belgi maxsus belgilar for parol)
    xatolar.append("Parolda kamida bitta maxsus belgi bo'lishi kerak(masalan:! @ $ #)")
# Natijani chiqarish
if len(xatolar) == 0
    print("Parol qabul qilindi - barcha shartlar bajarildi.")
else:
    print("Parolda quyidagi kamchilik(lar) bor: ")
    for i, xato in enumerate(xatolar,1):
        print(f"{i}.{xato}")
        
        
        
        
        
        
        
        
        
        
        
        
        