# -*- coding: utf-8 -*-
"""《储能 PCS 毛利率 20%，比电芯高一倍：因为它能出海》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "产业链毛利排序",
        "PCS 比电芯高一倍",
        source="来源：高工产研（GGII）2025 年典型企业毛利率。",
        punch="同样是储能，做变流器的比做电芯的赚钱。",
        foot="说明：为 2025 年行业典型值，2026 年已在下行。")

    kpi_row(ax, [
        ("户储 PCS", "30%—33%", "毛利率最高一档", TEAL),
        ("大储 PCS", "20%—22%", "认证与业绩壁垒", NAVY),
        ("电芯", "10%—15%", "价格战主战场", RED),
        ("国内系统集成", "10%—12%", "最薄的一环", GRAY),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "毛利从哪来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("技术", "逆变 + 调压调频 + 保护 + 通信，四件事一起做。"),
        ("认证", "欧美、澳洲、中东并网标准不同，周期以年计。"),
        ("业绩", "并网出问题损失以百万计，客户不敢随便换。"),
        ("结果", "客户切换成本高，价格战打不进来。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_产业链毛利排序")


def fig2():
    fig, ax = page(
        "出海的赚，内销的熬",
        "国内卷价格，海外卖价值",
        source="来源：公司公告与公开报道 2026。",
        punch="用国内的产能与成本，卖海外的价格。",
        foot="说明：海外占比含逆变器等业务，非储能 PCS 单项。")

    vbars(ax, [
        ("科华数能\n海外收入占比", 22.0, NAVY),
        ("上能电气\n海外收入占比", 60.5, TEAL),
        ("德业股份\n海外收入占比", 90.0, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=100.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "国内工商储：原材料涨 30%—500%，价格“不涨反降”", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "7 月以来多家企业发调价函 10%—30%，但传导不畅——一涨客户就被别家拐走。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_国内与海外")


def fig3():
    fig, ax = page(
        "四个变化",
        "门槛在收紧，跨界在加速",
        source="来源：行业报道 2026。",
        punch="储能 PCS 的竞争，正从产品竞争变成系统话语权竞争。",
        foot="说明：欧限为公共资金项目 restrictions，私人项目不受直接约束。")

    columns(ax, [
        ("限制", RED, "欧洲新规",
         "公共资金项目\n不得采购\n“高风险国家”\n的 PCS。\n\n2025 年出口\n欧洲北美占\n67.4%。",
         "影响", "公共项目份额\n被压缩。"),
        ("转移", NAVY, "新市场",
         "中东及非洲\n2025 年需求\n增速 112.6%。\n\n增速与可及性\n在上升，\n体量不及欧美。",
         "含义", "出海从“有没有”\n变成“去哪”。"),
        ("跨界", TEAL, "双向渗透",
         "电芯厂做 PCS：\n宁德、远景、\n比亚迪、瑞浦。\n\nPCS 厂做\n变压器与 SST。",
         "结果", "争系统定义权，\n毛利被摊薄。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_四个变化")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
