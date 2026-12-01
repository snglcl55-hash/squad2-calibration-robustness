#!/usr/bin/env python3
"""Post-paper compliance audit script for single-file LaTeX manuscripts."""

import os
import re
import sys
from pathlib import Path


def strip_latex(text: str) -> str:
    text = re.sub(r"(?<!\\)%.*", "", text)
    text = re.sub(r"\\(cite[tp]?|ref|label|eqref)\{[^}]*\}", "", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", text)
    text = re.sub(r"[{}~]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_section(tex: str, pattern: str) -> str:
    m = re.search(pattern, tex, re.S)
    if not m:
        return ""
    start = m.end()
    next_sec = re.search(r"\\(sub)?section\*?\{", tex[start:])
    end = start + next_sec.start() if next_sec else len(tex)
    return tex[start:end]


def main() -> int:
    if len(sys.argv) < 4:
        print("Usage: audit_paper.py <main.tex> <refs.bib> <Target Journal Name>")
        return 2

    tex_path = Path(sys.argv[1])
    bib_path = Path(sys.argv[2])
    target_journal = sys.argv[3]

    tex = tex_path.read_text(encoding="utf-8")
    bib = bib_path.read_text(encoding="utf-8")

    failures = 0
    warnings = 0

    def report(status: str, label: str, detail: str) -> None:
        nonlocal failures, warnings
        if status == "FAIL":
            failures += 1
        elif status == "WARN":
            warnings += 1
        print(f"[{status}] {label}: {detail}")

    # 1. Single .tex file check (no \input or \include)
    splits = re.findall(r"\\(?:input|include)\{[^}]+\}", tex)
    report("PASS" if not splits else "FAIL", "Single .tex file",
           "No section splits found" if not splits else f"Found splits: {splits}")

    # 2. Target journal field
    jm = re.search(r"\\journal\{([^}]*)\}", tex)
    jval = jm.group(1).strip() if jm else ""
    report("PASS" if target_journal.lower() in jval.lower() else "FAIL",
           "Target journal field", f"\\journal{{{jval}}}")

    # 3. Unified affiliation & ORCIDs
    affils = re.findall(r"\\affiliation\[([^\]]+)\]", tex)
    authors = re.findall(r"\\author\[([^\]]+)\]", tex)
    unified = len(set(affils)) == 1 and len(set(authors)) == 1 and affils[0] == authors[0]
    report("PASS" if unified else "FAIL", "Unified affiliation",
           f"authors={authors}, affiliations={affils}")

    orcids = sorted(set(re.findall(r"000\d-\d{4}-\d{4}-\d{3}[\dX]", tex)))
    has_placeholder_orcid = "0000-0000-0000-0000" in tex
    if len(orcids) >= len(authors) and not has_placeholder_orcid:
        report("PASS", "Author ORCIDs", f"Found {len(orcids)} ORCIDs: {orcids}")
    elif len(orcids) >= len(authors) and has_placeholder_orcid:
        report("WARN", "Author ORCIDs", f"Placeholder ORCID present (replace when registered): {orcids}")
    else:
        report("FAIL", "Author ORCIDs", f"Expected {len(authors)} ORCIDs, found {orcids}")

    # 4. Abstract word limit (150-250 for Computational Linguistics) & Keywords (3-6)
    ab_m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    ab_words = len(strip_latex(ab_m.group(1)).split()) if ab_m else 0
    report("PASS" if 150 <= ab_words <= 250 else "FAIL",
           "Abstract word count (150-250)", f"{ab_words} words")

    kw_m = re.search(r"\\begin\{keyword\}(.*?)\\end\{keyword\}", tex, re.S)
    kw_count = len([k.strip() for k in kw_m.group(1).split("\\sep") if k.strip()]) if kw_m else 0
    report("PASS" if 3 <= kw_count <= 6 else "FAIL",
           "Keywords count (3-6)", f"{kw_count} keywords")

    # 5. Contributions <= 3 items
    contrib_sec = extract_section(tex, r"\\subsection\{(?:Contributions|Katkılar)\}")
    contrib_items = re.findall(r"\\item\b", contrib_sec)
    report("PASS" if 1 <= len(contrib_items) <= 3 else "FAIL",
           "Contributions count (<=3)", f"{len(contrib_items)} items")

    # 5. Conclusion longer than Limitations
    lim_sec = extract_section(tex, r"\\subsection\{(?:Limitations[^}]*|Sınırlılıklar[^}]*)\}")
    concl_sec = extract_section(tex, r"\\section\{(?:Conclusion|Sonuç)\}")
    lim_words = len(strip_latex(lim_sec).split())
    concl_words = len(strip_latex(concl_sec).split())
    report("PASS" if concl_words > lim_words and concl_words >= 300 else "FAIL",
           "Conclusion > Limitations",
           f"Conclusion={concl_words} words, Limitations={lim_words} words")

    # 6. AI Declaration & Author Contributions
    has_ai = bool(re.search(r"(?:Declaration of generative AI|Üretken yapay zekâ|Yapay Zekâ Beyanı)", tex, re.I))
    has_ac = bool(re.search(r"(?:Author contributions|Yazar katkıları)", tex, re.I))
    has_old_placeholder = "[to be confirmed" in tex or "[yazarlar tarafından doğrulanacak]" in tex
    report("PASS" if has_ai else "FAIL", "AI Declaration", "Present" if has_ai else "Missing")
    report("PASS" if (has_ac and not has_old_placeholder) else "FAIL",
           "Author Contributions", "Confirmed text present" if (has_ac and not has_old_placeholder) else "Missing or placeholder")

    # 7. Target journal citations in bib & cited in tex
    bib_entries = re.findall(r"@\w+\{([^,]+),(.*?)\n\}", bib, re.S)
    journal_keys = []
    for key, body in bib_entries:
        if re.search(rf"journal\s*=\s*[\{{\"']{re.escape(target_journal)}[\}}\"']", body, re.I):
            journal_keys.append(key.strip())
    cited_keys = set()
    for m in re.findall(r"\\cite[a-z]*\{([^}]+)\}", tex):
        for k in m.split(","):
            cited_keys.add(k.strip())
    cited_journal_keys = [k for k in journal_keys if k in cited_keys]
    report("PASS" if len(cited_journal_keys) >= 3 else "FAIL",
           f"Citations from {target_journal}",
           f"{len(cited_journal_keys)} cited: {cited_journal_keys}")

    # 8. Referenced figures exist
    figs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex)
    missing_figs = [f for f in figs if not (tex_path.parent / f).exists()]
    report("PASS" if not missing_figs else "FAIL", "Figure files exist",
           f"All {len(figs)} figures verified" if not missing_figs else f"Missing: {missing_figs}")

    # 9. Check hardcoded Table/Figure references and malformed \\ref{
    hardcoded = re.findall(r"\b(?:Table|Figure|Tablo|Şekil)\s+\d+", tex)
    malformed_refs = re.findall(r"\\\\ref\{", tex)
    report("PASS" if (not hardcoded and not malformed_refs) else "FAIL",
           "Dynamic cross-references",
           "All Table/Figure \\ref commands valid" if (not hardcoded and not malformed_refs)
           else f"hardcoded={hardcoded[:5]}, malformed={len(malformed_refs)}")

    print(f"\nSummary for {tex_path.name}: {failures} FAIL, {warnings} WARN")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
