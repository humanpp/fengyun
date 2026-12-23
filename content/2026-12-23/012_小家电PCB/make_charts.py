# -*- coding: utf-8 -*-
"""《取暖器的电路板涨了六成，小家电厂不敢跟着涨价》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "一块板怎样变成一台取暖器的成本",
        source="来源：央视财经（2026-12-22/23）。",
        punch="板涨六成，售价不敢涨；能吞的只有毛利。",
        foot="说明：价格为媒体报道的受访企业口径。")

    kpi_row(ax, [
        ("双层板年初", "650 元/㎡", "家电用，年初价格", SLATE),
        ("双层板峰值", "1,100 元/㎡", "6 月起一路上涨", RED),
        ("当前涨幅", "仍有 60%", "11 月下旬已回落", NAVY),
        ("电路板占取暖器成本", "约 20%", "PCBA 组件口径", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "小家电厂为什么不敢涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("竞争卷", "几十个品牌做同样的取暖器，涨 20 块就丢单"),
        ("渠道压", "电商、直播、批发价格透明，渠道先压一道"),
        ("季节性", "12 月正是取暖器出货季，涨价等于让订单"),
        ("难换厂", "换供应商要重新打样、验证、过认证，来不及"),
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
        "一块板的账",
        "涨价从哪里来，成本落在谁头上",
        source="来源：央视财经（2026-12-22/23）。",
        punch="上游涨价格，中游涨交期，下游吞毛利。",
        foot="说明：为成本传导描述，不代表具体企业账本。")

    hbars(ax, [
        ("电子纱同比涨幅", 214, NAVY),
        ("双层板当前涨幅", 60, RED),
        ("6—11 月相关产品涨幅", 100, TEAL),
        ("PCBA 占取暖器成本", 20, SLATE),
    ], x_right=0.850, y_top=0.740, step=0.076, bar_h=0.058,
        scale=240, value_fmt="{}%", label_size=8.2, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "一紧一松的时间差", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("紧的", "板厂挑客户：基本没有账期超 60 天的客户，付款不好就停合作"),
        ("慢的", "小家电月采购约 20 万片 PCBA，只能提前下单、协商锁价"),
        ("等明年", "机构判断明年上半年消费端配额重分配，新增产能释放后缓解"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_一块板的账")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在挑客户，谁在扛成本",
        source="来源：央视财经（2026-12-22/23）、光大证券。",
        punch="板厂开始挑客户，小家电只能挑订单。",
        foot="说明：为产业链位置描述，不指向具体企业。")

    columns(ax, [
        ("上游 原料", NAVY, "涨得最凶",
         "G75 电子纱 11 月\n报 28,900 元/吨，\n环比 +11.6%、同比\n+214%；电子布、\n覆铜板供应紧张；\nAI 算力需求抢走\n高端产能。",
         "最紧", "布的扩产按年\n算。"),
        ("中游 板厂", RED, "挑客户",
         "双层板从 650 元\n/㎡ 涨到 1,100\n元/㎡，现涨 60%；\n慈溪一家板厂月产\n4 万㎡、100 多个\n客户，账期超 60\n天的直接停合作。",
         "挑单", "价格、交期、\n账期一起紧。"),
        ("下游 小家电", TEAL, "吞成本",
         "PCBA 占取暖器成\n本约 20%；慈溪\n一家企业月采购约\n20 万片；短期难\n换供应商；只能提\n前下单、协商锁价，\n不敢涨售价。",
         "扛", "把成本吞进毛\n利里。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
