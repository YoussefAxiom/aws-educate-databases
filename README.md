# AWS Educate Databases — normalising a flat table to 3NF

## English

**Course:** AWS Educate Getting Started with Databases (badge, December 2026).

**What was built:** A migration that takes one flat orders table and normalises it into customers, products, orders and order_lines, then proves the normalised schema returns the same order totals as the flat one.

**How to run it:**
```bash
python3 -m unittest -v   (or python3 normalise.py to print both totals)
```

**What was tested:** 4 unit tests: totals match, no duplicate customers, products deduplicated, order lines linked. All passing.

## العربية

**الكورس:** AWS Educate — Getting Started with Databases (بادج، ديسمبر ٢٠٢٦).

**اللي اتبني:** ترحيل بياخد جدول أوردرات مسطّح ويطبّعه لـcustomers وproducts وorders وorder_lines، وبعدها يثبت إن السكيما المطبّعة بترجع نفس الإجماليات.

**طريقة التشغيل:**
```bash
شغّل python3 -m unittest -v
```

**اللي اتجرب:** ٤ اختبارات: تطابق الإجماليات، مفيش عملاء مكررين، المنتجات اتشالت تكرارها، وسطور الأوردر مربوطة. كلها ناجحة.
