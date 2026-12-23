# -*- coding: utf-8 -*-
"""《磷矿进了战略矿产目录，一吨 1100 元还批不了新矿》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "磷矿的四个数",
        "2026 年的价格与资源",
        source="来源：三个皮匠、SMM、开源证券、隆众资讯（2026）。",
        punch="稀缺不是故事，是储量表。",
        foot="说明：价格为 30% 品位均价口径，供需差为机构预测。")

    kpi_row(ax, [
        ("上半年均价", "1013元", "30% 品位，同比 −0.69%", NAVY),
        ("富矿储量占比", "10%", "30% 以上品位不足一成", RED),
        ("磷酸铁锂耗矿", "1200万吨", "2026 年，同比 +65%", TEAL),
        ("2026 缺口", "32万吨", "2028 年转为过剩", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么矿价跌不下去也涨不上去", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("下沿", "高品位采选成本在涨，跌破 900 元就开始亏"),
        ("上沿", "硫磺涨 89.3%，磷肥厂成本吃紧，矿价涨不动"),
        ("制度", "2026 年 6 月入战略矿产目录，新矿权不再批"),
        ("分化", "湖北 28% 报 930—970 元，22% 品位只有 490 元"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "供需缺口",
        "2028 年才会转松",
        source="来源：开源证券（2026-06）。",
        punch="政策做减法比市场做加法快。",
        foot="说明：供需差预测值，单位万吨，2028 年为转为过剩的幅度。")

    vbars(ax, [
        ("2026 年\n（万吨）", 32, SLATE),
        ("2027 年\n（万吨）", 131, NAVY),
        ("2028 年\n（万吨）", 975, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=1050.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2027—2030 年每年新增产能约 2,560 至 4,260 万吨", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为供需差预测值，柱高按 1050 归一；正值为缺口。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_供需缺口")


def fig3():
    fig, ax = page(
        "三方的位置",
        "谁离矿近，谁的日子好",
        source="来源：公开报道与行业资料整理。",
        punch="有矿的净利率能到五成。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("矿山", NAVY, "最硬的一段",
         "云天化的\n\n天宁矿业\n净利率 51.8%。\n\n川恒的\n福麟矿业\n\n净利率 47.8%。\n\n成本固定，\n\n售价市场定。",
         "位置", "资源在手，\n利润自来。"),
        ("磷肥厂", RED, "两头被挤",
         "硫磺同比\n\n涨 89.3%。\n\n矿价站在\n\n千元以上。\n\n磷肥产量\n下滑，只能\n\n刚需补库。",
         "处境", "不能涨价，\n只能减产。"),
        ("磷酸铁锂", TEAL, "增量但有限",
         "2026 年\n\n产量 618 万吨，\n耗矿 1,200 万吨\n\n同比 +65%。\n\n但新能源\n只占消费 10%，\n\n拉不动总需求。",
         "角色", "抬高底部，\n托不住上限。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三方的位置")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
