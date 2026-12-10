# -*- coding: utf-8 -*-
"""《银价一周涨 9%，一块光伏电池的银快追上硅了》配套图表

事实口径：
  · 长江1#白银周均价 10454 元/千克，环比 +9.31%，12-04 报 10865。
  · 上期所库存 11-27 报 121.2 万千克，连续三周去化，较 11 月初少 16 万千克。
  · 每瓦银成本按 8—10 毫克/瓦、10.9 元/克测算，约 0.087—0.109 元。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, vbars)


def fig1():
    fig, ax = page(
        "三周少了 16 万千克",
        "上期所白银库存（万千克）",
        source="来源：上海期货交易所，经长江有色金属网 2026-12 引述。",
        punch="库存连续三周大幅去化，现货才敢在期货不动时往上报价。",
        foot="说明：库存为周度数据，取 11 月初、11 月 20 日、11 月 27 日三个时点。")

    vbars(ax, [
        ("11 月初", 137.3, GRAY),
        ("11 月 20 日", 126.2, NAVY),
        ("11 月 27 日", 121.2, RED),
    ], x0=0.105, base_y=0.520, max_h=0.250, width=0.150, gap=0.115,
        scale=140.0, unit="", label_size=8.4, value_size=12.5)

    kpi_row(ax, [
        ("一周涨幅", "9.31%", "长江 1# 白银现货", RED),
        ("现货升水", "601 元", "对沪银当月合约", NAVY),
        ("累计去化", "16 万千克", "11 月初至今", TEAL),
        ("金银比", "73.1", "前值 78.4", SLATE),
    ], x0=0.050, y=0.280, w_each=0.216, h=0.150, gap=0.024)

    save(fig, "图1_白银这周")


def fig2():
    fig, ax = page(
        "把账算到每一瓦",
        "电池片成本对照（元/瓦）",
        source="来源：Mysteel 光伏周报 2026-12；银耗按行业口径测算。",
        punch="硅片的成本已被压到 0.12 元/瓦，银到了 0.11 元/瓦。",
        foot="说明：银成本按 10 毫克/瓦、10.9 元/克测算，非企业披露值。")

    hbars(ax, [
        ("TOPCon 电池售价", 0.280, TEAL),
        ("183N 硅片折瓦", 0.120, NAVY),
        ("每瓦用银", 0.109, RED),
    ], x_right=0.830, y_top=0.750, step=0.105, bar_h=0.062,
        value_fmt="{:.3f}", label_size=9.0, value_size=11.0, scale=0.28)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个数放在一起看", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("一个在降", "硅料从 300 元/公斤跌到 40 元/公斤，硅片成本一路往下。"),
        ("一个在涨", "白银从 8000 元/千克涨到 10900 元/千克，银成本往上走。"),
        ("碰头了", "两条线在 0.1 元/瓦附近交叉，银从配角变成主角之一。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_算到每一瓦")


def fig3():
    fig, ax = page(
        "减银的三条路",
        "单瓦用银量往下走，总量不一定往下",
        source="来源：行业公开技术资料汇总，2026-12。",
        punch="单瓦降 20%，装机涨 25%——降耗跑不赢增量。",
        foot="说明：三条路线进展因企业而异，此处只列技术路径，不涉及具体厂商。")

    columns(ax, [
        ("路线一", NAVY, "银包铜",
         "· 铜做核，外层包银\n"
         "· 银含量 90% 降到 40—60%\n"
         "· 导电性需重新验证\n"
         "· 户外老化是关键考题\n"
         "· 改动相对可控",
         "难点", "湿热环境下的\n长期可靠性\n没有捷径"),
        ("路线二", RED, "电镀铜",
         "· 不用银浆做栅线\n"
         "· 曝光显影加电镀\n"
         "· 省银最彻底\n"
         "· 设备投资大\n"
         "· 废水处理麻烦",
         "难点", "良率与环保\n两道门槛\n卡住推广"),
        ("路线三", TEAL, "0BB 去主栅",
         "· 去掉主栅\n"
         "· 细栅直连焊带\n"
         "· 栅线总面积减少\n"
         "· 对串焊精度要求高\n"
         "· 改动最小推得最快",
         "难点", "设备要换\n精度不够\n良率就掉"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_减银三条路")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
