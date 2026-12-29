# KUiUx

مهارة عربية لبناء واجهات تُقرأ من اليمين إلى اليسار، وسطر أوامر ببايثون يثبتها في مشروعك.

## المهم

هذا المجلد يقرأه من يكتب تخطيطا أو خطا أو لونا أو حركة لواجهة عربية، قبل أن يكتب أول سطر. فيه ست قواعد، واثنا عشر مرجعا، ومئة نمط واجهة، وثلاث صفحات عربية مبنية حتى النهاية على أربعة عروض.

**ما لا يفعله:** لا يبني الصفحة عنك، ولا يختار خطك، ولا يعطيك قالبا جاهزا. يعطيك ما تقرأه قبل أن تبني، وسبيلا تثبته به في مشروعك.

**الشيء الوحيد الذي يجب ألا تخطئ فيه:** الواجهة العربية تُصمم بالعربية أولا، لا تُصمم بالإنجليزية ثم تُقلب. القلب يقلب الشعارات والأيقونات والظلال واتجاه القراءة، وينتج صفحة تبدو مترجمة. ابدأ من `dir="rtl"` ونص عربي حقيقي، وابنِ عليها.

## التثبيت

```bash
pip install git+https://github.com/kevy6/kuiux
```

```bash
npx .
```

```bash
git clone https://github.com/kevy6/kuiux && cd kuiux && python3 -m kuiux
```

الطريق الأول والثالث يحتاجان بايثون 3.8 أو أحدث، بلا أي مكتبة خارجية. والثاني يعمل من داخل نسخة المستودع بـNode 18 أو أحدث، بلا تثبيت، وحين تُنشر الحزمة على npm يصير `npx kuiux`.

## الأوامر

### `kuiux`

يطبع الاسم، ثم سطرا يقول ما هذا المجلد، ثم الأوامر الأربعة. والشعار المصمت لا يظهر إلا حين تشغّله وحده، ولا يظهر في الأنبوب ولا في طرف أضيق من 44 عمودا، فيصير سطرا واحدا.

```
██╗  ██╗  ██╗  ██╗  ██╗   ██╗  ██╗  ██╗  ██╗
██║ ██╔╝  ██║  ██║  ╚═╝   ██║  ██║  ╚██╗██╔╝
█████╔╝   ██║  ██║  ██╗   ██║  ██║   ╚███╔╝
██╔═██╗   ██║  ██║  ██║   ██║  ██║   ██╔██╗
██║ ╚██╗  ╚█████╔╝  ██║   ╚█████╔╝  ██╔╝╚██╗
╚═╝  ╚═╝   ╚════╝   ╚═╝    ╚════╝   ╚═╝  ╚═╝

قواعد ومراجع وصفحات عربية، لبناء واجهات تُقرأ من اليمين إلى اليسار.

الأوامر
  install
      ينسخ مجلد المهارة وملف AGENTS.md إلى مشروع.
  list
      القواعد الست، وكل ملف وما يصلح له.
  fonts
      جدول الخطوط، العربية واللاتينية.
  search
      يبحث عن كلمة أو أكثر في كل ملف، ويطبع الملف والسطر.

لمزيد عن أي أمر: kuiux install --help
```

### `kuiux install [مجلد]`

ينسخ مجلد المهارة وملف `AGENTS.md` إلى المشروع، ويطبع كل مسار كتبه. يرفض أن يمس شيئا موجودا إلا بمفتاح `--force`.

```
$ kuiux install /home/you/project
نُسخ إلى /home/you/project
  webdesign-skill/CREDITS.md
  webdesign-skill/SKILL.md
  webdesign-skill/examples/arabic.html
  webdesign-skill/examples/arabic.md
  webdesign-skill/examples/hero.html
  webdesign-skill/examples/hero.md
  webdesign-skill/examples/settings.html
  webdesign-skill/examples/fonts/LICENSES.md
  webdesign-skill/examples/fonts/OFL-alexandria.txt
  webdesign-skill/examples/fonts/OFL-bricolage-grotesque.txt
  webdesign-skill/examples/fonts/OFL-ibm-plex-sans-arabic.txt
  webdesign-skill/examples/fonts/OFL-inter.txt
  webdesign-skill/examples/fonts/alexandria-700.woff2
  webdesign-skill/examples/fonts/bricolage-grotesque-300-800.woff2
  webdesign-skill/examples/fonts/ibm-plex-sans-arabic-400.woff2
  webdesign-skill/examples/fonts/ibm-plex-sans-arabic-600.woff2
  webdesign-skill/examples/fonts/inter-400-600.woff2
  webdesign-skill/references/3d.md
  webdesign-skill/references/anti-patterns.md
  webdesign-skill/references/arabic.md
  webdesign-skill/references/bilingual.md
  webdesign-skill/references/blender.md
  webdesign-skill/references/brief.md
  webdesign-skill/references/components.md
  webdesign-skill/references/fonts.md
  webdesign-skill/references/free-assets.md
  webdesign-skill/references/process.md
  webdesign-skill/references/taste.md
  webdesign-skill/references/where-to-look.md
  webdesign-skill/references/patterns/apps.md
  webdesign-skill/references/patterns/commerce.md
  webdesign-skill/references/patterns/content.md
  webdesign-skill/references/patterns/dashboards.md
  webdesign-skill/references/patterns/forms.md
  AGENTS.md

35 ملفا. ابدأ من webdesign-skill/SKILL.md.
```

وفي المرة الثانية، والملفات موجودة:

```
$ kuiux install /home/you/project
kuiux: موجود من قبل: /home/you/project/webdesign-skill
kuiux: موجود من قبل: /home/you/project/AGENTS.md
kuiux: لم يُكتب شيء. kuiux install --force يستبدلها
```

### `kuiux list`

القواعد الست، ثم كل ملف وما يصلح له، مقروءة من `SKILL.md` نفسه، فلا تبتعد عنه.

```
$ kuiux list
القواعد
  1  انظر قبل أن تبني.
  2  مسارَان: الدراسة أو إعادة الاستخدام، ولا خلط بينهما.
  3  صوّرها ثم انظر إليها.
  4  تأثير واحد، متقن.
  5  لا محتوى مُختلق.
  6  تعمل على هاتف ضعيف.

الملفات
  references/taste.md
      القواعد: المسافة، والخط، واللون، والحواف، والعمق، والحركة، والوزن،
      والمحتوى.
  references/brief.md
      المدخل: ما يُطلب، والجداول التي تحوّل شعارا واسما وموضوعا إلى لوحة ووضع
      وخطين وتخطيط وحركة.
  ...
```

### `kuiux fonts`

جدول الخطوط من `references/fonts.md`: العربية أولا، ثم اللاتينية التي تُزاوج معها.

```
$ kuiux fonts
العربية، بحسب ما تفعله بالصفحة

  Alexandria
    ما هي: هندسي عريض، ونقاط مستديرة ثقيلة، وعظام كوفية تحت سطح معاصر
    تصلح لـ: صدر الصفحة، والاسم، والأرقام عند 60 بكسل وأكثر
    تُخطئ حين: نص المتن، وكل ما تحت 16 بكسل، حيث يكلف العرض أسطرا

  Fustat
    ما هي: بلا حواف معاصر بأطراف مقطوعة قليلا بيد، وأوزان متغيرة
    تصلح لـ: العناوين ونصوص المنتج التي يجب أن تبدو دافئة لا مؤسسية
    تُخطئ حين: النص الصغير جدا في الواجهة، حيث تتلاشى الأطراف
  ...
```

### `kuiux search <كلمة>`

يبحث في كل ملف نصي في المهارة، ويطبع كل سطر فيه الكلمات كلها، بالملف والسطر.

```
$ kuiux search الحواف
SKILL.md:60: - `references/taste.md` القواعد: المسافة، والخط، واللون، والحواف، والعمق، والحركة، والوزن، والمحتوى.
references/blender.md:14: - **الحواف تحتاج شطبة.** حافة حادة تماما لا تلتقط ضوءا، فتبدو الجسم مسطحا. شطبة صغيرة (bevel) بحجم 1 إلى 2 مليمتر كافية.
references/taste.md:34: ## البطاقات والحواف والتوهج والزجاج

3 نتائج في 3 ملفات.
```

وإذا لم يجد شيئا، يخرج بالرمز 1 ويقول ذلك، فيصلح داخل سكربت:

```
$ kuiux search زوكيني
kuiux: لا سطر فيه كل هذه الكلمات: زوكيني
kuiux: kuiux list يعرض الملفات التي جرى البحث فيها
```

### النسخة الثانية، بـNode

الأوامر الأربعة نفسها، بالمخرج نفسه، بلا مكتبة واحدة. تُشغّل من نسخة المستودع:

```bash
npx . list
```

أو من الملف مباشرة:

```bash
node node/bin/kuiux.js fonts
```

والتطابق ليس وعدا، بل اختبار: `npm test` يشغّل النسختين بالأمر نفسه ويقارن المخرج حرفا بحرف ورمز الخروج وما كُتب على القرص، 295 مقارنة، وأي فرق يفشل.

```
$ npm test
تطابق تام: 295 مقارنة بين بايثون وNode، بلا فرق واحد.
```

### رموز الخروج

0 تم. 1 رفض، أو بحث لم يجد شيئا. 2 أمر غير موجود، أو مجلد غير موجود، أو مجلد المهارة غير موجود.

## ما لا يفعله

- لا يبني صفحة، ولا يصدّر HTML، ولا يختار لك خطا.
- لا يفتح المتصفح، ولا يصوّر الصفحات. التصوير جزء من العمل الذي تقرأ المهارة من أجله، لا أمرا هنا.
- لا يعمل بلا ملفات المهارة. إن شغّلته من حزمة مثبتة، فهي تحمل نسختها الخاصة؛ وإن حذفتها فسيقول لك إنها غائبة.
- لا يترجم بين العربية والإنجليزية. الملفات عربية، والكود وحده لاتيني.
- لا يعدّل مشروعك بعد التثبيت. النسخ مرة واحدة، والباقي عليك.

## الملفات

| الملف | ما فيه |
| --- | --- |
| `webdesign-skill/SKILL.md` | المدخل: القواعد الست، وترتيب العمل، وما يُقرأ بعدها. |
| `webdesign-skill/references/taste.md` | القواعد بالأرقام: المسافة، والخط، واللون، والعمق، والحركة، والعروض. |
| `webdesign-skill/references/brief.md` | ما يُطلب من صاحب المشروع، والجداول التي تحوّل الشعار والموضوع إلى قرارات. |
| `webdesign-skill/references/process.md` | حلقة العمل، وورقة تفكيك المرجع إلى أرقام. |
| `webdesign-skill/references/arabic.md` | الاتجاه، والأرقام، والخط العربي، والترخيص. |
| `webdesign-skill/references/fonts.md` | خمس عشرة عائلة عربية، وست لاتينية تُزاوج معها، وقواعد المزاوجة. |
| `webdesign-skill/references/patterns/` | مئة نمط واجهة عربية في خمسة ملفات. |
| `webdesign-skill/references/components.md` | هل ينتمي المكوّن إلى الصفحة، وكيف يُعاد تشكيله. |
| `webdesign-skill/references/anti-patterns.md` | أربعة وعشرون شكلا يجعل الصفحة تبدو مصنوعة آليا. |
| `webdesign-skill/references/bilingual.md` | موقع واحد بلغتين. |
| `webdesign-skill/references/3d.md` و`blender.md` | العمق، والأصل الثلاثي الأبعاد حتى التصدير. |
| `webdesign-skill/references/free-assets.md` | أصول يجوز شحنها، ورخصها، والفخاخ. |
| `webdesign-skill/references/where-to-look.md` | من أين تدرس، بالعربية أولا. |
| `webdesign-skill/examples/` | ثلاث صفحات عربية كاملة: واجهة منتج، وصفحة مجلة، وشاشة إعدادات. |
| `kuiux/` | سطر الأوامر: `install` و`list` و`fonts` و`search`. |
| `node/` | نفس الأوامر بـNode، واختبار التطابق مع نسخة بايثون. |
| `AGENTS.md` و`webdesign.md` | نسختان محمولتان، يكتبهما `build.py` من المجلد. |

## الرخصة

MIT، حقوق النشر 2026 Kevy. التفاصيل في `LICENSE`. وما تغيّر في كل إصدار في [CHANGELOG.md](CHANGELOG.md).
