# -*- coding: utf-8 -*-
"""《第一次看清整个肾脏的血怎么流》配套图表

事实口径（法国国家健康与医学研究院，发表于《柳叶刀·医学影像与治疗学》）：
  · 新型超声技术首次实现人类肾脏血管网络及血流的完整可视化。
  · 绘制整个肾脏图像与完整血管结构定量数据，从最大动脉到微血管。
  · 尚处研究阶段，未进入临床常规应用。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "看见了什么",
        "从最大动脉，一直到微血管",
        source="来源：《柳叶刀·医学影像与治疗学》论文，经科技日报报道。尚处研究阶段。",
        punch="意义不在于「看见肾脏」，在于「看见每一根血管的血流」。",
        foot="事实来源：首次实现人类肾脏血管网络与血流的完整可视化，含定量数据。")

    flow(ax, [
        ("过去", "只能看到\n主肾动脉与大分支", GRAY),
        ("现在", "整个血管网络\n直到微血管", NAVY),
        ("多了什么", "每条血管的\n血流量化数据", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "这件事为什么难", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("血管太细", "从肾动脉到毛细血管，直径跨越几个数量级，最小的只有几微米。"),
        ("血流太快", "肾脏每分钟约 1 升血流经过，成像容易糊。"),
        ("器官在动", "呼吸会让肾脏上下移动，产生运动伪影。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_看见了什么")


def fig2():
    fig, ax = page(
        "看清血流，有什么用",
        "从「看结构」到「看功能」",
        source="来源：基于技术特点的合理推断，非研究已证实的临床结论。",
        punch="很多肾病早期没症状，等指标异常时，损伤已经发生。",
        foot="说明：本文所述应用前景为推断，具体临床价值待进一步验证。")

    rows = [
        ("早期发现", "肾动脉狭窄等疾病早期无感，血流异常可能早于指标异常。", NAVY),
        ("功能评估", "不只是「结构有没有问题」，还能看「血流够不够」。", TEAL),
        ("手术规划", "肾脏手术需知血管走向，更精细的血管图可降低风险。", SLATE),
        ("研究价值", "定量血流数据可用于研究疾病进展与药物效果。", RED),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.090, 0.900, 0.100, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y - 0.040, note, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.112

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "肾功能损伤往往不可逆——早筛的价值，比新技术本身更重要。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_有什么用")


def fig3():
    fig, ax = page(
        "边界在哪",
        "「首次实现」不等于「马上能用」",
        source="来源：基于公开报道的边界说明。",
        punch="从论文到临床常规，通常需要几年时间。",
        foot="说明：本图为进展阶段的说明，不构成医疗建议。")

    columns(ax, [
        ("已经做到", NAVY, "研究层面",
         "· 首次实现完整可视化\n"
         "· 获得血管结构的定量数据\n"
         "· 覆盖大动脉到微血管\n"
         "· 论文已发表",
         "阶段", "学术突破。"),
        ("还没有", SLATE, "临床层面",
         "· 多中心验证\n"
         "· 监管审批\n"
         "· 样本规模未披露\n"
         "· 成本与操作便捷性待验证",
         "阶段", "距离常规检查\n还有距离。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_边界在哪")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
