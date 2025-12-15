def binary_search(data_list, target):
    """
    تنفذ خوارزمية البحث الثنائي على قائمة مرتبة.

    :param data_list: القائمة المرتبة للبحث فيها.
    :param target: العنصر المراد البحث عنه.
    :return: مؤشر العنصر إذا وجد، أو -1 إذا لم يوجد.
    """
    # 1. تحديد مؤشري البداية والنهاية
    low = 0
    high = len(data_list) - 1

    # استمرار البحث طالما أن البداية لا تتجاوز النهاية
    while low <= high:
        # 2. حساب مؤشر المنتصف
        mid = (low + high) // 2

        # 3. المقارنة
        if data_list[mid] == target:
            # تم إيجاد العنصر
            return mid

        elif data_list[mid] < target:
            # العنصر المستهدف أكبر، نركز على النصف الأيمن
            low = mid + 1

        else: # data_list[mid] > target
            # العنصر المستهدف أصغر، نركز على النصف الأيسر
            high = mid - 1

    # إذا انتهت الحلقة دون العثور على العنصر
    return -1

# --- مثال للتطبيق ---
products = [10, 25, 40, 55, 70, 85, 100, 115] # قائمة أسعار مرتبة
target_price_1 = 70
target_price_2 = 50

# البحث الأول
result_1 = binary_search(products, target_price_1)

# البحث الثاني
result_2 = binary_search(products, target_price_2)

# عرض النتيجة
print(f"القائمة: {products}")
print("---------------------------------")
if result_1 != -1:
    print(f"تم العثور على العنصر {target_price_1} عند المؤشر: {result_1}")
else:
    print(f"لم يتم العثور على العنصر {target_price_1}")

print("---------------------------------")
if result_2 != -1:
    print(f"تم العثور على العنصر {target_price_2} عند المؤشر: {result_2}")
else:
    print(f"لم يتم العثور على العنصر {target_price_2}")