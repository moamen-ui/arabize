# تعريب

[English](README.en.md)

مشروعٌ مفتوح لتعريبِ البرمجيّات مفتوحةِ المصدر: ترجمةُ الواجهات، ودعمُ الكتابةِ من اليمينِ إلى اليسار (RTL)، واختيارُ خطوطٍ عربيّةٍ مناسبة، وتوثيقُ المشاريعِ بالعربيّة.

أنا مؤمن عبدالرؤف (moamen-ui)، مطوّرُ واجهات. أعملُ على أن تكونَ البرامجُ التي نستخدمها كلَّ يومٍ متاحةً بصورةٍ لائقةٍ لقارئِ العربيّة. الهدف: **100 طلبِ دمجٍ** في مشاريعَ حقيقيّةٍ لها مستخدمون.

## الأرقام

| إجمالي الطلبات | المدموجة | المفتوحة | المغلقة دون دمج |
|---|---|---|---|
| 54 | 14 | 39 | 1 |

[القائمة الكاملة لجميع المساهمات](LIST.md)

## ما تمّ دمجُه

| المشروع | النوع | التفاصيل | الـPR | الحالة |
|---|---|---|---|---|
| [docmd](https://github.com/docmd-io/docmd) | ترجمة | Arabic UI translation | [#316](https://github.com/docmd-io/docmd/pull/316) | مدموج |
| [docmd](https://github.com/docmd-io/docmd) | توثيق | Arabic README | [#317](https://github.com/docmd-io/docmd/pull/317) | مدموج |
| [dozzle](https://github.com/amir20/dozzle) | ترجمة | Arabic translation with CLDR plural rule | [#5782](https://github.com/amir20/dozzle/pull/5782) | مدموج |
| [editor](https://github.com/mdx-editor/editor) | ترجمة | Arabic translation | [#1005](https://github.com/mdx-editor/editor/pull/1005) | مدموج |
| [django-jazzmin](https://github.com/farridav/django-jazzmin) | ترجمة | Arabic translation | [#705](https://github.com/farridav/django-jazzmin/pull/705) | مدموج |
| [PicGo](https://github.com/Molunerfinn/PicGo) | ترجمة | Arabic translation | [#1470](https://github.com/Molunerfinn/PicGo/pull/1470) | مدموج |
| [PicGo](https://github.com/Molunerfinn/PicGo) | دعم RTL | RTL layout support (logical utilities, dir and lang, Arabic font) | [#1471](https://github.com/Molunerfinn/PicGo/pull/1471) | مدموج |
| [hextra](https://github.com/imfing/hextra) | ترجمة | Arabic translation | [#1074](https://github.com/imfing/hextra/pull/1074) | مدموج |
| [v2rayN](https://github.com/2dust/v2rayN) | ترجمة | Arabic translation (623 keys) | [#10759](https://github.com/2dust/v2rayN/pull/10759) | مدموج |
| [changedetection.io](https://github.com/dgtlmoon/changedetection.io) | ترجمة | Arabic translation (1502 strings) | [#4885](https://github.com/dgtlmoon/changedetection.io/pull/4885) | مدموج |
| [Wox](https://github.com/Wox-launcher/Wox) | ترجمة | Arabic language pack (3,758 keys) | [#4783](https://github.com/Wox-launcher/Wox/pull/4783) | مدموج |
| [clash-party](https://github.com/mihomo-party-org/clash-party) | ترجمة | Arabic translation (921 keys) | [#2341](https://github.com/mihomo-party-org/clash-party/pull/2341) | مدموج |
| [PicGo-Core](https://github.com/PicGo/PicGo-Core) | ترجمة | Arabic translation for the CLI and upload messages | [#211](https://github.com/PicGo/PicGo-Core/pull/211) | مدموج |
| [PicGo](https://github.com/Molunerfinn/PicGo) | دعم RTL | RTL: DirectionProvider and LTR URL/key fields | [#1472](https://github.com/Molunerfinn/PicGo/pull/1472) | مدموج |

## كيف تشارك

- جرِّب [المُوجِّه الجاهز (Prompt)](PROMPT.md): يجعلُ مساعدَ الذكاء الاصطناعي لديك يقرأ سياسةَ المشروع أولًا، ويقرّرُ هل تُقبَلُ المساهمة، ثم يُعِدُّ طلبَ الدمج بالطريقة التي نعملُ بها.
- اقرأ [دليل المشاركة](CONTRIBUTING.md) لفهمِ القواعدِ والمنهج.
- لديك مشروعٌ يحتاجُ إلى تعريب؟ [اقترحْه هنا](../../issues/new?template=suggest-repo.yml).

## منهجُ العمل (باختصار)

1. **نقرأ سياسةَ المشروع قبل أيِّ شيء**: ملفاتِ المساهمة، وسياسةَ الذكاء الاصطناعي، واتفاقيّاتِ الترخيص (CLA/DCO). فإن كان المشروعُ يمنعُ طلباتِ الدمج المكتوبةَ بمساعدةِ الذكاء الاصطناعي احترمنا ذلك ولم نفتحْ طلبًا.
2. **القيمةُ قبلَ العدد**: مشاريعُ حقيقيّةٌ لها مستخدمون. ولا نعملُ على مشاريعِ الموسيقى والأفلامِ والبثِّ المرئيّ.
3. **نُفصِحُ عن استخدامِ الذكاء الاصطناعي بصراحةٍ** في كلِّ طلب، ولا ندَّعي مراجعةً أو تجربةً لم تحدثْ.
4. **دعمُ RTL بخصائصِ CSS المنطقيّة** (`margin-inline-start` بدلَ `margin-left`) لا بملفِّ أنماطٍ منفصل.
5. **لقطاتُ شاشةٍ** لاختباراتِنا في كلِّ طلبٍ يمسُّ الواجهة، فاتجاهُ الكتابةِ لا بدَّ أن يُرى.
6. **خطٌّ عربيٌّ مجّانيّ** (Noto Sans Arabic، برخصةِ SIL OFL) في إيداعٍ (commit) منفصلٍ يستطيعُ المشرفُ حذفَه بسهولة.

## تنبيه

تُعَدُّ الترجماتُ بمساعدةِ أدواتِ الذكاء الاصطناعي وتُراجَعُ مراجعةً مستقلّة، لكنَّ مراجعةَ متحدِّثٍ أصليٍّ مفيدةٌ دائمًا. إن وجدتَ مصطلحًا خاطئًا فافتحْ issue أو PR.
