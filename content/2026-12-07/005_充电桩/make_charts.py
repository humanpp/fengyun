# -*- coding: utf-8 -*-
"""《2250 万个充电桩，八成运营商在亏钱》配套图表

事实口径：
  · 截至 2026-05 全国充电设施约 2250 万个；2025 年底公共桩 471.7 万、私人 1537.5 万。
  · 2026 年 1—5 月公共桩利用率 5.13%—6.12%，盈亏线 10%—15%。
  · 超八成运营商亏损；头部一度电净利约 4 分钱。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "桩很多，生意很薄",
        "充电基础设施的四个数字",
        source="来源：国家能源局/中汽协数据；央视调研；中信证券测算。",
        punch="利用率只有盈亏线的一半。",
        foot="说明：设施总数含私人桩，口径随统计时点变化。")

    kpi_row(ax, [
        ("设施总数", "2250", "万个（2026 年 5 月）", NAVY),
        ("公共桩", "471.7", "万个，对应 9:1", SLATE),
        ("利用率", "5%—6%", "盈亏线要 10%—15%", RED),
        ("亏损面", "八成", "运营商处于亏损", RED),
    ], x0=0.050, y=0.560, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.235, 0.900, 0.240, LIGHT, face="white")
    ax.text(0.068, 0.442, "一个站的账", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.424, 0.424], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("投入", "16 枪 120kW 直流站，112 万—128 万元。"),
        ("收入", "电费过手，服务费从四五毛压到两毛左右。"),
        ("利润", "头部运营商一度电净利约 4 分钱。"),
        ("回本", "中小场站由五六年拉长到七八年。"),
        ("老设备", "存量超六成是五年以上，800V 桩不足 15%。"),
    ]
    y = 0.390
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图1_四个数字")


def fig2():
    fig, ax = page(
        "利用率是怎么掉下去的",
        "家充截流，公共桩只剩潮汐",
        source="来源：公开报道 2026-12；国家发展改革委新规。",
        punch="最稳定的需求被家充拿走了。",
        foot="说明：潮汐为行业通行描述，非统计口径。")

    flow(ax, [
        ("家充截流", "有车位的人\n回家就充", GRAY),
        ("只剩营运车", "网约车、货运\n对价格极敏感", SLATE),
        ("峰谷潮汐", "谷时一位难求\n峰时门可罗雀", NAVY),
        ("利用率 5%—6%", "盈亏线要\n10%—15%", RED),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "2026 年 3 月，价格机制变了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("取消固定峰谷", "公共桩改市场化动态定价，跟着负荷走。"),
        ("高峰电价", "热门商圈、高速服务区 1.5—2 元/度。"),
        ("每公里成本", "公共快充两毛往上，家充仍是 3 分。"),
        ("结果", "涨价不改变总需求，只改变分配。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_利用率怎么掉的")


def fig3():
    fig, ax = page(
        "三种玩家，三本账",
        "谁靠充电赚钱，谁不靠",
        source="来源：蔚来官方 2026-12-06；公开报道 2026-12。",
        punch="对手不靠这门生意赚钱，靠它吃饭的人就难受。",
        foot="说明：成本与回本周期为公开测算口径。")

    columns(ax, [
        ("第三方运营", GRAY, "只靠充电",
         "· 收入只有电费+服务费\n"
         "· 服务费压到两毛\n"
         "· 利用率 5%—6%\n"
         "· 回本六到八年\n"
         "· 亏两年就退场",
         "处境", "没有别的利润\n补贴这门生意\n只能靠规模熬"),
        ("车企自建", NAVY, "卖车配套",
         "· 蔚来投入两百多亿\n"
         "· 9972 座站\n"
         "· 换电站 4334 座\n"
         "· 桩 32993 根\n"
         "· 换电超 1.3 亿次",
         "处境", "站亏钱\n车多卖\n账算在整车"),
        ("超充与换电", RED, "账更难算",
         "· 超充要 3—4 台 630kW 变压器\n"
         "· 设备成本 1.8 倍\n"
         "· 回本六到八年\n"
         "· 场地租期不到五年\n"
         "· 换电站约 150 万/座",
         "处境", "技术跑得快\n回本跟不上\n租期"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三种玩家")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
