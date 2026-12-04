#!/usr/bin/env python3
"""Rebuild README.md, README.en.md, LIST.md and LIST.en.md from prs.json.

Live PR state comes from the GitHub CLI (`gh`). Run: python3 scripts/update.py
"""
import json, subprocess, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
prs = json.loads((root / "prs.json").read_text())
REPO = "moamen-ui/taareeb"

def state(repo, n):
    out = subprocess.run(
        ["gh", "pr", "view", str(n), "--repo", repo, "--json", "state"],
        capture_output=True, text=True)
    if out.returncode:
        return "UNKNOWN"
    return json.loads(out.stdout)["state"]

def kind(what):
    w = what.lower()
    if "readme" in w:
        return "docs"
    if any(k in w for k in ("rtl", "direction", "logical")):
        return "rtl"
    return "translation"

KIND_AR = {"translation": "ترجمة", "rtl": "دعم RTL", "docs": "توثيق"}
KIND_EN = {"translation": "Translation", "rtl": "RTL", "docs": "Docs"}
ST_AR = {"MERGED": "مدموج", "OPEN": "مفتوح", "CLOSED": "مغلق", "UNKNOWN": "؟"}
ST_EN = {"MERGED": "Merged", "OPEN": "Open", "CLOSED": "Closed", "UNKNOWN": "?"}
ORDER = {"MERGED": 0, "OPEN": 1, "CLOSED": 2, "UNKNOWN": 3}

items = []
for p in prs:
    items.append({**p, "state": state(p["repo"], p["pr"]), "kind": kind(p["what"])})
items.sort(key=lambda x: ORDER[x["state"]])
total = len(items)
merged = sum(i["state"] == "MERGED" for i in items)
opened = sum(i["state"] == "OPEN" for i in items)
closed = sum(i["state"] == "CLOSED" for i in items)

def row(i, ar):
    name = i["repo"].split("/")[1]
    k = (KIND_AR if ar else KIND_EN)[i["kind"]]
    s = (ST_AR if ar else ST_EN)[i["state"]]
    return (f"| [{name}](https://github.com/{i['repo']}) | {k} | {i['what']} | "
            f"[#{i['pr']}](https://github.com/{i['repo']}/pull/{i['pr']}) | {s} |")

def table(ar, only=None):
    head = ("| المشروع | النوع | التفاصيل | الـPR | الحالة |\n|---|---|---|---|---|\n" if ar else
            "| Project | Type | Details | PR | Status |\n|---|---|---|---|---|\n")
    rows = [row(i, ar) for i in items if only is None or i["state"] == only]
    return head + "\n".join(rows) + "\n"

LIST_AR = f"""# قائمةُ المساهمات

[English](LIST.en.md) · [الرئيسية](README.md)

الإجمالي: **{total}** طلبُ دمجٍ (PR): **{merged}** مدموج، و**{opened}** مفتوح، و**{closed}** مغلقٌ دون دمج.
تُحدَّث حالةُ كلِّ طلبٍ من GitHub مباشرةً بالأمر `python3 scripts/update.py`.

{table(True)}
تريد إضافةَ مشروعٍ إلى القائمة؟ راجعْ [دليل المشاركة](CONTRIBUTING.md).
"""

LIST_EN = f"""# All contributions

[العربية](LIST.md) · [Home](README.en.md)

Total: **{total}** pull requests: **{merged}** merged, **{opened}** open, **{closed}** closed without merge.
The state of each PR is read from GitHub by `python3 scripts/update.py`.

{table(False)}
Want to add a project to the list? See the [contributing guide](CONTRIBUTING.md).
"""

merged_ar = table(True, "MERGED")
merged_en = table(False, "MERGED")

README_AR = f"""# تعريب

[English](README.en.md)

مشروعٌ مفتوح لتعريبِ البرمجيّات مفتوحةِ المصدر: ترجمةُ الواجهات، ودعمُ الكتابةِ من اليمينِ إلى اليسار (RTL)، واختيارُ خطوطٍ عربيّةٍ مناسبة، وتوثيقُ المشاريعِ بالعربيّة.

أنا مؤمن عبدالرؤف (moamen-ui)، مطوّرُ واجهات. أعملُ على أن تكونَ البرامجُ التي نستخدمها كلَّ يومٍ متاحةً بصورةٍ لائقةٍ لقارئِ العربيّة. الهدف: **100 طلبِ دمجٍ** في مشاريعَ حقيقيّةٍ لها مستخدمون.

## الأرقام

| إجمالي الطلبات | المدموجة | المفتوحة | المغلقة دون دمج |
|---|---|---|---|
| {total} | {merged} | {opened} | {closed} |

[القائمة الكاملة لجميع المساهمات](LIST.md)

## ما تمّ دمجُه

{merged_ar}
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
"""

README_EN = f"""# Taareeb (تعريب)

[العربية](README.md)

An open project to bring open source software to Arabic: UI translations, right-to-left (RTL) support, suitable Arabic fonts, and Arabic docs.

I am Moamen (moamen-ui), a frontend developer. The goal is **100 merged pull requests** in real projects that have real users.

## Numbers

| Total PRs | Merged | Open | Closed without merge |
|---|---|---|---|
| {total} | {merged} | {opened} | {closed} |

[Full list of every contribution](LIST.en.md)

## Merged so far

{merged_en}
## How to take part

- Try the [ready-made prompt](PROMPT.md): it makes your AI assistant read the project's policy first, decide whether a contribution is welcome, and then prepare the PR the way we do.
- Read the [contributing guide](CONTRIBUTING.md) for the rules and the method.
- Have a project that needs Arabic? [Open a suggestion](../../issues/new?template=suggest-repo.yml).

## How we work (short)

1. **Read the project's policy first**: contribution files, AI policy, CLA/DCO. If a project forbids AI-assisted PRs, we respect that and do not open one.
2. **Value over count**: real projects with real users. We do not work on music, movie or streaming projects.
3. **Disclose AI use honestly** in every PR. Never claim a review or test that did not happen.
4. **RTL with CSS logical properties** (`margin-inline-start`, not `margin-left`), not a separate RTL stylesheet.
5. **Screenshots** of our testing on every UI PR. RTL has to be seen.
6. **A free Arabic font** (Noto Sans Arabic, SIL OFL) in its own commit that maintainers can drop.

## Note

Translations are prepared with AI tools and checked by independent reviews, but a native speaker's review always helps. If you see a wrong term, open an issue or a PR.
"""

(root / "LIST.md").write_text(LIST_AR)
(root / "LIST.en.md").write_text(LIST_EN)
(root / "README.md").write_text(README_AR)
(root / "README.en.md").write_text(README_EN)
print(f"{total} PRs, {merged} merged, {opened} open, {closed} closed")
