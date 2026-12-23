# -*- coding: utf-8 -*-
"""《电子纱一年涨了214%：电路板里那层布，比铜还紧》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "一块板里，最紧的那层布",
        source="来源：央视财经（2026-12-22）。",
        punch="纱涨两倍多，板涨六成，利润往上游走。",
        foot="说明：电子纱为 11 月报价，电路板为家电用双层板价格。")

    kpi_row(ax, [
        ("G75 电子纱", "28,900 元/吨", "11 月国内报价", NAVY),
        ("电子纱同比", "+214%", "环比 +11.6%", RED),
        ("家电用双层板", "1,100 元/㎡", "年初约 650 元", TEAL),
        ("双层板现涨幅", "+60%", "较 11 月下旬已回落", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "这轮涨价的三个推手", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("AI 需求", "数据中心建设提速，服务器板层数、布线密度一起上"),
        ("产能挤占", "高毛利的低介电布先排产，普通纱跟着紧"),
        ("扩产慢", "池窑按年计，下游认证按季度计"),
        ("认证门槛", "新纱新布要过覆铜板、电路板、整机三道验证"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "一条链",
        "从一座池窑到一块电路板",
        source="来源：央视财经（2026-12-22）、公开行业资料。",
        punch="涨价的起点，在最前面那座烧玻璃的窑。",
        foot="说明：为加工顺序示意，不指向具体企业。")

    flow(ax, [
        ("电子纱", "G75 等纱号", NAVY),
        ("电子布", "织成布、开纤处理", TEAL),
        ("覆铜板", "浸树脂、覆铜箔", RED),
        ("电路板", "刻线路、压多层", SLATE),
        ("整机", "服务器 / 家电", GRAY),
    ], y=0.610, x0=0.045, w=0.170, h=0.120, gap=0.024)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "同一层布，三种要求", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("普通板", "家电、消费类：看价格、看稳定供货"),
        ("高速板", "服务器、交换机：看介电损耗、看层数"),
        ("高端布", "低介电、极薄规格：认证周期长、供应商少"),
        ("下游验证", "覆铜板到整机，每一道都要跑批次"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图2_这条链")


def fig3():
    fig, ax = page(
        "三层账",
        "谁赚，谁在扛",
        source="来源：央视财经（2026-12-22）、公开报道整理。",
        punch="上游拿利润，中游拿周转，下游拿成本。",
        foot="说明：为产业链位置描述，不指向具体企业。")

    columns(ax, [
        ("上游 纱与布", NAVY, "拿走定价权",
         "G75 电子纱 11 月\n报 28,900 元/吨，\n同比 +214%；低介\n电布产能集中，扩\n产要建池窑、按年\n计；订单向高规格\n集中。",
         "最肥", "难扩产的一环\n说了算。"),
        ("中游 板与基材", RED, "赚周转的钱",
         "覆铜板与高端电路\n板利润率连续两个\n季度改善；订单集\n中到高端产能；企\n业开始挑客户，回\n款稳的优先。",
         "变厚", "能传下去就能\n留住利润。"),
        ("下游 整机与板厂", TEAL, "扛成本",
         "家电用双层板从约\n650 元/㎡ 涨到\n1,100 元/㎡，现涨\n幅仍 60%；中低端\n板采购周期拉长；\n小家电短期难换供\n应商。",
         "吃紧", "涨价容易，转嫁\n给售价难。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
