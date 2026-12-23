# -*- coding: utf-8 -*-
"""《服务器内存现货跌了四成，企业级合约价还在涨23%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "同一颗存储，两个方向",
        source="来源：每日经济新闻（2026-12-22）、MoneyDJ（2026-12-22）、闪存市场（2026-12-22）。",
        punch="现货先松，合约还在涨；裂缝在中间。",
        foot="说明：现货、合约、库存口径不同，仅作方向对照。")

    kpi_row(ax, [
        ("DDR5 服务器内存现货", "较高点 -40%", "秋季峰值回落", RED),
        ("NAND 闪存现货", "约 -20%", "消费端先转弱", TEAL),
        ("企业级 SSD 合约", "+23%—28%", "四季度，仍在涨", NAVY),
        ("手机厂存储库存", "10—15 周", "三季度还是 5—6 周", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么分成两半：三样东西在撑合约价", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("长约锁量", "长期合约覆盖逾 50% 内存、约 40% 闪存位元出货"),
        ("产能挪走", "先进产能七到九成转向 HBM、DDR5、企业级 SSD"),
        ("AI 需求", "AI 服务器内存搭载量是普通服务器 8—10 倍"),
        ("消费先冷", "手机厂存储库存从 5—6 周堆到 10—15 周"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "两段行情",
        "合约还在涨，现货已在跌",
        source="来源：MoneyDJ（2026-12-22）、闪存市场（2026-12-22）。",
        punch="跌的是今天要货的人，涨的是明年排产的人。",
        foot="说明：合约价为季度预估，现货为区间描述。")

    columns(ax, [
        ("合约端", NAVY, "还在涨",
         "企业级 SSD 四季度\n合约价季增 23%—\n28%；消费级 Client\nSSD 合约涨幅预估\n5% 以内；内存合约\n11 月仍在涨，涨幅\n收窄。",
         "长约", "锁住 50% 内存\n出货量。"),
        ("现货端", RED, "在松动",
         "NAND 现货跌约两成；\neMMC 现货两个多月\n跌超 30%；行业 SSD\n数周跌超 20%，均价\n跌破 0.20 美元/吉\n字节。贸易商年底\n变现。",
         "先跌", "现货只占一成\n成交额。"),
        ("库存端", TEAL, "堆起来了",
         "手机品牌存储库存\n从三季度 5—6 周\n升到四季度 10—15\n周，高于 8—10 周\n健康线；渠道商三\n季度起减少囤货；\n模组厂高成本库存\n待消化。",
         "积压", "卖不动才是\n真信号。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图2_合约与现货")


def fig3():
    fig, ax = page(
        "三层账",
        "谁赚，谁被夹",
        source="来源：公开报道整理（2026-12-22）。",
        punch="原厂卖产能，模组厂卖差价。",
        foot="说明：为产业链位置描述，不指向具体企业。")

    flow(ax, [
        ("原厂", "长约锁量、产能转 HBM", NAVY),
        ("模组", "高价库存待消化", RED),
        ("渠道", "现货先松动", SLATE),
        ("终端", "手机库存 10—15 周", TEAL),
    ], y=0.640, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "裂缝里发生的事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("原厂端", "营收与毛利仍在高位，谈的是明年产能给谁"),
        ("模组端", "高价库存替代低价库存，毛利率可能早于报价见顶"),
        ("渠道端", "年底回款优先，低价货先出，报价一天一变"),
        ("客户端", "库存回到 10—15 周，拉货降速、等待价格"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
