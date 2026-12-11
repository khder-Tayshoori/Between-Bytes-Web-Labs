# مفاتيح JSON المكررة
افتح الأخطاء البرمجية ثم «مفتاح JSON مكرر بين التحقق والتنفيذ». اكتب مستند JSON كنص في الحقل document؛ لا تحوله إلى كائن في أداة الحقول حتى لا يختفي التكرار.

1. أرسل `{"mode":"preview"}` في المصلحة؛ يجب أن تبقى revision صفراً.
2. اكتب `{"mode":"preview","mode":"commit"}`. أرسله في الضعيفة ثم أرسل النص نفسه في المصلحة. قارن validator_mode وconsumer_mode وoperation_applied وrevision ورمز HTTP.
3. اعكس الترتيب، ثم جرّب commit وحيدة، ومفتاحاً مجهولاً، وJSON غير صالح. لا تعتبر أي خطأ إنجازاً؛ فسّر سبب كل رفض.
4. احفظ استنتاجك ونزّل الدليل. الإنجاز يتطلب أثراً في الضعيفة ورفض النص نفسه في المصلحة وطلب preview سليم. فتح التلميحات أو مشاهدة المقارنة وحدهما لا يمنحان الإنجاز.

قراءة أعضاء JSON وتحويلها إلى قاموس حقيقيان. العملية عداد revision داخل الذاكرة؛ لا ملفات ولا حسابات أو خدمات حقيقية. المصلحة ترفض التكرار بـ422 قبل تغيير الحالة. هذا مستند مسطح صغير، وليس مدقق JSON عاماً أو ضماناً لسلوك كل بوابة وسيطة. التجربة مختلفة عن تكرار معاملات GET: هنا التكرار داخل نص JSON والمستهلكان محليان.

يشير RFC 8259 إلى أن أسماء أعضاء الكائن ينبغي أن تكون فريدة، وأن سلوك المحللات يختلف عند التكرار. التنفيذ والشرح أصليان بترخيص MIT، دون نسخ نص المعيار. المصدر: https://www.rfc-editor.org/rfc/rfc8259#section-4

لم نعثر على رابط نشر موثق؛ المراجعة تخص النسخة المحلية فقط، ولا نؤكد تأخر نشر أو أعداد موقع حي.

Publication review 2026-12-12: canonical owner is now khder-Tayshoori; current main includes owner-reference maintenance PR #7. Preserve that work. No deployment URL in README/homepage/workflows; has_pages=false and Pages API returns 404. No published site opened or guessed; deployed counts/lag remain unverified. Main has 96 cases; pending educational PRs #3–#6 are preserved. This proposal independently has 97; combining five exercises requires 101 and count/version conflict review.
