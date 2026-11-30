# -*- coding: utf-8 -*-
"""
《2027 年起，这个品牌在中国不卖燃油车了》配套图表

事实口径：
  · 上汽 MG 宣布自 2027-01-01 起在中国大陆停产在售的纯燃油车型。
  · 大众在广州车展表示 2027 年跻身中国新能源汽车品牌销量前十。
  · 配件供应年限为行业惯例，非强制标准。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "一张时间表",
        "停产说的是「纯燃油」，不是所有带发动机的车",
        source="来源：上汽 MG 2026-11 广州车展相关报道。具体停产范围以企业公告为准。",
        punch="这个决定更像顺水推舟，不是壮士断腕。",
        foot="事实来源：MG 自 2027-01-01 起在中国大陆停产在售纯燃油车型；"
             "大众目标 2027 年进入中国新能源品牌销量前十。")

    flow(ax, [
        ("2026.11", "广州车展宣布\n给出一年缓冲", GRAY),
        ("2027.01.01", "停产纯燃油车型\n清库存", NAVY),
        ("此后约十年", "已售车辆\n配件仍需供应", TEAL),
    ], y=0.600, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "三个容易被忽略的细节", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("范围", "停的是「纯燃油」，插混、增程通常不在其中。"),
        ("体量", "该品牌主销市场在海外，国内燃油盘子不大，停掉损失可控。"),
        ("时点", "2027 年初是多个政策节点的交汇处，提前一年给清库存留时间。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一张时间表")


def fig2():
    fig, ax = page(
        "停售之后，三条链要重排",
        "厂家能调产线，另外两条链没那么容易",
        source="来源：基于公开行业惯例的机制梳理。配件供应年限非强制标准。",
        punch="对已买车的车主，最实际的问题是：五年后修车贵不贵。",
        foot="说明：本图为影响面的结构性梳理，不含具体企业的安排。")

    columns(ax, [
        ("经销商", NAVY, "要重新找活路",
         "· 燃油车的销售、保养、维修\n　是门店主要收入\n"
         "· 停售后要转型：改卖新能源、\n　转做售后，或退出\n"
         "· 转型压力往往大于厂家",
         "关键", "库存怎么清、\n售后工位怎么转。"),
        ("供应链", TEAL, "订单逐步归零",
         "· 发动机、变速箱、排气、油箱\n　对应一整套供应商\n"
         "· 停产后这部分订单消失\n"
         "· 要么转产新能源零部件，\n　要么失去这个客户",
         "关键", "专用的模具与产线，\n最难转。"),
        ("售后", RED, "配件会变贵",
         "· 行业惯例：停产车型配件\n　供应约十年\n"
         "· 但「保证供应」不等于\n　「保证价格」\n"
         "· 产量下降后单价往往上涨",
         "关键", "保有量越低，\n配件越难找。"),
    ], y=0.330, h=0.400, x0=0.045, gap=0.018, w=0.290)

    save(fig, "图2_三条链要重排")


def fig3():
    fig, ax = page(
        "退场的三个阶段",
        "停售只是第一步，真正的分水岭在保有量",
        source="来源：基于产业规律的归纳，非统计数据。",
        punch="当车展上看不到新的燃油车型时，这个过程已经走了一大半。",
        foot="说明：本图为退场节奏的定性描述，各阶段时长因品牌与车型而异。")

    flow(ax, [
        ("新车减少", "新车型变少\n优惠变少", GRAY),
        ("保有量下降", "路上跑的车\n逐年减少", SLATE),
        ("售后收缩", "配件变贵\n网点减少", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "给燃油车车主的三个判断", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("短期", "三到五年内，主流车型的维修与配件基本不受影响。"),
        ("长期", "小众品牌、小众车型，退出市场后残值跌得更快。"),
        ("做法", "把保养记录留好，未来卖车时这是加分项。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_退场的三个阶段")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
