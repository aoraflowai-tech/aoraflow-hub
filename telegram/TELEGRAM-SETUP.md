# تيليجرام — تفعيل البوت والقناة (إجراءات يدوية منك فقط)

آخر تحقق فعلي: 2026-12-31 — القناة t.me/AoraFlowAI موجودة وعلنية (HTTP 200)، والبوت t.me/AoraFlow_AI_Bot موجود (HTTP 200).

## الوضع الجاهز في المستودع (تم برمجيًا)

- كود البوت الكامل: `telegram_bot.py` في جذر المستودع (stdlib فقط، بلا تبعيات).
- قائمة الأوامر المطلوبة من EO-02 مُنفّذة: `/start /about /projects /products /services /affiliate /free /support` — وتُسجَّل تلقائيًا في تيليجرام عبر `setMyCommands` عند كل إقلاع.
- `/projects` تعرض المشروعين منفصلين (CreativeCornerLA على Ko-fi، KiddoEnglish4Kids على Payhip) مع إعلان الفصل بين الجماهير.
- `/affiliate` يعرض صفحة الشركاء مع الإفصاح عن العمولة، ولا يعرض أي سعر أو عرض غير مُتحقق منه.
- كل زر شراء يحمل UTM مستقلًا يُسجّل في PostHog (`tg_command` / `tg_product_view`).
- سجل الأوامر آمن للـ Actions العام: بلا معرفات محادثات ولا نصوص مستخدمين ولا Token.
- ملف الـ Workflow جاهز للرفع اليدوي: `telegram/telegram-bot-code/github-workflow-telegram.yml` (محليًا؛ الرفع اليدوي حصرًا).

## إجراءاتك أنت فقط (إجراءات حساسة — السياسة تمنع تنفيذها برمجيًا)

1. **صلاحية النشر:** أضف البوت @AoraFlow_AI_Bot كمشرف على القناة @AoraFlowAI بصلاحية "Post Messages" فقط.
2. **السر:** GitHub → Settings → Secrets and variables → Actions → New repository secret
   - Name: `TELEGRAM_BOT_TOKEN`
   - Secret: التوكن من @BotFather (/mybots → @AoraFlow_AI_Bot → API Token).
   - لا ترسل التوكن في أي محادثة ولا تحفظه في أي ملف داخل المستودع.
3. **الـ Workflow:** ارفع ملف `github-workflow-telegram.yml` يدويًا عبر واجهة الويب (Add file → Upload files) وأعد تسميته إلى: `.github/workflows/telegram-bot.yml` (سياسة الجلسة: ممنوع رفع workflows عبر API).
4. **التحقق الأول:** Actions → telegram-bot → Run workflow → run_mode = `selftest` — يتحقق من هوية البوت وحالة الويبهوك والقناة وصلاحية النشر دون إرسال أي رسالة.
5. **التشغيل الحي:** Run workflow → run_mode = `run` — بعدها يعاد إطلاق الـ polling تلقائيًا كل 15 دقيقة (تغطية شبه متصلة).

## ما يعمل تلقائيًا بعد التفعيل

- البوت يرد على الأوامر الثمانية فورًا، ويزر أزرار المنتجات، ويسجل كل شيء في PostHog.
- قناة النشر تعمل عبر `--announce` فقط (لا نشر تلقائي دون أمر صريح) — حزم المنشورات الجاهزة في `telegram/content-calendar-week1.md`.

## فصل الجماهير (EO-02)

- محتوى KiddoEnglish4Kids في قناة AoraFlow AI يظهر في مسار مستقل معلّم "Parents' Corner" مرة أسبوعيًا كحد أقصى، موجّه للأهل بالإنجليزية — دون خلط مع محتوى CreativeCornerLA.
- التقويم الكامل: `telegram/content-calendar-week1.md`.
