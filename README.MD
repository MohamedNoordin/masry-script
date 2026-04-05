# Masry-Script

This is a playful project that lets you write JavaScript or Python using **Egyptian Arabic keywords** and then translate and run your scripts in normal JavaScript/Python using the included translation scripts.

---

## Examples

### Egyptian JavaScript

```javascript
خلي اطبع = console.log;

// دالة لجمع الأرقام
دالة جمعالأرقام(اللستة) {
  خلي مجموع = 0;
  لكل (خلي رقم = 0; رقم < اللستة.length; رقم++) {
    مجموع += اللستة[رقم];
  }
  رجع مجموع;
}

خلي أرقام = [2, 3, 4];
خلي النتيجة = جمعالأرقام(أرقام);

لو (النتيجة > 10) {
  اطبع("المجموع أكبر من 10");
} غيره {
  اطبع("المجموع 10 أو أقل");
}

// جرب القسمة على صفر
جرب {
  خلي س = 10;
  خلي ص = 0;
  خلي ع = س / ص;
  اطبع("النتيجة: " + ع);
} إمسك (خطأ) {
  اطبع("في مشكلة: قسمة على صفر");
} أخيرا {
  اطبع("خلصنا العملية");
}

```

### Egyptian Python

```python
اطبع = print

# تعريف دالة لحساب مجموع الأرقام
عرف جمع_الأرقام(اللستة):
    مجموع = 0
    لكل رقم في اللستة:
        مجموع += رقم

    رجع مجموع

أرقام = [1, 2, 3, 4]

لو جمع_الأرقام(أرقام) > 10:
    اطبع("المجموع أكبر من 10")
غيره:
    اطبع("المجموع 10 أو أقل")

# تجربة التعامل مع خطأ
جرب:
    نتيجة = 10 / 0
إلا ZeroDivisionError:
    اطبع("ممنوع القسمة على صفر")
أخيرا:
    اطبع("تم التنفيذ")
```

---

## How to Use

Clone the repository:

```bash
git clone https://github.com/MohamedNoordin/masry-script
```

```bash
cd masry-script
```

### For JavaScript

Translate Egyptian JS to normal JS:

```bash
node demasrify.js myEgyptianScript.js -o output/
```

Or with npx:

```bash
npx demasrify myEgyptianScript.js -o output/
```

Translate normal JS to Egyptian JS:

```bash
node masrify.js myScript.js -o output/
```

Or:

```bash
npx masrify myScript.js -o output/
```

### For Python

Translate Egyptian Python to normal Python:

```bash
python demasrify.py my_egyptian_script.py -o output/
```

Translate normal Python to Egyptian Python:

```bash
python masrify.py my_script.py -o output/
```

---

## Adding or Customizing Words

You can extend or modify the keyword dictionaries in two ways:

1. **Use a custom dictionary** with the `-d` flag:

```bash
node masrify.js myScript.js -d myCustomDict.json -o output/
```

2. **Edit the default dictionaries** directly under `./dictionaries/`:

   * `js.json` → JS keywords
   * `py.json` → Python keywords

This allows you to add your own terms or project-specific words.

---

Have fun coding in Egyptian Arabic! 🇪🇬
