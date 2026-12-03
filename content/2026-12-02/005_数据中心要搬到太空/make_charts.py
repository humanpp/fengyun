# -*- coding: utf-8 -*-
"""
《数据中心要搬到太空去，为什么》配套图表

事实口径（英伟达 GTC 华盛顿，2026-12-01，经芯智讯 2026-12-02 报道）：
  · 与 SpaceX 合作推出 Space Computing 平台、Kyber Galaxy 轨道数据中心。
  · 基于 Vera Rubin NVL72：72 颗 Rubin GPU + 36 颗 Vera CPU，NVLink 互连。
  · 太空适配：辐射耐受、单粒子翻转恢复、低释气材料、紧凑无缆设计。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "为什么想上天",
        "三个地面约束，逼出来的思路",
        source="来源：基于公开报道的产业分析。项目处于发布阶段，商业方案未披露。",
        punch="不是浪漫，是地面装不下了。",
        foot="说明：本图为动因分析，不含发射成本与单位算力成本的测算。")

    flow(ax, [
        ("能源", "地面用电受限\n太空有太阳能", NAVY),
        ("散热", "空调与液冷成本高\n真空可辐射散热", TEAL),
        ("土地与审批", "征地、环评越来越难\n太空不需要", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "这套系统长什么样", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("算力", "72 颗 Rubin GPU + 36 颗 Vera CPU，NVLink 互连。"),
        ("抗辐射", "辐射耐受能力，以及单粒子翻转自动恢复。"),
        ("结构", "低释气材料、紧凑型无缆设计，适配太空环境。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_为什么上天")


def fig2():
    fig, ax = page(
        "但太空的难题更多",
        "解决旧问题的同时，带来新问题",
        source="来源：基于公开信息的物理与工程解释。",
        punch="真空里没有空气对流，热量只能靠辐射散，效率低得多。",
        foot="说明：本图为技术约束的科普解释，具体方案以官方披露为准。")

    rows = [
        ("辐射", "高能粒子打穿芯片，导致计算错误甚至永久损坏。", RED),
        ("散热两难", "真空无对流，只能辐射散热，需要极大散热面积。", SLATE),
        ("维护", "坏了没人能进去换卡，只能靠冗余设计。", NAVY),
        ("发射成本", "可回收火箭降了一个量级，但仍远高于地面建设。", TEAL),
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
    ax.text(0.068, 0.217, "现阶段它更像技术验证，不是一个能算账的商业方案。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_太空的难题")


def fig3():
    fig, ax = page(
        "它真正的意义",
        "不是马上要用，是先占个位置",
        source="来源：基于公开信息的产业分析。",
        punch="一张提前买好的票，不是已经开出的车。",
        foot="说明：本图为意义的定性分析，不构成对其商业可行性的判断。")

    columns(ax, [
        ("短期看", GRAY, "概念与验证",
         "· 发射时间、规模、客户均未披露\n"
         "· 散热与维护仍是硬约束\n"
         "· 成本远高于地面\n"
         "· 对普通用户没有影响",
         "结论", "不是一个能落地的\n商业方案。"),
        ("长期看", NAVY, "为扩张找出路",
         "· 地面电力、土地、水会碰天花板\n"
         "· 带动抗辐射芯片、在轨组装等技术\n"
         "· 轨道与频谱资源有限，先做先占位\n"
         "· 是算力焦虑的显性信号",
         "结论", "有意义，但需要时间\n和大量投入。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_现在到了哪一步")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
