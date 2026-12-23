# -*- coding: utf-8 -*-
"""《智能眼镜半年卖90万台，退货率却高达70%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "智能眼镜：卖得多，退得也多",
        source="来源：洛图科技、IDC（2026 年，转引自公开报道）。",
        punch="卖十副，退三到七副。",
        foot="说明：退货率为行业调研口径，不同渠道差异大。")

    kpi_row(ax, [
        ("上半年销量", "90.9万台", "同比 +85.5%", NAVY),
        ("上半年销售额", "18.8亿元", "同比 +98.7%", TEAL),
        ("退货率", "30%—70%", "直播渠道 40%—50%", RED),
        ("三季度零售额", "-4.3%", "同期零售量 +14.3%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么卖了又退", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("功能", "音频、拍摄、问 AI，手机都能做，增量只是少掏一次手机"),
        ("重量", "50 克是舒适分界，带显示的普遍 60—70 克，压鼻梁"),
        ("续航", "电池小，语音、拍摄、显示一开就撑不住一天"),
        ("价格", "三季度量增额减，便宜的无显示款卖得动，贵的卖不动"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.118, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "一副 AR 眼镜的成本",
        "光波导与光机占了一半",
        source="来源：行业统计（2026，转引自公开汇总）。",
        punch="一半的钱，花在把图像送到眼前。",
        foot="说明：为行业估算的物料成本占比，单位 %，不含研发与渠道。")

    vbars(ax, [
        ("光波导\n与光机", 50, RED),
        ("AI 主控\n芯片", 25, NAVY),
        ("传感器", 10, TEAL),
        ("结构件\n与组装", 10, SLATE),
    ], x0=0.105, base_y=0.385, max_h=0.275, width=0.130, gap=0.090,
        scale=55.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "光波导加 MicroLED 方案渗透率超 44%，模组良率升到 72%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "光学模组成本降至单副 95 美元以下，仍是一半成本的去向。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_光学成本")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在这门生意里赚到钱",
        source="来源：公开报道与机构统计整理。",
        punch="量没起来，竞争已经很挤。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("消费者", NAVY, "买了又退",
         "一半看功能鸡\n肋，一半嫌佩\n戴难受。\n50 克是分界，\n带显示的 60\n到 70 克。\n",
         "不买账", "尝鲜可以，\n日用不行。"),
        ("品牌厂", RED, "先做减法",
         "小米砍掉显示，\n卖 2799 元。\n雷鸟把光机压\n到 0.15 立方\n厘米，整机 45\n克，要等明年，\n预期近万元。",
         "分两路", "无显示走量，\n显示占高端。"),
        ("海外一家", TEAL, "拿走八成",
         "奥姆迪亚：上\n半年 Meta 出\n货 340 万副，\n全球 81.3%。\n无显示占全球\nAI 眼镜 96%。",
         "格局", "国内一百多\n万台挤十家。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
