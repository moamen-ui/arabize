# Arabic style guide

Rules for translating software into Arabic. Read before translating; apply consistently.

## Language
- Modern Standard Arabic (Fusha). No dialect words (not "ده", "عشان", "كده", "دلوقتي").
- Natural, not word-for-word. Translate the meaning of the sentence in its place on the screen.
- Same tone across the app: polite and short, imperative for buttons and verbal noun for labels (حفظ، إلغاء، حذف).
- Address the user consistently (masculine generic form is the norm in software; avoid mixing).

## Terms
- Use [GLOSSARY.csv](GLOSSARY.csv) when the context matches; add a row for new terms. The same English word can need a different Arabic word in another product: check the `context` column.
- Keep brand names, product names, code, commands, file names and protocol names in Latin letters (Docker, JSON, API, HTTP).
- Do not translate placeholders, tags or keys.

## Numbers and plurals
- Arabic has six plural forms: zero, one, two, few, many, other. Use the framework's plural mechanism (ICU, i18next, gettext `nplurals=6`, CLDR) when available.
- When the framework has no plurals, avoid a singular noun after a variable count: rewrite label-first ("عدد الملفات: {n}") or use count-neutral wording.
- Digits: follow the project's choice (Western 0-9 is the safe default unless the project localizes digits).

## Punctuation
- Arabic comma ، and question mark ؟; the Arabic full stop is the normal period "." in UI strings unless the project prefers ۔.
- Keep "..." for ellipsis. Do not leave a space before punctuation.
- Quotes: use one style consistently (“ ”) inside a file.

## Layout
- Text that must stay LTR (URLs, emails, passwords, code, numbers with units) keeps `dir="ltr"`.
- Check long strings in buttons, tabs and table headers; Arabic is often shorter or longer than English: look at the real UI.
