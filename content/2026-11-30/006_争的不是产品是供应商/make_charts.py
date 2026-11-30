# -*- coding: utf-8 -*-
"""
《两家公司打官司，争的不是产品，是供应商》配套图表

事实口径（钛媒体 2026-11-29—30）：
  · 苹果 2026-07 起诉；OpenAI 当地时间 2026-11-27 正式反诉。
  · 81 页答辩及反诉文件，提交美国加州北区联邦地区法院圣何塞分院。
  · 12 项反诉主张：侵害商业秘密、干预供应商合同、限制员工流动。
  · 均为诉讼主张，法院未就实体争议裁判。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "一场官司的骨架",
        "争的不是技术，是人、图纸和供应商",
        source="来源：钛媒体 2026-11-29—30 报道。均为诉讼主张，法院尚未裁决。",
        punch="技术可以靠研发追赶，供应链一旦断了，要几年才能重建。",
        foot="事实来源：苹果 2026-07 起诉；OpenAI 2026-11-27 反诉，81 页文件，12 项主张。")

    flow(ax, [
        ("2026.07", "苹果起诉\n指前员工带走机密", GRAY),
        ("2026.11.27", "OpenAI 反诉\n81 页、12 项主张", NAVY),
        ("待审", "双方举证\n法院未裁决", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "反诉指控了什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("获取机密", "指苹果通过一名离职员工，获取 OpenAI 未发布硬件的机密。"),
        ("施压供应商", "指苹果要求共用供应商共享信息、识别其 AI 项目，致部分供应商退出。"),
        ("限制流动", "涉及前员工流动的约束，与竞业相关。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_事件骨架")


def fig2():
    fig, ax = page(
        "12 项主张，三个方向",
        "最要紧的不是机密，是供应商",
        source="来源：钛媒体 2026-11-29—30。属反诉方主张，非法院认定。",
        punch="当两个客户是竞争对手，供应商就必须选边。",
        foot="说明：本图为主张方向的归纳，不代表任何一方的行为事实。")

    columns(ax, [
        ("商业秘密", SLATE, "图纸与参数",
         "· 未发布设备的工程图\n"
         "· 供应商资料\n"
         "· 制造参数\n"
         "· 通过前员工个人账户携带",
         "性质", "这类争议在硬件行业\n很常见，举证难。"),
        ("供应商干预", RED, "产能与优先级",
         "· 要求供应商共享信息\n"
         "· 识别其 AI 项目与人员\n"
         "· 部分供应商担忧影响合作\n"
         "· 制造安排被改变、有供应商退出",
         "性质", "如果成立，等于给行业\n立一条规矩。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_三个方向")


def fig3():
    fig, ax = page(
        "供应商为什么要选边",
        "不是立场问题，是产能和账期问题",
        source="来源：基于公开信息的机制分析。",
        punch="AI 硬件的瓶颈，不是芯片，不是算法，是谁能拿到产能。",
        foot="说明：本图为供应链机制的定性分析，不涉及任何具体供应商。")

    flow(ax, [
        ("产能有限", "精密结构件、模组\n全球就那几家", GRAY),
        ("两个竞争对手", "同时下单\n优先级冲突", SLATE),
        ("必须选边", "选一边\n失一边", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "AI 公司做硬件的三个难处", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("供应链不在手里", "软件是「写完就发布」，硬件要打样、开模、认证、爬坡。"),
        ("制造经验买不到", "苹果用二十年建起的供应链掌控力，不是招几个人能复制的。"),
        ("时间窗口很紧", "硬件窗口可能只有一两年，建立供应链关系要三到五年。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.210, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_为什么供应商要选边")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
