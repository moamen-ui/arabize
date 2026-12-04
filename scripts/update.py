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

LIST_AR = f"""# قائمة المساهمات

[English](LIST.en.md) · [الرئيسية](README.md)

الإجمالي: **{total}** طلب دمج (PR): **{merged}** مدموج، **{opened}** مفتوح، **{closed}** مغلق بدون دمج.
القائمة بتتحدّث من GitHub مباشرة عن طريق `python3 scripts/update.py`.

{table(True)}
عايز تضيف مشروع للقائمة؟ شوف [دليل المشاركة](CONTRIBUTING.md).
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

مشروع مفتوح لتعريب البرامج مفتوحة المصدر: ترجمة الواجهات، ودعم الكتابة من اليمين لليسار (RTL)، وخطوط عربية مناسبة، والتوثيق بالعربي.

أنا مؤمن عبدالرؤف (moamen-ui)، مطوّر واجهات. بشتغل على إن البرامج اللي بنستخدمها كل يوم تبقى متاحة بشكل محترم لقارئ العربية. الهدف: **100 طلب دمج** في مشاريع حقيقية ليها مستخدمين.

## الأرقام

| إجمالي الطلبات | مدموج | مفتوح | مغلق بدون دمج |
|---|---|---|---|
| {total} | {merged} | {opened} | {closed} |

[القائمة الكاملة لكل المساهمات](LIST.md)

## اللي اتدمج

{merged_ar}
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
