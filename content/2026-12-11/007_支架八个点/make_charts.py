# -*- coding: utf-8 -*-
"""《组件降价的压力，最后落在只赚 8 个点的支架上》配套图表

事实口径：
  · 支架中游制造利润率 8%—12%；钢材与铝合金占成本 40%—50%。
  · 固定支架占比约 65%，跟踪渗透率年升约 1.5 个百分点。
  · 跟踪支架系统效率较固定式提升 10%—25%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "八个点",
        "光伏支架的四个数",
        source="来源：全球及中国光伏支架行业产业链分析报告 2026—2035。",
        punch="钢价涨 5%，就吃掉四分之一利润。",
        foot="说明：为行业通行口径，不同企业与产品差异较大。")

    kpi_row(ax, [
        ("中游制造利润率", "8%—12%", "支架环节", RED),
        ("钢材与铝材占成本", "40%—50%", "几乎是「卖钢」的生意", NAVY),
        ("固定支架占比", "约 65%", "跟踪支架仍在渗透", SLATE),
        ("跟踪支架发电增益", "10%—25%", "相对固定式", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "夹在中间的那 8 个点", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("上游", "钢厂随行就市，价格不由支架厂定。"),
        ("下游", "电站业主招标定死价格，改不了。"),
        ("中间", "8 个点就是全部缓冲；钢价涨 5%，吃掉四分之一。"),
        ("一句话", "订单来了可以加班，钢材涨了只能自己扛。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_八个点")


def fig2():
    fig, ax = page(
        "三道槛",
        "为什么便宜解决不了这个问题",
        source="来源：pv magazine 2026-11-30，经太阳能光伏支架网 2026 转述。",
        punch="报价单之外，还有一份银行的尽调清单。",
        foot="说明：为行业观察结论，不同市场与项目差异较大。")

    columns(ax, [
        ("第一道", NAVY, "认证完整性",
         "结构计算书\n风洞报告\n二十五年质保条款\n三样都不能少\n且审得比三年前严",
         "低价方案最不愿给", "一份风洞报告\n成本不低"),
        ("第二道", TEAL, "本地服务",
         "出了事多久到现场\n海外项目要本地团队\n运维响应写进合同\n不是口头承诺",
         "考验的是布局", "卖完就走\n拿不到下一单"),
        ("第三道", RED, "可融资性",
         "银行要审供应商\n质保不被认可\n项目就融不到资\n价格再低也没用\n不写在招标文件里",
         "最容易被忽略", "也最致命\n它把行业分两层"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三道槛")


def fig3():
    fig, ax = page(
        "压力传导",
        "降价是怎么一步步落到支架上的",
        source="来源：SMM 光伏视界 2026-12-07；行业分析 2026。",
        punch="每一层都在做「合理」的选择，加起来就不合理。",
        foot="说明：为传导逻辑示意，各环节让价幅度因项目而异。")

    flow(ax, [
        ("组件贴近成本", "0.690 元/瓦\n压不动了", RED),
        ("业主压 BOS", "只能从支架\n桩基线缆里找", NAVY),
        ("EPC 转压支架", "看得见、压得动\n替换成本低", SLATE),
        ("支架 8 个点", "只能省钢\n或省工时", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "为什么支架最容易被压", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("看得见", "一排排钢架子立在那儿，用了多少吨钢，业主心里有数。"),
        ("压得动", "能做支架的企业多，报价容易比，替换成本不高。"),
        ("暴露得晚", "便宜的那部分不会在验收时露，会在五年后露。"),
        ("一句话", "支架不是普通零件，它是承重结构，要撑二十五年。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_压力传导")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
