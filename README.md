# تعريب

[English](README.en.md)

مشروع مفتوح لتعريب البرامج مفتوحة المصدر: ترجمة الواجهات، ودعم الكتابة من اليمين لليسار (RTL)، وخطوط عربية مناسبة، والتوثيق بالعربي.

أنا مؤمن عبدالرؤف (moamen-ui)، مطوّر واجهات. بشتغل على إن البرامج اللي بنستخدمها كل يوم تبقى متاحة بشكل محترم لقارئ العربية. الهدف: **100 طلب دمج** في مشاريع حقيقية ليها مستخدمين.

## الأرقام

| إجمالي الطلبات | مدموج | مفتوح | مغلق بدون دمج |
|---|---|---|---|
| 54 | 14 | 39 | 1 |

[القائمة الكاملة لكل المساهمات](LIST.md)

## اللي اتدمج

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

## ازاي تشارك

- جرّب [الـPrompt الجاهز](PROMPT.md): بيخلّي مساعد الذكاء الاصطناعي بتاعك يقرا سياسة المشروع الأول، ويقرر هل ينفع يساهم ولا لأ، وبعدين يجهّز الـPR بنفس الطريقة اللي بنشتغل بيها.
- اقرا [دليل المشاركة](CONTRIBUTING.md) لو عايز تفهم القواعد والطريقة.
- عندك مشروع محتاج تعريب؟ [افتح اقتراح](../../issues/new?template=suggest-repo.yml).

## طريقتنا في الشغل (باختصار)

1. **نقرا سياسة المشروع قبل أي حاجة**: ملفات المساهمة، وسياسة الذكاء الاصطناعي، والـCLA/DCO. لو المشروع بيمنع الـPRs المكتوبة بمساعدة AI، بنحترم ده ومنفتحش PR.
2. **ننافس على القيمة مش على العدد**: مشاريع حقيقية ليها مستخدمين، مش أي مشروع. ومبنشتغلش على مشاريع الموسيقى والأفلام والستريمنج.
3. **نكشف استخدام الذكاء الاصطناعي بصراحة** في كل PR، وما نقولش إننا راجعنا أو جرّبنا حاجة ما عملناهاش.
4. **الـRTL بخصائص CSS المنطقية** (`margin-inline-start` بدل `margin-left`)، مش بملف CSS منفصل لليمين.
5. **صور اختبار** على كل PR فيه واجهة، لأن الـRTL لازم يتشاف.
6. **خط عربي مجاني** (Noto Sans Arabic، رخصة SIL OFL) في commit منفصل، يقدر المشرف يشيله بسهولة.

## تنبيه

الترجمات بتتجهّز بمساعدة أدوات ذكاء اصطناعي وبتتراجع بمراجعات مستقلة، بس مراجعة متحدّث أصلي بتفيد دايمًا. لو شفت مصطلح غلط، افتح issue أو PR.
