# -*- coding: utf-8 -*-
"""《2030 年的船台卖完了，单船价一年涨 8%》配套图表

事实口径：
  · 金辉同一船型四次下单：3305 → 3345 → 3415 → 3570 万美元。
  · 江门南洋 Ultramax 139 艘全球第一，第二 61 艘、第三 52 艘。
  · 苏伊士型 9050 万美元同比 +5.2%；PCTC 单船超 1.2 亿美元。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "同一条船，一年涨了 265 万美元",
        "金辉集团 64500DWT 散货船单船造价（万美元）",
        source="来源：公司公告，经澎湃新闻 2026-12 引述。",
        punch="2026 年 9 月订的船，2029 年才交付——付的是今天的价。",
        foot="说明：同一船东、同一船型，配置基本一致，可比性较强。")

    hbars(ax, [
        ("2026 年 9 月", 3570, RED),
        ("2026 年 6 月", 3415, NAVY),
        ("2025 年 12 月", 3345, TEAL),
        ("2025 年 9 月", 3305, GRAY),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:,.0f}", label_size=8.8, value_size=10.0, scale=3570)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "一年四单，涨了 8%", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("起点", "2025 年 9 月 3 艘，单船 3305 万美元。"),
        ("终点", "2026 年 9 月 2 艘，单船 3570 万美元。"),
        ("差额", "265 万美元，约 8%，交付期推到 2029 年 8、9 月。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.124, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_价格轨迹")


def fig2():
    fig, ax = page(
        "中韩分工在加深",
        "一周订单与两国船型结构",
        source="来源：龙船订单库 2026-12-07；韩联社。",
        punch="中国吃商用船份额，韩国守高壁垒细分。",
        foot="说明：周度订单为公开披露口径，存在签约未披露的时滞。")

    columns(ax, [
        ("一周订单", NAVY, "中国 23 / 34 艘",
         "· 11 月 30 日至 12 月 6 日\n"
         "· 韩国 8 艘、日本 1 艘\n"
         "· 菲律宾 2 艘\n"
         "· 中国占近七成\n"
         "· 覆盖 PCTC 与箱船等",
         "说明", "份额在扩大\n船型也在\n往高端走"),
        ("韩国船厂", RED, "押气体船与油轮",
         "· 三星重工接单 131 亿美元\n"
         "· 商船 87 亿，完成 153%\n"
         "· 海工 44 亿，只完成 54%\n"
         "· LNG 22 艘、原油轮 14 艘\n"
         "· 主动放弃低价散货船",
         "说明", "用产能换\n单位价值\n不拼数量"),
        ("中国高端", TEAL, "资质先补齐",
         "· 大连造船拿 GTT NEXT1\n"
         "· 全球首家三证齐备\n"
         "· NO96、Mark III、NEXT1\n"
         "· 客户可自由选技术路线\n"
         "· 沪东中华扩 LNG 产能",
         "说明", "从价格竞争\n转向船型与\n交付能力"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_中韩分工")


def fig3():
    fig, ax = page(
        "三种船，三种价",
        "主流船型的单船价格与交期",
        source="来源：克拉克森；公司公告与经纪商估算，2026-12。",
        punch="交付期越远，价格越硬——远期折价已经消失。",
        foot="说明：不同船型配置差异大，价格不可横向直接比较。")

    columns(ax, [
        ("散货船", NAVY, "3570 万美元",
         "· 64500DWT Ultramax\n"
         "· 2029 年 8、9 月交付\n"
         "· 一年涨 8%\n"
         "· 江门南洋 139 艘全球第一\n"
         "· 替换性下单为主",
         "看点", "船东是换船\n不是扩产\n需求更刚性"),
        ("油轮", RED, "9050 万美元",
         "· 苏伊士型 15.7 万吨\n"
         "· 同比 +5.2%\n"
         "· 去年 8600 万美元\n"
         "· 韩国守穿梭油轮\n"
         "· 交付排到 2030 年",
         "看点", "卖旧买新\n运力下沉\n更新驱动"),
        ("汽车船", TEAL, "超 1.2 亿美元",
         "· 11500 车位 PCTC\n"
         "· 格里马尔迪 5 艘超 6 亿美元\n"
         "· 2030—2031 年投运\n"
         "· 全球签约 70 万车位纪录\n"
         "· 绑汽车出口量",
         "看点", "单价最高\n但最依赖\n贸易政策"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三种船型")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
