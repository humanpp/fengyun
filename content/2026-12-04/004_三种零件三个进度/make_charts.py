# -*- coding: utf-8 -*-
"""《一台机器人身上，三种零件差了三个档》配套图表

事实口径（企业公开披露 + 工博士机器人网 2026-12 行业梳理）：
  · Optimus 拆解：执行器约占物料成本 35%，加关节模组近 60%。
  · 滚柱丝杠单台约 14 根、价值量 18%—22%；谐波占一成多；无框电机约 10%。
  · 谐波：绿的 5 万→12 万台/月；来福在手订单 >40 万台、上半年收入 +80.1%。
  · 丝杠：国产良率 60%—70%，海外 85%+。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "钱花在关节上，不在大脑上",
        "按特斯拉 Optimus 拆解口径的成本结构",
        source="来源：特斯拉 Optimus 拆解口径，经工博士机器人网 2026-12 梳理。",
        punch="大模型几个月一版，关节要几年才能磨上去。",
        foot="说明：占比为整机物料成本口径，不含研发、软件与人工。")

    kpi_row(ax, [
        ("执行器占物料成本", "35%", "加关节模组近 60%", NAVY),
        ("滚柱丝杠价值占比", "18-22%", "单台约 14 根", RED),
        ("谐波减速器", "一成多", "肩、肘、腕关节", TEAL),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "硬件成本是工艺，不是人力", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "无框力矩电机另占 10% 左右；减速器、丝杠、电机三项合计，",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "占了整机物料成本的绝大部分——贵在膝盖、肩膀、手指。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_钱花在哪")


def fig2():
    fig, ax = page(
        "三把尺子，量出三个档",
        "看产能开没开满、订单能不能排产、报表有没有收入",
        source="来源：绿的谐波、来福谐波公开披露；行业调研，经工博士机器人网 2026-12 梳理。",
        punch="规划是纸上的，周产是地上的，中间隔着良率。",
        foot="说明：在手订单不等于已确认收入；排产计划可能随客户需求调整。")

    columns(ax, [
        ("谐波减速器", TEAL, "真在交付",
         "· 月产能 5 万 → 12 万台\n"
         "· 在手订单超 40 万台\n"
         "· 上半年收入 +80.1%\n"
         "· 产能利用率 95.1%",
         "代价", "毛利率已在下行\n以价换量"),
        ("RV 减速器", SLATE, "产线建好没跑满",
         "· 工业机器人时代已国产化\n"
         "· 产线现成、产能有余\n"
         "· 人形要求更小更轻\n"
         "· 订单没跟上",
         "现状", "折旧照提、人工照发\n机器转得不满"),
        ("行星滚柱丝杠", RED, "批量还没开始",
         "· 单台用量约 14 根\n"
         "· 国产良率 60%—70%\n"
         "· 海外成熟厂 85% 以上\n"
         "· 定点多、批量少",
         "卡点", "跨不过 80% 这条线\n出来的不是订单是库存"),
    ], y=0.350, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三个档")


def fig3():
    fig, ax = page(
        "一段走得不平等的链条",
        "整机热、订单虚、上游赚、本体亏",
        source="来源：中信证券、摩根士丹利、美银相关研报，经媒体转述；行业公开数据。",
        punch="「万台出货」和「万台被用起来」，是两件事。",
        foot="说明：研报数据为机构口径，仅作背景引用。")

    flow(ax, [
        ("整机出货涨", "上半年 4 万台\n全年预计破 10 万", RED),
        ("订单多为样机", "意向交付率\n仅 10%—20%", SLATE),
        ("上游先收钱", "卖一台零件\n收一台的钱", TEAL),
        ("本体还在亏", "卖一台整机\n可能亏一台", NAVY),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "需求端的三条冷水", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("价格", "72% 受访企业只接受 10 万元以下（摩根士丹利 2026-11 调查）。"),
        ("回本", "82% 要求三年内回本；美银测算当前回收期约 6 年。"),
        ("满意", "只有 18% 对现有产品满意——买得起和用得上，还差一段。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_三段链条")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
