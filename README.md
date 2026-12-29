# KUiUx

مهارة عربية لبناء واجهات تُقرأ من اليمين إلى اليسار، وسطر أوامر ببايثون يثبتها في مشروعك.

## المهم

هذا المجلد يقرأه من يكتب تخطيطا أو خطا أو لونا أو حركة لواجهة عربية، قبل أن يكتب أول سطر. فيه ست قواعد، وثلاثة عشر مرجعا، ومئة نمط واجهة، وأربع صفحات عربية مبنية حتى النهاية على أربعة عروض، وعشرون مكوّنا عربيا يعمل كل واحد من ملف.

<img src="docs/widths.png" width="900" alt="الواجهة العربية نفسها عند أربعة عروض: 360 و768 و1024 و1440، والتخطيط يتغيّر في كل واحد">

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
نُسخ إلى /home/you/project
  kuiux-skill/CREDITS.md
  kuiux-skill/SKILL.md
  kuiux-skill/examples/arabic.html
  kuiux-skill/examples/arabic.md
  kuiux-skill/examples/hero.html
  kuiux-skill/examples/hero.md
  kuiux-skill/examples/scroll.html
  kuiux-skill/examples/settings.html
  kuiux-skill/examples/components/accordion.css
  kuiux-skill/examples/components/accordion.html
  kuiux-skill/examples/components/badge.css
  kuiux-skill/examples/components/badge.html
  kuiux-skill/examples/components/banner.css
  kuiux-skill/examples/components/banner.html
  kuiux-skill/examples/components/button.css
  kuiux-skill/examples/components/button.html
  kuiux-skill/examples/components/choice.css
  kuiux-skill/examples/components/choice.html
  kuiux-skill/examples/components/components.js
  kuiux-skill/examples/components/date.css
  kuiux-skill/examples/components/date.html
  kuiux-skill/examples/components/dialog.css
  kuiux-skill/examples/components/dialog.html
  kuiux-skill/examples/components/empty.css
  kuiux-skill/examples/components/empty.html
  kuiux-skill/examples/components/field.css
  kuiux-skill/examples/components/field.html
  kuiux-skill/examples/components/gallery.css
  kuiux-skill/examples/components/index.html
  kuiux-skill/examples/components/kpi.css
  kuiux-skill/examples/components/kpi.html
  kuiux-skill/examples/components/otp.css
  kuiux-skill/examples/components/otp.html
  kuiux-skill/examples/components/pagination.css
  kuiux-skill/examples/components/pagination.html
  kuiux-skill/examples/components/search.css
  kuiux-skill/examples/components/search.html
  kuiux-skill/examples/components/select.css
  kuiux-skill/examples/components/select.html
  kuiux-skill/examples/components/skeleton.css
  kuiux-skill/examples/components/skeleton.html
  kuiux-skill/examples/components/stepper.css
  kuiux-skill/examples/components/stepper.html
  kuiux-skill/examples/components/switch.css
  kuiux-skill/examples/components/switch.html
  kuiux-skill/examples/components/table.css
  kuiux-skill/examples/components/table.html
  kuiux-skill/examples/components/tabs.css
  kuiux-skill/examples/components/tabs.html
  kuiux-skill/examples/components/toast.css
  kuiux-skill/examples/components/toast.html
  kuiux-skill/examples/components/tokens.css
  kuiux-skill/examples/fonts/LICENSES.md
  kuiux-skill/examples/fonts/OFL-alexandria.txt
  kuiux-skill/examples/fonts/OFL-bricolage-grotesque.txt
  kuiux-skill/examples/fonts/OFL-ibm-plex-sans-arabic.txt
  kuiux-skill/examples/fonts/OFL-inter.txt
  kuiux-skill/examples/fonts/alexandria-700.woff2
  kuiux-skill/examples/fonts/bricolage-grotesque-300-800.woff2
  kuiux-skill/examples/fonts/ibm-plex-sans-arabic-400.woff2
  kuiux-skill/examples/fonts/ibm-plex-sans-arabic-600.woff2
  kuiux-skill/examples/fonts/inter-400-600.woff2
  kuiux-skill/references/3d.md
  kuiux-skill/references/anti-patterns.md
  kuiux-skill/references/arabic.md
  kuiux-skill/references/bilingual.md
  kuiux-skill/references/blender.md
  kuiux-skill/references/brief.md
  kuiux-skill/references/components.md
  kuiux-skill/references/fonts.md
  kuiux-skill/references/free-assets.md
  kuiux-skill/references/process.md
  kuiux-skill/references/scrolltrigger.md
  kuiux-skill/references/taste.md
  kuiux-skill/references/where-to-look.md
  kuiux-skill/references/patterns/apps.md
  kuiux-skill/references/patterns/commerce.md
  kuiux-skill/references/patterns/content.md
  kuiux-skill/references/patterns/dashboards.md
  kuiux-skill/references/patterns/forms.md
  AGENTS.md

٨١ ملفا. ابدأ من kuiux-skill/SKILL.md.
```

وفي المرة الثانية، والملفات موجودة:

```
kuiux: موجود من قبل: /home/you/project/kuiux-skill
kuiux: موجود من قبل: /home/you/project/AGENTS.md
kuiux: لم يُكتب شيء. kuiux install --force يستبدلها
```

### `kuiux list`

القواعد الست، ثم كل ملف وما يصلح له، مقروءة من `SKILL.md` نفسه، فلا تبتعد عنه.

```
القواعد
  ١  انظر قبل أن تبني.
  ٢  مسارَان: الدراسة أو إعادة الاستخدام، ولا خلط بينهما.
  ٣  صوّرها ثم انظر إليها.
  ٤  تأثير واحد، متقن.
  ٥  لا محتوى مُختلق.
  ٦  تعمل على هاتف ضعيف.

الملفات
  references/taste.md
      القواعد: المسافة، والخط، واللون، والحواف، والعمق، والحركة، والوزن،
      والمحتوى.
  references/brief.md
      المدخل: ما يُطلب، والجداول التي تحوّل شعارا واسما وموضوعا إلى لوحة ووضع
      وخطين وتخطيط وحركة.
  references/process.md
      حلقة العمل خطوة بخطوة، مع ورقة تفكيك المرجع إلى أرقام.
  references/where-to-look.md
      من أين تبدأ الدراسة، وما يصلح له كل مكان، بالعربية أولا.
  references/patterns/
      مئة نمط واجهة عربية: متى يُستعمل، وأقسامه بالترتيب، وملاحظاته في الاتجاه
      من اليمين إلى اليسار، وما يُتجنب فيه.
  references/components.md
      هل ينتمي هذا المكوّن إلى هذه الصفحة، وكيف يُعاد تشكيله حتى ينتمي.
  references/anti-patterns.md
      أربعة وعشرون شكلا يجعل الصفحة تبدو مصنوعة آليا، والبديل في كل حالة.
  references/fonts.md
      عائلات عربية يجوز شحنها، مرتبة بحسب ما يفعله كل خط بالصفحة، وقواعد
      المزاوجة بينها وبين اللاتيني.
  references/arabic.md
      التخطيط من اليمين إلى اليسار، والخط العربي، والأرقام، وترخيص الخطوط.
  references/bilingual.md
      موقع واحد بلغتين، مبني على ذلك من البداية.
  references/scrolltrigger.md
      ScrollTrigger: متى يستحق المؤثر التمريري، والبداية والنهاية، والتثبيت
      وثمنه، والكشط ورقمه، والعلامات، والتحديث، وتقليل الحركة، وكم قسما مثبتا
      تحتمل الصفحة.
  references/3d.md
      أي طريق تسلك للعمق، وحرفة الإضاءة والمواد، وميزانية الهاتف.
  references/blender.md
      أصل ثلاثي الأبعاد من النموذج إلى التصدير، بميزانيات تُبقي الهاتف مرتاحا.
  references/free-assets.md
      نماذج وخامات وأيقونات ورسوم وخطوط يجوز شحنها، والرخصة التي تنطبق.
  examples/arabic.html
      صفحة عربية كاملة، من اليمين إلى اليسار، بقواعد الاتجاه والخط والأرقام
      مطبقة.
  examples/hero.html
      واجهة منتج عربية بعمق حقيقي. افتحها قبل `examples/hero.md` الذي يشرح
      القرارات وراءها.
  examples/settings.html
      شاشة إعدادات عربية. القواعد نفسها، ونوع صفحة مختلف، والمكان الذي تُرى فيه
      قواعد المكوّنات.
  examples/scroll.html
      صفحة تمرير عربية: هاتف مثبّت يدور دورتين، ونص يصعد سطرا سطرا، وشريط أفقي
      يقرأ من اليمين. تشرح كل تأثير في سطر، وتُقرأ كاملة بلا سكربت.
  examples/components/
      عشرون مكوّنا عربيا: زر، وحقل، وقائمة، ومفتاح، واختيار، وتبويبات،
      وأكورديون، ونافذة، وتنبيه عابر، وشريط، وشارة، وجدول، وترقيم، وبحث، وفراغ،
      وهيكل، ومؤشر، وتاريخ، وخطوات، ورمز تحقق. كل واحد صفحة تعمل من ملفها بلا
      بناء، ورموزها في `tokens.css`، و`index.html` يعرضها كلها.
```

### `kuiux fonts`

جدول الخطوط من `references/fonts.md`: العربية أولا، ثم اللاتينية التي تُزاوج معها.

```
العربية، بحسب ما تفعله بالصفحة

  Alexandria
    ما هي: هندسي عريض، ونقاط مستديرة ثقيلة، وعظام كوفية تحت سطح معاصر
    تصلح لـ: صدر الصفحة، والاسم، والأرقام عند 60 بكسل وأكثر
    تُخطئ حين: نص المتن، وكل ما تحت 16 بكسل، حيث يكلف العرض أسطرا

  Fustat
    ما هي: بلا حواف معاصر بأطراف مقطوعة قليلا بيد، وأوزان متغيرة
    تصلح لـ: العناوين ونصوص المنتج التي يجب أن تبدو دافئة لا مؤسسية
    تُخطئ حين: النص الصغير جدا في الواجهة، حيث تتلاشى الأطراف

  El Messiri
    ما هي: بلا حواف بطعم خطي ووصلات ناعمة
    تصلح لـ: عناوين الأقسام، والاقتباس البارز، ورؤوس صفحات المجلة
    تُخطئ حين: المتن الطويل، لأن التفصيل يُتعب العين

  Amiri
    ما هي: نسخ بتباين خطي حقيقي، وأفضل نسخ مجاني موجود
    تصلح لـ: القراءة الطويلة، والشعر، والنص الديني، وكل ما يُضبط ككتاب
    تُخطئ حين: الواجهة والأزرار وكل ما تحت 18 بكسل

  Aref Ruqaa
    ما هي: رقعة كثيفة وحادة، خطية بقوة
    تصلح لـ: سطر عرض واحد قصير، أو شعار، أو ملصق
    تُخطئ حين: أي نص أطول من سطر. في حجم المتن غير مقروء

  Reem Kufi
    ما هي: كوفي هندسي، زاوي، عريض، بمدى أوزان حقيقي
    تصلح لـ: الاسم، وكلمة واحدة كبيرة، والغلاف
    تُخطئ حين: الفقرات، وأي صفحة يجب أن تبدو ناعمة

  IBM Plex Sans Arabic
    ما هي: بلا حواف إنساني مرسوم للشاشات، صُنع ليجلس بجانب Plex اللاتيني
    تصلح لـ: المتن، والواجهة، والجداول، وصفحة تحمل لاتينيا أيضا
    تُخطئ حين: صفحة تحتاج صوتا تحريريا، لأنه بلا صوت بقصد

  Readex Pro
    ما هي: عريض، يقود بالوضوح، تباين منخفض، وحوامل كبيرة
    تصلح لـ: النص الطويل بقياس سخي، وواجهات لقارئ يحتاجها
    تُخطئ حين: التخطيطات الضيقة، لأنه عريض

  Almarai
    ما هي: بلا حواف نظيف محايد، ثلاثة أوزان
    تصلح لـ: واجهة المنتج، ولوحات التحكم، والإعدادات
    تُخطئ حين: العرض، حيث لا شخصية له

  Tajawal
    ما هي: بلا حواف ودود بإحساس مستدير
    تصلح لـ: واجهة التطبيق، والتعريف بالمنتج، وعناوين منتج ودود
    تُخطئ حين: الصفحات الرسمية والقانونية والتحريرية

  Cairo
    ما هي: الخط الافتراضي لواجهة عربية
    تصلح لـ: منتج يريد أن يبدو كمعيار المجال
    تُخطئ حين: أي صفحة يجب ألا تبدو ككل موقع عربي آخر

  Changa
    ما هي: بلا حواف مضغوط قليلا
    تصلح لـ: العناوين، والواجهة الكثيفة، والشريط الجانبي
    تُخطئ حين: النص الصغير جدا، حيث يؤذي الضغط

  Rubik
    ما هي: هندسي بلا حواف بقطع عربي، مستدير وودود
    تصلح لـ: المنتجات المرحة، والعنوان الناعم
    تُخطئ حين: الصفحات الرسمية أو المؤسسية

  Noto Naskh Arabic
    ما هي: نسخ محايد بتغطية واسعة جدا
    تصلح لـ: خط متن حين تكون التغطية أهم من الصوت، والبديل حين لا شيء آخر مرخّص
    تُخطئ حين: صفحة تحتاج شخصية لا وضوحا

  Noto Kufi Arabic
    ما هي: كوفي مبسّط بُني للأحجام الكبيرة
    تصلح لـ: عنوان لا تريد أن تفكر فيه
    تُخطئ حين: أي صفحة يكون فيها العنوان هو التصميم

اللاتينية، للمزاوجة مع العربية

  Inter
    الوظيفة: نص وواجهة
    تصلح لـ: حياد، وارتفاع x عالٍ، ومدى أوزان واسع، ومصنوع للشاشات
    تُخطئ حين: صفحة تحتاج صوتا في العنوان، فليس له صوت بقصد

  IBM Plex Sans
    الوظيفة: نص وواجهة
    تصلح لـ: التوأم اللاتيني لـIBM Plex Sans Arabic، فيجلسان معا بلا جهد
    تُخطئ حين: عنوان عرض بفكرة قوية

  Geist
    الوظيفة: نص وواجهة
    تصلح لـ: جروتيسك حديث، متغير، ومرتب في الأحجام الصغيرة
    تُخطئ حين: علامة دافئة أو تحريرية أو مصنوعة بيد

  DM Sans
    الوظيفة: نص وواجهة
    تصلح لـ: هندسي ودود بتباين منخفض
    تُخطئ حين: صفحة تحتاج خطا نسخيا أو نبرة رسمية

  Space Grotesk
    الوظيفة: عرض وعناوين صغيرة
    تصلح لـ: هندسي غريب بمسافات ضيقة
    تُخطئ حين: المتن، وكل ما هو أطول من سطر

  Bricolage Grotesque
    الوظيفة: عرض
    تصلح لـ: ذو شخصية، ومحور حجم بصري، ومصنوع للأحجام الكبيرة
    تُخطئ حين: نص المتن، وأي صفحة يجب أن تبدو محافظة

كل العائلات هنا على جوجل فونتس برخصة مفتوحة. تحقق من الرخصة في صفحة العائلة قبل
النشر، وقواعد المزاوجة في references/fonts.md.
```

### `kuiux search <كلمة>`

يبحث في كل ملف نصي في المهارة، ويطبع كل سطر فيه الكلمات كلها، بالملف والسطر.

```
SKILL.md:60: - `references/taste.md` القواعد: المسافة، والخط، واللون، والحواف، والعمق، والحركة، والوزن، والمحتوى.
references/blender.md:14: - **الحواف تحتاج شطبة.** حافة حادة تماما لا تلتقط ضوءا، فتبدو الجسم مسطحا. شطبة صغيرة (bevel) بحجم 1 إلى 2 مليمتر كافية.
references/taste.md:34: ## البطاقات والحواف والتوهج والزجاج

٣ نتائج في ٣ ملفات.
```

وإذا لم يجد شيئا، يخرج بالرمز 1 ويقول ذلك، فيصلح داخل سكربت:

```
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

والتطابق ليس وعدا، بل اختبار: `npm test` يشغّل النسختين بالأمر نفسه ويقارن المخرج حرفا بحرف ورمز الخروج وما كُتب على القرص، 343 مقارنة، وأي فرق يفشل.

```
$ npm test
تطابق تام: 343 مقارنة بين بايثون وNode، بلا فرق واحد.
```

### رموز الخروج

0 تم. 1 رفض، أو بحث لم يجد شيئا. 2 أمر غير موجود، أو مجلد غير موجود، أو مجلد المهارة غير موجود.

## الصفحات

أربع صفحات عربية كاملة داخل `kuiux-skill/examples/`، كل واحدة ملف واحد وخطوطها المحلية معها. ثلاث منها بلا طلب شبكة واحد، تُفتح في المتصفح كما هي، ويُقرأ قبلها ملف `.md` الذي يشرح قراراتها. والرابعة صفحة تمرير تحمّل `GSAP` من CDN، وهي تبعية المثال لا تبعية المهارة، وتُقرأ كاملة إن حُجب.

**واجهة منتج.** أداة تضبط النص العربي قبل الطباعة. العنوان يحمل الصفحة، والنموذج إلى جانبه، وحركة واحدة تستقر ثم تسكن.

<img src="docs/hero.png" width="760" alt="واجهة عربية لمنتج اسمه مداد: عنوان كبير على اليمين، ونموذج نص عربي في إطار على اليسار، وتحته ثلاثة أعمدة تشرح كيف يعمل">

**صفحة مجلة.** فصلية للشعر القصير، نظامها البصري كله النقطة، لأن النقطة وحدها تحوّل حرفا عربيا إلى آخر.

<img src="docs/arabic.png" width="560" alt="صفحة مجلة عربية اسمها نقطة: اسم المجلة بخط عريض كبير، وتحته شريط الحروف الخمسة بعدد نقاطها، وفهرس قصائد">

**شاشة إعدادات.** الصفحة التي تُرى فيها قواعد المكوّنات: الحقول، والمفاتيح، والجدول، ومنطقة الخطر.

<img src="docs/settings.png" width="760" alt="شاشة إعدادات عربية: قائمة أقسام على اليمين، وبطاقات الحساب والتفضيلات والأجهزة المسجلة ومنطقة الخطر على اليسار">

**صفحة تمرير.** ثلاثة تأثيرات يعرفها كل من بنى صفحة تمرير، مكتوبة بالعربية: هاتف مبني بـCSS ثلاثي الأبعاد يثبت ويدور دورتين مع التمرير، ونص يصعد سطرا سطرا بقدر ما تمرر، وشريط أفقي يقرأ من اليمين. تحت كل تأثير سطر يقول ما يفعله وما يكلفه، والصفحة تُقرأ كاملة إن حُجب السكربت.

<img src="docs/scroll.png" width="760" alt="صفحة تمرير عربية: هاتف مبني بCSS ثلاثي الأبعاد في منتصف الشاشة، يدور مع التمرير ويظهر سمكه عند الحافة، وتحته سطر يقول إن كل شاشة تمرير تدوّره 360 درجة">

**عشرون مكوّنا.** في `kuiux-skill/examples/components/`، كل مكوّن صفحة واحدة تعمل وحدها حين تُفتح من الملف، بلا بناء ولا مكتبة، ورموزها كلها في `tokens.css`. و`index.html` يعرضها العشرين في صفحة واحدة، ولكل مكوّن منها رابط يعود إلى المعرض.

العشرون هي ما يكتبه كل منتج عربي مرة على الأقل قبل أن يعمل: زر وحقل وقائمة ومفتاح واختيار، ثم تبويبات وأكورديون ونافذة وتنبيها عابرا وشريطا، ثم شارة وجدولا وترقيما وبحثا، ثم فراغا وهيكلا ومؤشرا وتاريخا وخطوات ورمز تحقق. وما بعدها من مكوّنات يُبنى من هذه، لا يُضاف إليها.

الاتجاه هو نقطة البداية في كل واحد منها: أيقونة تُقلب، وشريط تقدم يبدأ من اليمين، وأسهم لوحة المفاتيح تتبع القراءة لا الاتجاه اللاتيني، وأشهر عربية وأسبوع يبدأ بالسبت، وأرقام هندية (٠١٢٣٤٥٦٧٨٩) في كل ما يقرأه إنسان، بالفاصلة العشرية ٫ وفاصل الآلاف ٬، ولاتينية في الكود وحده.

## ما لا يفعله

- لا يبني صفحة، ولا يصدّر HTML، ولا يختار لك خطا.
- لا يفتح المتصفح، ولا يصوّر الصفحات. التصوير جزء من العمل الذي تقرأ المهارة من أجله، لا أمرا هنا.
- لا يعمل بلا ملفات المهارة. إن شغّلته من حزمة مثبتة، فهي تحمل نسختها الخاصة؛ وإن حذفتها فسيقول لك إنها غائبة.
- لا يترجم بين العربية والإنجليزية. الملفات عربية، والكود وحده لاتيني.
- لا يعدّل مشروعك بعد التثبيت. النسخ مرة واحدة، والباقي عليك.

## الملفات

| الملف | ما فيه |
| --- | --- |
| `kuiux-skill/SKILL.md` | المدخل: القواعد الست، وترتيب العمل، وما يُقرأ بعدها. |
| `kuiux-skill/references/taste.md` | القواعد بالأرقام: المسافة، والخط، واللون، والعمق، والحركة، والعروض. |
| `kuiux-skill/references/brief.md` | ما يُطلب من صاحب المشروع، والجداول التي تحوّل الشعار والموضوع إلى قرارات. |
| `kuiux-skill/references/process.md` | حلقة العمل، وورقة تفكيك المرجع إلى أرقام. |
| `kuiux-skill/references/arabic.md` | الاتجاه، والأرقام، والخط العربي، والترخيص. |
| `kuiux-skill/references/fonts.md` | خمس عشرة عائلة عربية، وست لاتينية تُزاوج معها، وقواعد المزاوجة. |
| `kuiux-skill/references/patterns/` | مئة نمط واجهة عربية في خمسة ملفات. |
| `kuiux-skill/references/components.md` | هل ينتمي المكوّن إلى الصفحة، وكيف يُعاد تشكيله. |
| `kuiux-skill/references/anti-patterns.md` | أربعة وعشرون شكلا يجعل الصفحة تبدو مصنوعة آليا. |
| `kuiux-skill/references/bilingual.md` | موقع واحد بلغتين. |
| `kuiux-skill/references/3d.md` و`blender.md` | العمق، والأصل الثلاثي الأبعاد حتى التصدير. |
| `kuiux-skill/references/scrolltrigger.md` | ScrollTrigger: متى يستحق المؤثر، والبداية والنهاية، والتثبيت وثمنه، والكشط، والتحديث، وتقليل الحركة، وكم قسما مثبتا. |
| `kuiux-skill/references/free-assets.md` | أصول يجوز شحنها، ورخصها، والفخاخ. |
| `kuiux-skill/references/where-to-look.md` | من أين تدرس، بالعربية أولا. |
| `kuiux-skill/examples/` | أربع صفحات عربية كاملة: واجهة منتج، وصفحة مجلة، وشاشة إعدادات، وصفحة تمرير. |
| `kuiux-skill/examples/components/` | عشرون مكوّنا عربيا، كل واحد صفحة تعمل وحدها، ومعرض يعرضها كلها. |
| `kuiux/` | سطر الأوامر: `install` و`list` و`fonts` و`search`. |
| `node/` | نفس الأوامر بـNode، واختبار التطابق مع نسخة بايثون. |
| `AGENTS.md` و`webdesign.md` | نسختان محمولتان، يكتبهما `build.py` من المجلد. |

## الرخصة

MIT، حقوق النشر 2026 Kevy. التفاصيل في `LICENSE`. وما تغيّر في كل إصدار في [CHANGELOG.md](CHANGELOG.md).
