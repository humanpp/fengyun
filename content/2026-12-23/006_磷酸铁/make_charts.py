# -*- coding: utf-8 -*-
"""《磷酸铁一吨1.58万，铁锂厂还要再砍2000元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "磷酸铁的 12 月：上游挺价，下游砍价",
        source="来源：生意社（2026-12-22）、我的钢铁网（2026-12-22）。",
        punch="夹在中间的一层，两头受挤。",
        foot="说明：价格为公开市场报价，排产为机构预估。")

    kpi_row(ax, [
        ("无水磷酸铁", "15,750 元/吨", "12 月 22 日均价持平", NAVY),
        ("铁锂厂要求降幅", "1,000—2,000", "元/吨，部分新单落地", RED),
        ("电池级碳酸锂", "9.1—9.36 万元", "较前一日上调 900 元", TEAL),
        ("1 月铁锂排产", "-4.8%", "约 57.81 万吨", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么磷酸铁最难受", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("上游挺价", "磷矿、磷酸、硫酸亚铁成本有支撑，降不动"),
        ("下游砍价", "1 月铁锂排产 -4.8%，动力电芯 -5.9%"),
        ("自身过剩", "磷酸铁产能充裕，客户换供应商成本低"),
        ("库存策略", "铁锂厂维持约一周低库存，按需交付"),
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
        "成本账",
        "一吨磷酸铁锂里，两项原料各占多少（估算）",
        source="来源：我的钢铁网（2026-12-22）、生意社（2026-12-22）。",
        punch="碳酸锂约六成，磷酸铁约四成。",
        foot="说明：按 0.95 吨磷酸铁、0.23 吨碳酸锂的单耗估算，非企业成本。")

    vbars(ax, [
        ("碳酸锂\n单耗约 0.23 吨", 2.15, NAVY),
        ("磷酸铁\n单耗约 0.95 吨", 1.50, TEAL),
    ], x0=0.180, base_y=0.385, max_h=0.275, width=0.230, gap=0.190,
        scale=2.6, label_size=8.6, value_size=12.0, unit="万元")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "两项合计约 3.65 万元；动力型铁锂售价约 4.2 万元一吨",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "剩余约 5,000 元需覆盖电费、燃气、折旧、人工与利润；估算值，非企业账本。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_成本账")


def fig3():
    fig, ax = page(
        "三层账",
        "谁涨，谁跌，谁在压",
        source="来源：生意社（2026-12-22）、我的钢铁网（2026-12-22）。",
        punch="上游涨、中游跌、下游压。",
        foot="说明：为产业链位置描述，不指向具体企业。")

    columns(ax, [
        ("磷酸铁厂", NAVY, "两头受挤",
         "无水磷酸铁均价\n15,750 元/吨，横\n着走；上游磷矿、\n磷酸挺价；下游铁\n锂厂要求降 1,000\n—2,000 元/吨，部\n分新单已落地。",
         "承压", "既不够稀缺，\n也不够强势。"),
        ("铁锂厂", RED, "转手压价",
         "动力型铁锂约\n4.2 万元/吨；碳\n酸锂单耗约 0.23\n吨、磷酸铁约 0.95\n吨；成本约 3.65\n万元；1 月排产\n预计 -4.8%。",
         "压价", "客户下月少提\n货，议价有底气。"),
        ("电池厂", TEAL, "顺势减产",
         "12 月动力电芯排\n产预计 -5.9%，储\n能电芯 +0.93%；\n大容量电芯爬坡对\n冲 314 安时减量；\n方形铁锂电芯约\n0.35 元/瓦时。",
         "减产", "电芯低价，往\n上传导压价。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
