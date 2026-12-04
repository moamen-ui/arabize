# دليل المشاركة / Contributing

الدليل بالعربي أولًا، وتحته النسخة الإنجليزية. / Arabic first, English below.

## بالعربي

### الفكرة
بنساعد مشاريع مفتوحة المصدر ليها مستخدمين حقيقيين تبقى متاحة بالعربي: ترجمة، RTL، خط، وتوثيق. كل مساهمة بتدخل المشروع الأصلي كـPR عادي، وده الأثر الحقيقي. القائمة هنا مجرد سجل ومكان للتنسيق.

### قبل ما تفتح أي PR
1. **اقرا سياسة المشروع**: `CONTRIBUTING.md`، `AGENTS.md`/`CLAUDE.md`، قالب الـPR، وسياسة الذكاء الاصطناعي لو موجودة. دور كمان على CLA أو DCO.
2. **لو المشروع بيمنع PRs المكتوبة بمساعدة AI**، ما تفتحش PR. ممكن تسأل المشرفين بأدب لو بيقبلوا ترجمة بمراجعة بشرية.
3. **دوّر على issue أو PR مفتوح** عن نفس اللغة، عشان ما نكرّرش شغل.
4. **المشروع الكبير أو اللي بيطلب نقاش الأول**: افتح issue قبل الـPR.
5. ابدأ بمشروع ليه قيمة: مستخدمين، نشاط، ومشرفين بيردوا.
6. **قاعدة عندنا:** منشتغلش على مشاريع الموسيقى والأفلام والستريمنج.

### في الترجمة
- نفس المفاتيح بالظبط زي الملف الإنجليزي، ونفس الـplaceholders (`{{name}}`, `%s`, `{0}`...) من غير تغيير.
- للجمع في العربي 6 أشكال (zero, one, two, few, many, other). استخدم قاعدة CLDR لو الإطار بيدعمها.
- اقرا كل نص مع مكانه في الكود قبل ما تترجمه، المعنى بيتغيّر بحسب السياق.
- المصطلحات: اتفق على قاموس صغير في الملف نفسه (مثلًا Workspace = مساحة العمل)، وخلّي الأسماء التجارية والأكواد لاتيني.
- خلّي مراجع مستقل (إنسان أو نموذج تاني) يراجع، وصحّح اللي يلاقيه.

### في الـRTL
- استخدم **الخصائص المنطقية**: `margin-inline-start`, `padding-inline-end`, `inset-inline-*`, `text-align: start`، وفي Tailwind: `ms-` `me-` `ps-` `pe-` `start-` `end-`. ما تعملش ملف RTL منفصل لو ممكن.
- اضبط `dir="rtl"` و`lang="ar"` على الـ`<html>` من لغة المستخدم، **واختبر تبديل اللغة وقت التشغيل من غير reload**.
- مكتبات المكوّنات (Radix, Base UI, antd...) غالبًا محتاجة `DirectionProvider` أو `ConfigProvider`.
- الحقول اللي محتواها LTR دايمًا (روابط، كلمات سر، كود، أرقام) تفضل `dir="ltr"`.
- اختبر بالعين: لقطات شاشة قبل وبعد.

### الخط
اقترح **Noto Sans Arabic** (مجاني، SIL OFL) في **commit منفصل** عشان المشرف يقدر يشيله، مع `unicode-range` للعربي بس، و`font-display: swap`، وخط النظام كبديل. الجملة اللي بنكتبها في الـPR:

> Font: I suggest Noto Sans Arabic (free, SIL OFL) because Arabic looks much better with it. It is a separate commit and loads only for Arabic text (unicode-range). If you prefer not to bundle a font, drop that commit: the CSS already falls back to the system Arabic fonts.

### الصدق (أهم قاعدة)
- اكتب في الـPR إن أداة ذكاء اصطناعي ساعدت، بصراحة.
- **ما تقولش إنك راجعت أو جرّبت حاجة ما عملتهاش.** اكتب اللي اتشغّل فعلًا واللي ما اتشغّلش.
- لو المشروع بيطلب صيغة إفصاح معينة، استخدمها أو اشرح ليه ما ينفعش.
- ما تحطش توقيع أداة في الـcommits غير لو المشروع طلب كده.
- اتبع أسلوب الـcommit والـPR بتاع المشروع، واحترم الـDCO (`git commit -s`) لو مطلوب. ما توقّعش CLA بدل حد.

### صور الاختبار
على أي PR فيه واجهة: لقطات قبل/بعد (عربي RTL، ومقارنة إنجليزي LTR لإثبات إن ما اتكسرش حاجة). راجع الصور بنفسك قبل ما تحطها، وسمّي الملفات بأسماء تطابق محتواها.

### بعد فتح الـPR
- ردّ على المشرفين بسرعة، وأصلح الملاحظات حتى لو بسيطة.
- لو المشروع رفض، اشكرهم وخلاص.
- بعد الدمج، اشكرهم.
- ضيف الـPR للقائمة: `prs.json` ثم `python3 scripts/update.py`.

---

## English

### Idea
We help open source projects with real users become available in Arabic: translation, RTL, fonts and docs. Every contribution is a normal pull request to the upstream project, which is the real impact. This repository is a log and a place to coordinate.

### Before opening any PR
1. **Read the project's policy**: `CONTRIBUTING.md`, `AGENTS.md`/`CLAUDE.md`, the PR template, any AI policy, and any CLA or DCO.
2. **If the project forbids AI-assisted PRs, do not open one.** You may politely ask the maintainers if translations with human review are welcome.
3. **Search for an open issue or PR** for the same language to avoid duplicate work.
4. **Large projects or ones that ask for discussion first**: open an issue before the PR.
5. Prefer projects with users, activity and responsive maintainers.
6. **Our rule:** we do not work on music, movie or streaming projects.

### Translations
- Same keys as the English file; placeholders (`{{name}}`, `%s`, `{0}`) unchanged.
- Arabic has six plural forms (zero, one, two, few, many, other). Use the CLDR rule when the framework supports it.
- Read each string at its call site; context changes meaning.
- Keep a small glossary in the file, and keep brand names and code in Latin letters.
- Have an independent reviewer (a person or another model) check it and fix what they find.

### RTL
- Use **CSS logical properties** (`margin-inline-start`, `padding-inline-end`, `inset-inline-*`, `text-align: start`; Tailwind `ms- me- ps- pe- start- end-`). Avoid a separate RTL stylesheet.
- Set `dir` and `lang` on `<html>` from the user's language and **test runtime language switching without a reload**.
- Component libraries (Radix, Base UI, antd...) usually need a `DirectionProvider` or `ConfigProvider`.
- Fields that are always LTR (URLs, passwords, code, numbers) keep `dir="ltr"`.
- Check by eye: before/after screenshots.

### Font
Suggest **Noto Sans Arabic** (free, SIL OFL) in a **separate commit** so maintainers can drop it, with an Arabic-only `unicode-range`, `font-display: swap` and a system-font fallback. Use the sentence quoted above in the PR.

### Honesty (the most important rule)
- State in the PR that an AI tool helped.
- **Never claim a review or test that did not happen.** Say what was run and what was not.
- If the project requires a specific disclosure format, use it, or explain why it does not fit.
- Follow the project's commit and PR style and its DCO (`git commit -s`) when required. Never sign a CLA on someone else's behalf.

### Test screenshots
On every UI PR: before/after (Arabic RTL, plus an English LTR control that proves nothing broke). Review the images yourself before linking, and name files after what they show.

### After opening the PR
Answer maintainers quickly, fix feedback, thank them on merge, accept a "no" gracefully, then add the PR to the list (`prs.json` + `python3 scripts/update.py`).
