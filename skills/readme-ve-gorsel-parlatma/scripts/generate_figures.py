#!/usr/bin/env python3
"""Generate publication-grade Hero Charts (EN & TR) and English Figures 1 & 2.

Every number is sourced verbatim from Tables 2, 6, 7, 9, 10 and Sections 5.6-5.7
of the verified manuscript (main_en.tex / main_tr.tex).
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

OUT_DIR = Path(__file__).resolve().parents[4] / "LaTeX_Guncel" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.9


def fmt_num(val: float, tr: bool = False, sign: bool = False, decimals: int = 1) -> str:
    prefix = "+" if (sign and val > 0) else ("−" if val < 0 else "")
    s = f"{abs(val):.{decimals}f}"
    if tr:
        s = s.replace(".", ",")
    return f"{prefix}{s}"


def make_hero_chart(lang: str = "en") -> Path:
    tr = lang == "tr"
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(14.5, 6.2), dpi=300,
        gridspec_kw={"width_ratios": [1.08, 1.0], "wspace": 0.30}
    )
    fig.patch.set_facecolor("#FFFFFF")

    # ── PANEL A: Robustness vs. Answering-Bias Trade-off (Table 10) ───────────
    # Exact 3-seed means ± SD from Table 10 (retrained runs)
    points = [
        ("C3", "C3\n(Taban)" if tr else "C3\n(Baseline)", 59.49, 2.22, 89.34, 0.36, "#475569", "o", (-34, -26)),
        ("C6", "C6\n(Zor artırma)" if tr else "C6\n(Hard dist.)", 82.30, 0.36, 66.70, 5.47, "#DC2626", "s", (-64, -14)),
        ("R25", "R25\n(r=0,25)" if tr else "R25\n(r=0.25)", 81.60, 1.46, 89.54, 1.14, "#D97706", "^", (12, -16)),
        ("R50", "R50\n(r=0,50 ★)" if tr else "R50\n(r=0.50 ★)", 80.94, 0.69, 91.56, 0.68, "#059669", "D", (12, 4)),
        ("C7", "C7\n(r=1,0 ikiz)" if tr else "C7\n(r=1.0 twins)", 78.98, 1.10, 93.28, 0.65, "#2563EB", "P", (-78, -6)),
    ]

    # Ideal corner highlight
    ideal_rect = FancyBboxPatch(
        (76.8, 88.0), 10.6, 11.2,
        boxstyle="round,pad=0.3,rounding_size=0.8",
        facecolor="#ECFDF5", edgecolor="#A7F3D0", linewidth=1.0, zorder=0
    )
    ax1.add_patch(ideal_rect)
    ax1.text(
        87.0, 98.4,
        "İdeal Bölge\n(dayanıklı + çekimser)" if tr else "Ideal Region\n(robust + abstaining)",
        ha="right", va="top", fontsize=7.9, color="#047857", fontweight="bold", zorder=1
    )

    # Trajectory arrows: C3 -> C6 (gain + bias drop), C6 -> R25 -> R50 -> C7 (recovery)
    ax1.annotate(
        "", xy=(81.5, 67.5), xytext=(60.4, 88.4),
        arrowprops=dict(arrowstyle="->,head_width=0.35,head_length=0.55",
                        color="#DC2626", lw=1.8, ls="--", connectionstyle="arc3,rad=0.14"),
        zorder=2
    )
    ax1.text(
        69.0, 74.2,
        "+22,8 F1 kazanç\n−22,6 puan çekimserlik kaybı!" if tr else "+22.8 F1 gain\n−22.6 pt abstention drop!",
        fontsize=8.2, color="#B91C1C", fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#FEF2F2", edgecolor="#FECACA", lw=0.8),
        zorder=4
    )

    # Recovery path C6 -> R25 -> R50 -> C7
    rx = [82.30, 81.60, 80.94, 78.98]
    ry = [66.70, 89.54, 91.56, 93.28]
    ax1.plot(rx, ry, color="#059669", lw=1.7, ls="-", alpha=0.85, zorder=2)
    ax1.annotate(
        "", xy=(81.65, 87.8), xytext=(82.22, 69.2),
        arrowprops=dict(arrowstyle="->,head_width=0.32,head_length=0.5", color="#059669", lw=1.7),
        zorder=3
    )
    ax1.text(
        85.6, 78.8,
        "Cevaplanamaz\nikizler yanlılığı\ngiderir" if tr else "Unanswerable\ntwins restore\nabstention",
        fontsize=7.9, color="#047857", fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#F0FDF4", edgecolor="#BBF7D0", lw=0.8),
        zorder=4
    )

    for code, label, x, xsd, y, ysd, col, mk, (dx, dy) in points:
        ax1.errorbar(
            x, y, xerr=xsd, yerr=ysd, fmt="none",
            ecolor=col, elinewidth=1.2, capsize=3, alpha=0.55, zorder=3
        )
        sz = 95 if code in ("C3", "C6", "R50") else 78
        ax1.scatter(x, y, s=sz, color=col, marker=mk, edgecolors="#FFFFFF", linewidths=1.1, zorder=5)
        ax1.annotate(
            label, xy=(x, y), xytext=(dx, dy), textcoords="offset points",
            fontsize=8.3, fontweight="bold", color=col,
            ha="left", va="center", zorder=6
        )

    ax1.set_xlim(53.5, 89.0)
    ax1.set_ylim(58, 100.8)
    ax1.grid(True, linestyle=":", linewidth=0.7, color="#CBD5E1", alpha=0.8)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.set_xlabel(
        "AddSent Adversaryal F1 (%, yüksek daha iyi →)" if tr else "AddSent Adversarial F1 (%, higher is better →)",
        fontsize=9.5, fontweight="bold", color="#1E293B", labelpad=8
    )
    ax1.set_ylabel(
        "T3b Cevaplanamaz Kontrol Çekimserliği (%, yüksek daha iyi ↑)" if tr else "T3b Unanswerable Control Abstention (%, higher is better ↑)",
        fontsize=9.3, fontweight="bold", color="#1E293B", labelpad=8
    )
    ax1.set_title(
        "A. Dayanıklılık–Yanlılık Takası (SQuAD 2.0, 3-seed ± ss)" if tr else "A. Robustness vs. Answering-Bias Trade-off (SQuAD 2.0, 3-seed ± SD)",
        fontsize=10.5, fontweight="bold", color="#0F172A", loc="left", pad=10
    )

    # ── PANEL B: Gain vs. Cost Replication Across Settings (Tables 7, 9, 10) ──
    categories_en = [
        "AdversarialQA\n(Human, T2)",
        "Natural Questions\n(N3 → N6)",
        "DeBERTaV3-large\n(Scale, C3→C6)",
        "Two Human Distr.\n(T7 / T7b)",
        "Start Position\n(T1 / T3b)",
        "AddSent Base\n(SQuAD, C3→C6)",
    ]
    categories_tr = [
        "AdversarialQA\n(İnsan yazımı, T2)",
        "Natural Questions\n(N3 → N6)",
        "DeBERTaV3-large\n(Ölçek, C3→C6)",
        "İki İnsan D.D.\n(T7 / T7b)",
        "Paragraf Başı\n(T1 / T3b)",
        "AddSent Temel\n(SQuAD, C3→C6)",
    ]
    cats = categories_tr if tr else categories_en

    adv_gains = [-0.04, 26.48, 22.61, 26.30, 26.55, 22.81]
    ctrl_drops = [np.nan, -72.82, -22.17, -14.30, -22.65, -22.65]

    y_pos = np.arange(len(cats))
    bar_h = 0.35

    ax2.axvline(0, color="#334155", linewidth=1.0, zorder=2)

    ax2.barh(
        y_pos + bar_h / 2, adv_gains, height=bar_h,
        color="#2563EB", alpha=0.90, edgecolor="#FFFFFF", linewidth=0.6,
        label="Adversaryal F1 farkı (Δ F1)" if tr else "Adversarial F1 gain (Δ F1)",
        zorder=3
    )
    valid_idx = [i for i, v in enumerate(ctrl_drops) if not np.isnan(v)]
    ax2.barh(
        [y_pos[i] - bar_h / 2 for i in valid_idx],
        [ctrl_drops[i] for i in valid_idx],
        height=bar_h, color="#DC2626", alpha=0.88, edgecolor="#FFFFFF", linewidth=0.6,
        label="Cevaplanamaz kontrolde çekimserlik kaybı (Δ puan)" if tr else "Unanswerable control abstention drop (Δ pts)",
        zorder=3
    )

    for i, g in enumerate(adv_gains):
        if i == 0:
            note = "−0,04 (H2 ret: s44 −1,72)" if tr else "−0.04 (H2 fails: s44 −1.72)"
            ax2.text(2.0, y_pos[i] + bar_h / 2, note, va="center", ha="left",
                     fontsize=7.8, color="#64748B", style="italic", fontweight="bold")
        else:
            ax2.text(g + 1.4, y_pos[i] + bar_h / 2, fmt_num(g, tr=tr, sign=True),
                     va="center", ha="left", fontsize=8.3, color="#1D4ED8", fontweight="bold")

    for i in valid_idx:
        d = ctrl_drops[i]
        ax2.text(d - 1.6, y_pos[i] - bar_h / 2, fmt_num(d, tr=tr, sign=False),
                 va="center", ha="right", fontsize=8.3, color="#B91C1C", fontweight="bold")

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(cats, fontsize=8.5, color="#1E293B", fontweight="bold")
    ax2.set_xlim(-94, 48)
    ax2.grid(True, axis="x", linestyle=":", linewidth=0.7, color="#CBD5E1", alpha=0.8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.set_xlabel(
        "Artırılmış − Taban Farkı (puan, 3-seed ortalaması)" if tr else "Augmented − Baseline Difference (points, 3-seed mean)",
        fontsize=9.3, fontweight="bold", color="#1E293B", labelpad=8
    )
    ax2.set_title(
        "B. Kazanç ve Bedel Ölçek, Saldırı ve Veri Setinde Yinelenir" if tr else "B. Both Gain & Bias Cost Replicate Across Attacks, Scale & NQ",
        fontsize=10.5, fontweight="bold", color="#0F172A", loc="left", pad=10
    )
    ax2.legend(loc="lower left", frameon=True, facecolor="#F8FAFC", edgecolor="#E2E8F0", fontsize=7.9)

    # Super title & footer note
    fig.suptitle(
        "Zor Dikkat Dağıtıcılar Adversaryal F1'i +23 Puan Artırır — Ama Gizli Bir Cevap Verme Yanlılığı Yaratır"
        if tr else
        "Hard Distractors Boost Adversarial F1 by +23 pts — at the Cost of a Hidden Answering Bias",
        fontsize=13.2, fontweight="bold", color="#0F172A", y=0.975
    )
    fig.text(
        0.5, 0.915,
        "SQuAD 2.0 & Natural Questions · Sızıntısız 22-makale holdout protokolü · 3 ön kayıt turu (Tablo 7, 9 ve 10 verileri)"
        if tr else
        "SQuAD 2.0 & Natural Questions · Leakage-free 22-article holdout protocol · Three pre-registration rounds (Tables 7, 9 & 10)",
        ha="center", fontsize=9.2, color="#475569"
    )

    fig.subplots_adjust(top=0.83, bottom=0.13, left=0.07, right=0.97)
    out = OUT_DIR / f"hero_chart_{lang}.png"
    fig.savefig(out, dpi=300, facecolor="#FFFFFF")
    plt.close(fig)
    return out


def make_figure1_en() -> Path:
    """Clean English version of Figure 1 matching sekil1_deney_hatti.png layout."""
    fig, ax = plt.subplots(figsize=(11.5, 6.6), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    ax.text(
        0.35, 6.82,
        "All decision parameters are fitted on holdout; validation is used for reporting only",
        fontsize=13.2, fontweight="bold", color="#0F172A", ha="left", va="center"
    )

    def draw_box(x, y, w, h, title, body, highlight=False):
        fc = "#EFF6FF" if highlight else "#FAFAF9"
        ec = "#2563EB" if highlight else "#A8A29E"
        lw = 2.0 if highlight else 1.1
        box = FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.06,rounding_size=0.18",
            facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
        )
        ax.add_patch(box)
        ax.text(x + w / 2, y + h * 0.68, title, ha="center", va="center",
                fontsize=10.6, fontweight="bold", color="#0F172A", zorder=3)
        ax.text(x + w / 2, y + h * 0.30, body, ha="center", va="center",
                fontsize=9.1, color="#44403C", linespacing=1.35, zorder=3)

    w, h = 3.35, 1.35
    xs = [0.4, 4.32, 8.25]
    ys = [4.95, 2.65, 0.35]

    # Row 1
    draw_box(xs[0], ys[0], w, h, "Data", "SQuAD 2.0 (Hugging Face)\nAdversarial SQuAD (JSON)")
    draw_box(xs[1], ys[0], w, h, "Preprocessing", "Question trimming\n8 offset corrections")
    draw_box(xs[2], ys[0], w, h, "Article-disjoint split", "train_main 420 · holdout 22\nvalidation 35 articles")

    # Row 2
    draw_box(xs[0], ys[1], w, h, "Logits & predictions", "holdout · validation\nAddSent · AddOneSent")
    draw_box(xs[1], ys[1], w, h, "Fine-tuning", "Backbone + span head\n+ joint verifier · external (C5)")
    draw_box(xs[2], ys[1], w, h, "Augmentation", "C4: easy sentence + paraphrase\nC6: hard, topic-matched distractor")

    # Row 3
    draw_box(xs[0], ys[2], w, h, "Ensemble", "3 seeds, logit averaging\nShared tokenizer")
    draw_box(xs[1], ys[2], w, h, "Decision rules", "Fitted on holdout only\ntuned · Platt · +ls · fusion", highlight=True)
    draw_box(xs[2], ys[2], w, h, "Evaluation", "Validation: EM, F1, ECE, CI\nAdversarial: F1, abstention")

    arrow_kw = dict(arrowstyle="-|>,head_width=0.22,head_length=0.35", color="#A8A29E", lw=1.25)

    def arr(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=arrow_kw, zorder=1)

    # Row 1 left -> right
    arr(xs[0] + w + 0.06, ys[0] + h / 2, xs[1] - 0.06, ys[0] + h / 2)
    arr(xs[1] + w + 0.06, ys[0] + h / 2, xs[2] - 0.06, ys[0] + h / 2)

    # Row 1 right -> Row 2 right (C4, C6)
    arr(xs[2] + w * 0.72, ys[0] - 0.06, xs[2] + w * 0.72, ys[1] + h + 0.06)
    ax.text(xs[2] + w * 0.72 + 0.14, 4.48, "C4, C6", fontsize=9.0, color="#44403C", va="center")

    # Dashed bypass: Row 1 right -> Row 2 middle (C1-C3, C5)
    bx1 = xs[2] + w * 0.25
    by_mid = 4.38
    bx2 = xs[1] + w * 0.68
    ax.plot([bx1, bx1, bx2], [ys[0] - 0.06, by_mid, by_mid], color="#A8A29E", lw=1.25, ls="--", zorder=1)
    ax.annotate("", xy=(bx2, ys[1] + h + 0.06), xytext=(bx2, by_mid),
                arrowprops=dict(arrowstyle="-|>,head_width=0.22,head_length=0.35", color="#A8A29E", lw=1.25, ls="--"), zorder=1)
    ax.text(bx1 - 0.15, by_mid + 0.17, "C1–C3, C5 (no augmentation)", fontsize=8.8, color="#57534E", ha="right")

    # Row 2 right -> middle -> left
    arr(xs[2] - 0.06, ys[1] + h / 2, xs[1] + w + 0.06, ys[1] + h / 2)
    arr(xs[1] - 0.06, ys[1] + h / 2, xs[0] + w + 0.06, ys[1] + h / 2)

    # Row 2 left -> Row 3 left
    arr(xs[0] + w * 0.5, ys[1] - 0.06, xs[0] + w * 0.5, ys[2] + h + 0.06)

    # Row 3 left -> middle -> right
    arr(xs[0] + w + 0.06, ys[2] + h / 2, xs[1] - 0.06, ys[2] + h / 2)
    arr(xs[1] + w + 0.06, ys[2] + h / 2, xs[2] - 0.06, ys[2] + h / 2)

    out = OUT_DIR / "sekil1_deney_hatti_en.png"
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.18, facecolor="#FFFFFF")
    plt.close(fig)
    return out


def make_figure2_en() -> Path:
    """Clean English dumbbell chart matching sekil2_cekimserlik.png & Table 6."""
    # Exact values from Table 6 (main_en.tex lines 334-342)
    labels = [
        "C0 BERT-base",
        "C1 RoBERTa-base",
        "C2 DeBERTaV3-base",
        "C3 + verifier",
        "C4 + easy augmentation",
        "C5 C2 + external verifier",
        "C6 + hard augmentation",
        "L1 DeBERTaV3-large",
    ]
    orig = [10.10, 8.53, 4.67, 5.23, 5.27, 4.13, 4.40, 3.30]
    var = [23.48, 41.81, 32.07, 34.45, 31.28, 34.08, 7.59, 25.47]

    y = np.arange(len(labels))[::-1]
    fig, ax = plt.subplots(figsize=(10.6, 6.2), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    for i in range(len(labels)):
        ax.plot([orig[i], var[i]], [y[i], y[i]], color="#C7C2B8", lw=2.2, zorder=2)

    ax.scatter(orig, y, s=95, color="#B8B3A8", zorder=4, label="Original (clean) question")
    ax.scatter(var, y, s=110, color="#2563EB", zorder=5, label="Distractor-added variant")

    for i in range(len(labels)):
        if labels[i].startswith("C6"):
            ax.text(var[i] + 1.5, y[i], f"{orig[i]:.1f}% → {var[i]:.1f}%",
                    va="center", ha="left", fontsize=9.3, fontweight="bold", color="#0F172A")
        else:
            ax.text(orig[i] - 1.1, y[i], f"{orig[i]:.1f}%",
                    va="center", ha="right", fontsize=9.0, color="#57534E")
            ax.text(var[i] + 1.2, y[i], f"{var[i]:.1f}%",
                    va="center", ha="left", fontsize=9.3, fontweight="bold", color="#0F172A")

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.8, color="#0F172A")
    ax.set_xlim(0, 50)
    ax.set_xticks([0, 10, 20, 30, 40, 50])
    ax.set_xticklabels(["0%", "10%", "20%", "30%", "40%", "50%"], fontsize=9.2, color="#44403C")
    ax.grid(True, axis="x", color="#E5E7EB", lw=0.9, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#D1D5DB")
    ax.spines["bottom"].set_color("#D1D5DB")
    ax.tick_params(axis="y", length=0, pad=10)
    ax.set_xlabel("Abstention rate (%)", fontsize=9.8, color="#334155", labelpad=8, loc="right")

    ax.legend(loc="upper center", bbox_to_anchor=(0.45, 1.09), ncol=2, frameon=False, fontsize=9.4)
    fig.suptitle(
        "Distractor sentences increase abstention 2–8×; hard augmentation (C6) reduces it to 7.6%",
        fontsize=12.4, fontweight="bold", color="#0F172A", x=0.05, ha="left", y=0.98
    )
    fig.text(
        0.05, 0.922,
        "AddSent (all questions answerable); abstention rate (%), 3-seed mean (C0 and L1 single seed; rule fitted on holdout)",
        fontsize=9.1, color="#57534E", ha="left"
    )
    fig.subplots_adjust(top=0.82, bottom=0.12, left=0.25, right=0.96)
    out = OUT_DIR / "sekil2_cekimserlik_en.png"
    fig.savefig(out, dpi=300, facecolor="#FFFFFF")
    plt.close(fig)
    return out


if __name__ == "__main__":
    p1 = make_hero_chart("en")
    p2 = make_hero_chart("tr")
    p3 = make_figure1_en()
    p4 = make_figure2_en()
    for p in (p1, p2, p3, p4):
        print("Generated:", p)
