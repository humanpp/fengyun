# -*- coding: utf-8 -*-
"""《手机出货少了三成：不是人不买，是存储把价格顶上去了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "存储涨价传到手机和电脑上",
        source="来源：通信研究院（2026-12-13）、得物价格跟踪（2026-12-16）、集邦咨询。",
        punch="不是人不买，是价格涨到了买不起。",
        foot="说明：出货为机构口径，价格为平台跟踪均价。")

    kpi_row(ax, [
        ("11月手机出货", "2090万部", "同比少 30.7%", RED),
        ("新上市机型", "13款", "同比少近六成", NAVY),
        ("内存条年内涨", "77.3%", "48G 款 2649→4698 元", TEAL),
        ("手机存储库存", "15周", "三季度只有 5—6 周", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "钱是怎么从手机厂流走的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("为什么涨", "原厂把产能切给 AI 服务器，手机拿货要加钱"),
        ("涨了多少", "三星四季度合约价环比约 +20%，同比约 +274%"),
        ("传到终端", "手机单台涨 100—1000 元，笔电最高涨 64%"),
        ("压在谁手", "渠道库存从 5—6 周拖到 10—15 周"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "同款硬件",
        "年底比年初贵多少",
        source="来源：得物平台价格跟踪（2026-12-16，转引自新京报）。",
        punch="游戏本涨六成，一条内存涨七成七。",
        foot="说明：为平台成交均价同比涨幅，单位 %。")

    vbars(ax, [
        ("内存条\n（%）", 77.3, RED),
        ("游戏本\n（%）", 64.0, NAVY),
        ("轻薄本\n（%）", 38.7, SLATE),
    ], x0=0.130, base_y=0.385, max_h=0.275, width=0.130, gap=0.120,
        scale=80.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "48G 台机内存条从 2649 元涨到 4698 元，单条多花 2049 元", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "超过七成的笔记本机型涨幅超过 40%，万元档从顶配变成基础款。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三个涨幅")


def fig3():
    fig, ax = page(
        "三层账",
        "这笔钱最后落在谁头上",
        source="来源：集邦咨询、Omdia、公开报道整理。",
        punch="成本塞进售价，售价顶掉需求。",
        foot="说明：为产业链结构描述，不指向具体企业。")

    columns(ax, [
        ("原厂", NAVY, "产能切给 AI",
         "六到七成\n\n闪存需求原\n\n在消费端。\n\n今年起三到\n\n四成出货，\n\n流向云端。",
         "赚走", "出价高的\n先拿货。"),
        ("整机厂", RED, "涨价又减配",
         "单台涨 100\n\n到 1000 元。\n\n起步配置往\n\n回缩，新机\n\n只上 13 款。\n\n成本转出去。",
         "只能转", "没有能力\n自己扛。"),
        ("渠道端", TEAL, "库存 15 周",
         "备货从 5 周\n\n拖到 15 周。\n\n一台压三个\n\n月，利息、\n\n仓储自己扛。\n\n不敢进货。",
         "压现金", "卖得慢比\n缺货难受。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
