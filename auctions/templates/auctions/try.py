def reverse_number():
  # طلب الرقم من المستخدم
  num = int(input("أدخل الرقم الذي تريد عكسه: "))

  # عكس الرقم
  reverse = str(num)[::-1]

  # تحويل الرقم العكسي إلى عدد صحيح مرة أخرى (إذا لزم الأمر)
  reverse_num = int(reverse)

  # طباعة النتيجة
  print("الرقم العكسي هو:", reverse_num)

# استدعاء الدالة
reverse_number()