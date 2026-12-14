# -*- coding: utf-8 -*-
"""《587 比 314 贵一分钱，系统成本却省一毛》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "电芯贵一分，系统省一毛",
        "买电芯的人，从来不是为了买电芯",
        source="来源：宁德时代商城 2026-09-21；海辰储能测算 2026。",
        punch="零部件数量减少约 40%，系统成本降 10%—15%。",
        foot="说明：报价为商城起售价，实际成交随批量与账期浮动。")

    kpi_row(ax, [
        ("314 安时", "0.403 元/Wh", "商城起售价", GRAY),
        ("587 安时", "0.415 元/Wh", "贵约 1.2 分", RED),
        ("电芯用量", "−46.5%", "同等规模电站", NAVY),
        ("系统成本", "−10%—15%", "度电成本降到 0.3 元内", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "少一颗电芯，少一串成本", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("结构件", "模组框架、端板、压条，全部按数量算。"),
        ("连接", "连接排少一半，铜和铝的用量跟着降。"),
        ("线束", "采样线束少一半，走线复杂度下降。"),
        ("工时", "装配与测试是线性的，少一半就是少一半。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.165, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_电芯贵一分系统省一毛")


def fig2():
    fig, ax = page(
        "为什么大电芯反而贵",
        "贵在还没跑熟",
        source="来源：高工储能调研 2026；行业公开资料。",
        punch="这不是设计劣势，是学习曲线的位置。",
        foot="说明：储能电芯毛利率约 10%，良率对成本杠杆很大。")

    columns(ax, [
        ("第一层", RED, "良率折价",
         "尺寸更大，\n卷绕对齐窗口窄。\n\n注液浸润不透，\n局部缺液。\n\n化成一致性差，\n容量分布散。",
         "后果", "良率差一个点，\n成本差一截。"),
        ("第二层", NAVY, "产能稀缺",
         "能稳定交付的产线，\n2026 年仍集中在\n头部少数几家。\n\n供给偏紧，\n构成定价权。",
         "性质", "阶段性，\n不是结构性。"),
        ("第三层", TEAL, "学习曲线",
         "新产品爬坡期，\n单位成本\n高于成熟产品。\n\n随着良率与\n产能释放收窄。",
         "趋势", "1.2 分钱\n会变成几分。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图2_三个原因")


def fig3():
    fig, ax = page(
        "谁在做大电芯",
        "不是想不想做，是能不能稳定做",
        source="来源：公司公告与公开报道 2026。",
        punch="稳定做出来的前提，是良率、设备、验证数据——买不到，只能攒。",
        foot="说明：产能数据为公开规划口径，不等于实际有效产出。")

    hbars(ax, [
        ("宁德时代 587Ah 累计出货（GWh）", 5.0, RED),
        ("亿纬锂能 规划大铁锂（百 GWh）", 2.6, NAVY),
        ("宁德时代 单日产能（万支）", 22.0, TEAL),
    ], x_right=0.780, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.4, value_size=9.4, scale=25.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "一线在推，二线在 314 上打价格战", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "亿纬规划新增约 260GWh 大铁锂；赣锋 588Ah、648Ah 在爬坡。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "二线企业同时收缩 314Ah 等老型号的扩产计划。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_格局")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
