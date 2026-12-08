\# اليوم 2 — 2026-12-08



> \*\*الحالة:\*\* مكتمل ✅

> \*\*الوقت الفعلي:\*\* \~2.5 ساعة

> \*\*الـ commits:\*\* `beb6ddf` (Day 2: complete 5 exercises)



\---



\## 🎯 ما أنجزته اليوم



| المجال | المهارة | الحالة |

|---|---|---|

| Git | إنشاء فرع `day-2` والعمل عليه | ✅ |

| Git | دمج الفرع في `main` (Fast-forward) | ✅ |

| Git | حل تعارض دمج (merge conflict) | ✅ |

| Git | حماية البريد + تحديث `user.email` | ✅ |

| Python | القوائم: index, slice, append, len | ✅ |

| Python | `for` + `range` + التكرار المباشر | ✅ |

| Python | `while` + `break` | ✅ |

| Python | 5 تمارين عملية | ✅ |

| Math | 3Blue1Brown — Chapter 1: Vectors | ✅ |

| Tooling | commit + push ناجح | ✅ |



\---



\## 🧠 درس Git — الفروع (Branches) والدمج (Merge)



\### ما هو الفرع؟



الفرع = \*\*نسخة منفصلة من مشروعك\*\*، تعمل عليها دون التأثير على `main`.




\### الأوامر التي استخدمتها



| الأمر | المعنى |

|---|---|

| `git checkout -b day-2` | أنشئ فرع `day-2` وانتقل إليه |

| `git checkout main` | عد إلى الفرع الرئيسي |

| `git merge day-2` | ادمج تغييرات `day-2` في `main` |

| `git branch -D day-2` | احذف الفرع (حتى لو لم يُدمج) |



\### أنواع الدمج



| النوع | متى يحدث؟ |

|---|---|

| \*\*Fast-forward\*\* | `main` لم يتغير منذ تفرّع `day-2` → نقل مباشر |

| \*\*Merge commit\*\* | `main` تغيّر → دمج حقيقي مع commit |

| \*\*Conflict\*\* | نفس الملف عُدّل في الفرعين → تحتاج حلاً يدويًا |



\*\*ما حدث معي:\*\* في المحاولة الأولى، عدت إلى `main` وأنشأت `exercises\_day2.py` من جديد — فحدث \*\*CONFLICT (add/add)\*\*. حللته بـ:

```powershell

git merge --abort              # ألغِ الدمج الفاشل

git reset --hard HEAD\~1        # ارجع لآخر commit سليم

git branch -D day-2            # احذف الفرع القديم


🐍 درس Python — القوائم (Lists)

الأساسيات

python



fruits = \["apple", "banana", "cherry"]

numbers = \[10, 20, 30, 40]

mixed = \[1, "hello", 3.14, True]

empty = \[]



Indexing (الوصول)

python



fruits\[0]     # "apple"  ← الفهرس يبدأ من 0

fruits\[-1]    # "cherry" ← سالب = من النهاية

len(fruits)   # 3



🔴 Slicing — أهم درس

python



\[10, 20, 30, 40]\[1:3]   # \[20, 30] ← عنصران، لا ثلاثة!



القاعدة الذهبية: \[a:b] = من a حتى b دون b.



&#x20;   طول الناتج = b - a.



&#x20;   \[1:3] = 3 - 1 = عنصران.



&#x20;   \[:3] = من البداية حتى index 2.



&#x20;   \[2:] = من index 2 حتى النهاية.



&#x20;   \[::2] = كل عنصر ثانٍ.



الطرق الشائعة

python



fruits.append("mango")      # أضف في النهاية

fruits.insert(1, "orange")  # أضف في موضع محدد

fruits.remove("banana")     # احذف بالقيمة

fruits.pop()                # احذف وأرجع الأخير

fruits.sort()               # رتب (in-place)

sorted(fruits)              # أرجع نسخة مرتبة



🔁 درس Python — الحلقات (Loops)

for — كرّر على عناصر

python



\# الطريقة الأنيقة (Pythonic)

for fruit in fruits:

&#x20;   print(fruit)



\# مع رقم العنصر

for i, fruit in enumerate(fruits):

&#x20;   print(f"{i}: {fruit}")



\# مع range

for i in range(5):        # 0, 1, 2, 3, 4

&#x20;   print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5

&#x20;   print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8

&#x20;   print(i)



while — كرّر طالما الشرط صحيح

python



count = 10

while count >= 1:

&#x20;   print(count)

&#x20;   count -= 1



⚠️ خطر: إن لم يتغير الشرط، حلقة لا نهائية.

break و continue

python



for i in range(10):

&#x20;   if i == 5:

&#x20;       break         # أوقف الحلقة



for i in range(5):

&#x20;   if i == 2:

&#x20;       continue      # تخطَّ هذه الدورة

&#x20;   print(i)



متى for ومتى while؟

for	while

تعرف عدد التكرارات	تعرف الشرط لا العدد

تكرار على قائمة	انتظار حدث (كلمة مرور، رد API)

💻 تمارين اليوم الخمسة

تمرين 1: مجموع القائمة

python



numbers = \[10, 25, 30, 45, 15]

total = 0

for n in numbers:

&#x20;   total += n

print(f"Total: {total}")    # Total: 125



تحسين: الأفضل التكرار المباشر for n in numbers بدل for i in range(len(numbers)): numbers\[i] — أبسط وأسرع.

تمرين 2: العد التنازلي

python



count = 10

while count >= 1:

&#x20;   print(count)

&#x20;   count -= 1

print("Happy New Year!")



تمرين 3: أكبر قيمة (بدون max())

python



scores = \[78, 92, 65, 88, 95, 71]

max\_score = scores\[0]      # ← ابدأ من أول عنصر، لا من 0

for s in scores:

&#x20;   if s > max\_score:

&#x20;       max\_score = s

print(f"Max score: {max\_score}")



لماذا max\_score = scores\[0] وليس 0؟

لو كانت القائمة \[-5, -10, -3]، البداية بـ 0 ستعطي 0 خطأً. البداية من أول عنصر دائمًا صحيحة.

تمرين 4: الخصم 10%

python



prices = \[100, 250, 80, 120]

discounted = \[]

for p in prices:

&#x20;   discounted.append(p \* 0.90)

print(discounted)    # \[90.0, 225.0, 72.0, 108.0]



تحسين: discounted = \[p \* 0.90 for p in prices] (list comprehension — ستتعلمها لاحقًا).

تمرين 5: كلمة المرور (3 محاولات)

python



attempt = 0

while attempt < 3:

&#x20;   password = input("Enter your password: ")

&#x20;   if password == "python123":

&#x20;       print("Welcome!")

&#x20;       break

&#x20;   else:

&#x20;       print("Password incorrect, try again.")

&#x20;       attempt += 1



if attempt >= 3:

&#x20;   print("Account locked.")



لماذا if attempt >= 3 بعد الحلقة؟

لأن break يخرج من الحلقة دون الوصول لـ 3. لو وصل 3، يعني أنه لم ينجح. هذا تفكير حافة (edge case) — مهارة ممتازة.

❌ الأخطاء التي وقعت فيها اليوم (مهم للمراجعة)

الأخطاء التقنية (Git)

\#	الخطأ	السبب	الصحيح

1	git checkout -b day -2	مسافة زائدة بين day و -2	git checkout -b day-2

2	git check -b day-2	نسيان out	git checkout -b day-2

3	إنشاء exercises\_day2.py على main بعد أن أنشأته على day-2	تنفيذ أمر بلا تفكير في الفرع الحالي	تحقق بـ git branch قبل أي إنشاء ملف

4	Merge conflict	تكرار الملف في فرعين	git merge --abort ثم reset --hard HEAD\~1

5	Push مرفوض (GH007)	لم أحدّث user.email بعد تفعيل حماية البريد	git config --global user.email "...@users.noreply.github.com"

6	Could not resolve host: github.com	انقطاع شبكة مؤقت	إعادة المحاولة بعد ثوانٍ

الأخطاء اللغوية (English)

كتبت	الصحيح

attemp	attempt

Passord	Password

Enter You password	Enter your password



الدرس: خطأ إملائي في اسم متغير = NameError وقت التشغيل. خطأ في نص = يظهر للمستخدم النهائي.

أخطاء في كتابة الكود

\#	الخطأ	المشكلة	الحل

1	sum = 0	يُخفي دالة sum() المدمجة	total = 0

2	max = 0	يُخفي max() + يفشل مع السوالب	max\_score = scores\[0]

3	for i in range(len(numbers)): sum += numbers\[i]	معقد بلا داعٍ	for n in numbers: total += n

4	ظننت \[1:3] = 3 عناصر	فهم خاطئ للتقطيع	\[1:3] = عنصران (b - a)

📐 درس الرياضيات — 3Blue1Brown: Chapter 1 (Vectors)



&#x20;   الفيديو: "Vectors, what even are they?" — Essence of Linear Algebra, Chapter 1

&#x20;   المدة: 9 دقائق

&#x20;   المستوى: تمهيدي



🎯 السؤال المركزي



ما هو المتجه (Vector)؟ الإجابة ثلاثة تعريفات، وكلها صحيحة. المفتاح: تعلّم الربط بينها.

1️⃣ التعريف الفيزيائي — سهم في الفضاء



المتجه = سهم له:



&#x20;   اتجاه (direction): إلى أين يشير.



&#x20;   طول (magnitude): كم يبلغ طوله.



مثال: الرياح الشمالية بسرعة 10 كم/س = متجه يشير شمالًا بطول 10.



⚠️ في الفيزياء، موقع البداية قد يهم (سهمان في مكانين مختلفين قد يمثلان قوتين مختلفتين).

2️⃣ التعريف البرمجي — قائمة أرقام



المتجه = قائمة أرقام مرتبة.

text



\[3, 4]          ← متجه ثنائي الأبعاد

\[1, 2, 3]       ← ثلاثي

\[0.5, -1.2, 3.7, 0.0]



هذا بالضبط ما ستستخدمه في AI: صورة = متجه أرقام، جملة = متجه أرقام، مستخدم = متجه خصائص.

python



import numpy as np

v = np.array(\[3, 4])



3️⃣ التعريف الرياضي — العنصر المجرد



في الرياضيات، المتجه = عنصر في فضاء رياضي، يمكن جمعه وضربه برقم. لا يهم شكله.



الهدف: كل ما نبنيه لاحقًا (مصفوفات، تحويلات، شبكات عصبية) مبني على هذين العمليتين:



&#x20;   الجمع (Vector Addition)



&#x20;   الضرب القياسي (Scalar Multiplication)



➕ عملية الجمع — Tip-to-Tail



مثال:

text



v = \[3, 1]     ← سهم من (0,0) إلى (3,1)

w = \[1, 2]     ← سهم من (0,0) إلى (1,2)

v + w = \[4, 3] ← سهم من (0,0) إلى (4,3)



التفسير الهندسي:



&#x20;   ارسم v من نقطة البداية.



&#x20;   ارسم w من نهاية v (وليس من الأصل) — هذا هو "Tip-to-Tail".



&#x20;   السهم من البداية إلى نهاية w = v + w.



الفكرة: الجمع = تتابع الحركات. امشِ بـ v، ثم بـ w — أين تصل؟ = v + w.

✖️ عملية الضرب القياسي (Scalar Multiplication)



Scalar = رقم عادي (ليس متجهًا).

text



2 \* \[3, 1] = \[6, 2]       ← سهم أطول، نفس الاتجاه

0.5 \* \[3, 1] = \[1.5, 0.5] ← نصف الطول

\-1 \* \[3, 1] = \[-3, -1]    ← عكس الاتجاه



التفسير:



&#x20;   الرقم الموجب > 1: تكبير (يمد).



&#x20;   الرقم بين 0 و 1: تصغير (يقلص).



&#x20;   الرقم السالب: عكس الاتجاه.



&#x20;   الصفر: متجه صفر (نقطة واحدة).



الفكرة: الضرب القياسي = تغيير طول المتجه، دون تغيير اتجاهه (إلا بالسالب).

🤔 لماذا هناك ثلاثة تعريفات؟



لأنها ثلاثة عدسات لنفس الشيء:

العدسة	تراها كـ	تستخدمها متى

فيزياء	سهم مرئي	للحدس والفهم

برمجة	قائمة أرقام	للتنفيذ في الكود

رياضيات	عنصر مجرد	للتعميم والنظريات



في AI: نستخدم العدسة البرمجية للكود، والعدسة الفيزيائية للحدس، والعدسة الرياضية للبرهان. المهارة الحقيقية: التبديل بينها بمرونة.

🌉 لماذا هذا مهم للـ AI؟



كل شيء في AI يبدأ من متجه:

في AI	المتجه يمثل

Word Embeddings	كلمة كمتجه في فضاء 300 بُعد

Image Inputs	صورة 28×28 = متجه 784 رقمًا

User Features	مستخدم كمتجه (العمر، الدخل، النشاط...)

Gradient	اتجاه التحسين = متجه

Attention	كل كلمة تُسقط متجهًا على أخرى



الفيديو لم يكن "رياضيات تجريدية". كان أول حجر في بناء LLMs.

📝 خلاصة الدرس (5 أسطر)



&#x20;   المتجه = سهم في الفضاء = قائمة أرقام = عنصر رياضي.



&#x20;   الجمع = تتابع الحركات (Tip-to-Tail).



&#x20;   الضرب القياسي = تغيير الطول (تكبير، تصغير، عكس).



&#x20;   هاتان العمليتان هما "الذرّة" التي تُبنى منها كل شبكة عصبية.



&#x20;   الانتقال بين العدسات الثلاث = مهارة المهندس.



❓ أسئلة للمراجعة الذاتية



&#x20;   ما الفرق بين المتجه في الفيزياء والمتجه في البرمجة؟



&#x20;   احسب يدويًا: \[2, 3] + \[4, -1] = ؟



&#x20;   احسب: 3 \* \[-1, 2] = ؟



&#x20;   ماذا يحدث لمتجه عند ضربه بـ -0.5؟



&#x20;   لماذا تحتاج AI إلى المتجهات؟



(أجب في notes لاحقًا، ولا تقفز للفيديو الثاني قبل الإجابة.)

🎓 دروس اليوم (Lessons Learned)

درس 1: "توقّع، ثم نفّذ، ثم تحقق"



قبل أي أمر:



&#x20;   توقّع الناتج في ذهنك.



&#x20;   نفّذ.



&#x20;   قارن. إن اختلفا → توقف واسأل.



هذا سيقي من 80% من أخطائي.

درس 2: اقرأ الأمر قبل نسخه



git checkout -b day -2 بدل day-2 — مسافة واحدة كلفتني دقائق.

درس 3: كل خيار تفعّله له متطلب مرافق



فعّلت "حماية البريد" في GitHub → يجب فورًا تحديث user.email محليًا.

درس 4: Git يحمي عملك، لكن فقط إن احترمته



إنشاء نفس الملف في فرعين = تعارض. تحقق من الفرع الحالي قبل أي إنشاء.

درس 5: الكود يُفهم بالتجربة، لا بالقراءة



ظننت \[1:3] = 3 عناصر. لو جربت في Python، لعرفت فورًا. جرّب كل شيء.

درس 6: الأخطاء الإملائية أخطاء برمجية



attemp بدل attempt = NameError. راجع قبل الحفظ.

📅 التالي — اليوم 3

الموضوع	الهدف

Git	git log, git diff, git restore

Python	القواميس (Dictionaries) + set

Python	الدوال (def, return, parameters)

تمارين	5 تمارين على القواميس والدوال

Math	3Blue1Brown — Chapter 2: Linear combinations, span, basis

🏁 الخلاصة



اليوم 2 كان الأصعب حتى الآن — أول تعارض Git، أول حماية بريد مرفوضة، أول حلقات معقدة. تجاوزتها كلها.



النتيجة: مستودع نظيف، commit جديد، 5 تمارين تعمل، أساس جبر خطي واضح.



التقييم: 7.5/10 — التفكير المنطقي ممتاز، التنفيذ يحتاج انضباطًا.



الرسالة: عقلك يسبق يديك. امنع عقلك من الجري حتى تصل يدك.

text





\---



\## 📤 بعد الحفظ



\*\*في PowerShell:\*\*



```powershell

cd C:\\Users\\pc\\Desktop\\ai-journey

git checkout -b day-2-notes

notepad day2\_complete.md

\# الصق المحتوى واحفظ

git add day2\_complete.md

git commit -m "Day 2: complete notes + Git/Python/Linalg lesson"

git checkout main

git merge day-2-notes

git push

