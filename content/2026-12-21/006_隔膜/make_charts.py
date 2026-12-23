# -*- coding: utf-8 -*-
"""《隔膜最紧，龙头一次扩产120亿平米，投产要等到2028年》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "隔膜：最紧的环节，最慢的扩产",
        source="来源：公司公告（转引自开源证券 2026-12-20）、行业深度报告。",
        punch="缺货缺在眼前，扩产排到三年后。",
        foot="说明：项目投产时间为公告口径，可能因审批与调试调整。")

    kpi_row(ax, [
        ("新增隔膜", "60亿平米", "四川卓勤项目", RED),
        ("新增涂覆膜", "60亿平米", "江苏卓高及卓立", NAVY),
        ("2027 湿法利用率", "89%—94%", "行业测算高位", TEAL),
        ("投产时间", "2028年底", "四个项目均如此", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "隔膜为什么是最紧的环节", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给", "扩产周期长、客户验证爬坡慢，新增产能释放慢"),
        ("需求", "头部电芯厂订单饱满，储能电池需求撑着排产"),
        ("价格", "基膜 0.625 元/平米，湿法涂覆 1.26 元/平米"),
        ("格局", "绑定头部客户的隔膜厂有保障，依赖中小客户的先承压"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.130, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "三种隔膜价格",
        "12 月第三周均价",
        source="来源：行业周度报价（2026 年 12 月第 3 周）。",
        punch="涂覆一层，价格翻倍。",
        foot="说明：单位元/平方米，含税报价区间中值。")

    vbars(ax, [
        ("干法基膜\n12微米", 0.40, SLATE),
        ("湿法基膜\n7微米", 0.625, NAVY),
        ("湿法涂覆\n7+2+1微米", 1.26, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=1.45, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "7 微米基膜均价 0.625 元，湿法涂覆膜均价 1.26 元，贵一倍", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "5 微米加 2 微米涂层报价 1.57—1.87 元，越薄越贵。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三种隔膜价格")


def fig3():
    fig, ax = page(
        "三层账",
        "这三年谁在等，谁在赚",
        source="来源：公开报道与行业资料整理。",
        punch="有没有大客户长单，决定淡季开不开机。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("隔膜厂", NAVY, "满产涨价",
         "头部订单饱满，\n产能基本打满，\n已开启多轮涨\n价。5 微米基\n膜、半固态隔\n膜新品推进。",
         "卖方市场", "不缺订单，\n不缺价格。"),
        ("电芯厂", RED, "冷热不均",
         "头部大厂凭订\n单结构与储能\n需求，排产回\n落有限。中小\n厂一季度排产\n下调幅度更大。",
         "分化", "大厂拿得到\n货，小厂排队。"),
        ("新产能", TEAL, "三年后见",
         "一次公告 120\n亿平米，但四\n个项目均计划\n2028 年底投\n产，远水解不\n了近渴。",
         "远水", "缺的是时间，\n不是钱。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
