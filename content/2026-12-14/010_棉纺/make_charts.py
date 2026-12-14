# -*- coding: utf-8 -*-
"""《棉纱一吨亏 1289 元，佛山圆机只开了两成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "上下游分化",
        "上游大涨，下游大跌",
        source="来源：中国纺联、海关总署 2026；行业统计。",
        punch="利润在产业链上重新分配了：离终端越远越赚钱。",
        foot="说明：化纤与服装为规模以上企业利润同比口径。")

    kpi_row(ax, [
        ("化纤利润", "+81.7%", "前三季度同比", RED),
        ("服装利润", "−15.6%", "前三季度同比", NAVY),
        ("纺纱即期利润", "−1,289 元", "每吨（C32S）", SLATE),
        ("服装利润率", "2.23%", "一季度规上", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么越往下越不赚钱", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("化纤", "标准化，按吨卖，产能集中，议价强。"),
        ("纺纱", "半成品，竞争者多，加工费薄。"),
        ("织造", "按米卖，客户是服装厂，压价狠。"),
        ("服装", "按件卖，担款式、库存、退货三重风险。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_上下游分化")


def fig2():
    fig, ax = page(
        "棉价跌，纱价跌更快",
        "成本下行，反而更亏",
        source="来源：Mysteel 2026-11-23；国家棉花市场监测系统。",
        punch="中间品的宿命：涨价跟不上，跌价跌得更狠。",
        foot="说明：即期利润为单日测算，不同配棉与地区差异较大。")

    vbars(ax, [
        ("C32S\n价格（元/吨）", 22.80, GRAY),
        ("新疆棉 3128B\n（元/吨）", 16.76, NAVY),
        ("即期利润\n（千元/吨）", -1.29, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=25.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "单位：千元/吨。价格为 2026-11-23 口径", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "棉价跌 → 下游压价 → 纱价跌更快 → 利润更差，形成通缩螺旋。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_棉价跌纱价跌更快")


def fig3():
    fig, ax = page(
        "订单的新流向",
        "服装去欧美，面料去东南亚",
        source="来源：中国纺织品进出口商会 2026；行业报道。",
        punch="从“成品供应国”变成“中间品供应国”。",
        foot="说明：印度数据为 2026 年 1—6 月对美出口同比。")

    columns(ax, [
        ("在流失", RED, "服装成品",
         "印度对美出口\n−23.3%。\n\n东盟对美出口\n+4.5%。\n\n基础款订单\n往东南亚转。",
         "结果", "下游订单\n在减少。"),
        ("在守住", NAVY, "面料与纱线",
         "上半年纺织品\n出口 +3.5%，\n服装 −0.6%。\n\n东盟成衣厂\n仍从中国买面料。",
         "结果", "越靠近上游，\n韧性越强。"),
        ("在增长", TEAL, "跨境电商",
         "纺织服饰跨境\n销量 +25%。\n\n小单快反、\n多款式。\n\n柔性供应链\n成核心竞争力。",
         "要求", "从生产者\n变成响应者。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_订单的新流向")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
