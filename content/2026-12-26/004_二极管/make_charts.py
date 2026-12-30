# -*- coding: utf-8 -*-
"""《1N4007停产：一颗几毛钱的二极管，报价涨到4倍》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "一颗二极管背后的交期与涨价",
        source="来源：有芯电子（2026-12-25 行业周报）。",
        punch="缺货轮到最便宜的零件。",
        foot="说明：交期与报价为渠道跟踪口径，不同品牌与批次存在差异。")

    kpi_row(ax, [
        ("1N4007 停产料", "4 倍", "平台报价涨至约 4 倍", RED),
        ("威世 MOSFET", "100 周", "部分型号交期已超过 100 周", NAVY),
        ("FPGA 交期", "40—52 周", "赛灵思、阿尔特拉、莱迪思", SLATE),
        ("安世半导体", "1 月 1 日", "拟涨价，个位数涨幅", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么停产料涨得比芯片还凶", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("停产", "安森美无后缀停产料号，原厂不再排产，市面只有渠道存货"),
        ("库存", "库存越卖越少，报价随之越抬越高，1N4007 涨至约 4 倍"),
        ("替代", "换一颗料要重新验证、改文件，越通用的料越没人去动"),
        ("传导", "MOSFET 100 周、FPGA 40—52 周、模拟交期高位，缺货是全面的"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "缺货清单",
        "同一周，哪些器件在缺、在涨",
        source="来源：有芯电子（2026-12-25 行业周报）。",
        punch="从二极管到 FPGA，缺货是全面的。",
        foot="说明：均为渠道跟踪口径，不代表原厂官方公告。")

    card(ax, 0.045, 0.240, 0.900, 0.360, LIGHT, face="white")
    ax.text(0.068, 0.562, "六个环节的紧缺信号", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.544, 0.544], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("二极管", "安森美无后缀停产料号 1N4007，平台报价涨至约 4 倍"),
        ("MOSFET", "威世部分型号交期已超过 100 周"),
        ("FPGA", "赛灵思、阿尔特拉、莱迪思交期 40—52 周，1 月涨价临近"),
        ("模拟器件", "德州仪器、亚德诺、意法半导体成熟制程交期极高"),
        ("连接器", "高速算力连接器最紧缺，中低速连接器交期开始缓解"),
        ("晶振、继电器", "AI 用温补与恒温晶振紧缺；储能用大功率继电器紧张"),
    ]
    y = 0.512
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.165, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.046

    save(fig, "图2_缺货清单")


def fig3():
    fig, ax = page(
        "三层账",
        "一颗停产二极管，谁在赚、谁在扛",
        source="来源：有芯电子（2026-12-25 行业周报）。",
        punch="原厂拿走分配权，渠道拿走时间差，下游扛成本。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("原厂", NAVY, "停产 + 提价",
         "安森美将无后缀\n老料号标注\n停产；产能向\n高毛利产品集中；\n安世拟 1 月 1 日\n涨价，个位数；\n德州仪器也传出\n提价；FPGA 交期\n40—52 周。",
         "老料号停", "产能挪走"),
        ("渠道", RED, "约 4 倍",
         "1N4007 靠渠道\n剩余库存撑供应；\n库存越卖越少，\n报价随之越抬\n越高，已涨至约\n4 倍；停产料号\n普遍惜售，价格\n由剩余量定。",
         "越卖越少", "价越抬越高"),
        ("下游", TEAL, "提前锁料",
         "工业客户开始向\n其他渠道转单；\n渠道建议提前\n至少两个月预测\n用量采购；家电、\n电源、工业设备\n只能接受涨价，\n或换国产替代。",
         "提前锁料", "或换替代料"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
