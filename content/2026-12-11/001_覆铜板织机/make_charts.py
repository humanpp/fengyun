# -*- coding: utf-8 -*-
"""《卡住 AI 覆铜板的，是日本一种月产 200 台的织机》配套图表

事实口径：
  · 单张 M8 高速板价格约为普通 FR-4 的 10 倍；单台 AI 服务器 PCB 价值量为普通服务器 8 倍。
  · AI 用覆铜板均价 2026 约 165 美元、2027 约 282、2028 约 362。
  · 高端 Q 布须用日本丰田特定机型织机，月产能仅 200 余台。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, flow)


def fig1():
    fig, ax = page(
        "卡在哪一环",
        "2026 年覆铜板的四个数",
        source="来源：集微咨询 2026；中研普华 2026-12；新浪财经 2026-12-08。",
        punch="最硬的一道墙，不在产线上。",
        foot="说明：织机产能指特定机型，不等于该企业全部产能。")

    kpi_row(ax, [
        ("M8 板价", "约 10 倍", "相对普通 FR-4", RED),
        ("单台 AI 服务器 PCB", "约 8 倍", "相对普通服务器", NAVY),
        ("高端 CCL 交期", "4—6 个月", "库存近五年最低", SLATE),
        ("上游材料国产化率", "不足 10%", "M8/M9、HVLP 铜箔、石英布", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三样主材，同时偏紧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("玻纤布", "高端 Q 布要用日本丰田特定机型织机，月产能仅 200 余台。"),
        ("铜箔", "HVLP 超低轮廓等级，国产化率同样不足一成。"),
        ("树脂", "碳氢树脂供应集中，扩产周期长。"),
        ("一句话", "布由织机决定，织机由机械厂的交付节奏决定。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_卡在哪一环")


def fig2():
    fig, ax = page(
        "一张板的价格",
        "AI 用覆铜板平均售价（美元/张）",
        source="来源：高盛研究，经新浪财经 2026-12 引述。",
        punch="量增、价增同时发生，这在制造业里是极少数。",
        foot="说明：为机构测算口径，非实际成交价。")

    vbars(ax, [
        ("2026 年", 165, SLATE),
        ("2027 年", 282, NAVY),
        ("2028 年", 362, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.130, gap=0.105,
        scale=362.0, label_size=9.0, value_size=12.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "需求端的三年", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "AI 服务器覆铜板需求 2026 年约 4200 万张，2028 年增至 1.31 亿张，年复合增速约 77%。量与价同时往上走。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_一张板的价格")


def fig3():
    fig, ax = page(
        "四道工序",
        "从布到一块板",
        source="来源：集微咨询 2026；中研普华 2026-12。",
        punch="越往上越难：下游靠配方，上游靠设备和材料。",
        foot="说明：为覆铜板制造的典型工序划分，不同等级工艺有差异。")

    flow(ax, [
        ("玻纤布", "低介电石英布\n受织机产能限制", RED),
        ("树脂", "碳氢树脂\n供应集中", NAVY),
        ("铜箔", "HVLP 低轮廓\n国产化不足一成", SLATE),
        ("压合成板", "按 M6—M9\n分等级", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "国产化的三层，不能混着说", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("中高速 M6/M7", "已规模替代，第二梯队也在导入，这一层可以自信。"),
        ("M8/M9", "进入验证期，一家陆资厂已过英伟达 M9 认证，要耐心。"),
        ("上游材料与设备", "国产化率不足 10%，织机测试不顺，这一层要清醒。"),
        ("一句话", "三拨进度混成一个「国产化率」，会得出错误的结论。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_四道工序")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
