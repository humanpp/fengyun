# -*- coding: utf-8 -*-
"""《内存涨了四倍，手机贵了一千，销量还跌了三成》配套图表

事实口径（中国经济网 2026-12-04；日经中文网 2026-12-03；小米三季报；CINNO）：
  · 同版本内存较 2025Q1 涨近 4 倍；12GB+512GB 单套涨约 1500 元。
  · DRAM 连续 10 个月新高，较 2025 年末翻倍以上。
  · 小米 Q3 ASP 1486 元 +39.8%；出货 -29.1%，收入 -0.8%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "涨的是内存，贵的是手机",
        "2026 年这一轮涨价的三个数",
        source="来源：中国经济网 2026-12-04；日经中文网 2026-12-03；小米集团三季报。",
        punch="内存涨价的原因是 AI 太火，被劝退的是买千元机的人。",
        foot="说明：内存涨幅为企业采购口径；DRAM 公开市场涨幅口径不同。")

    kpi_row(ax, [
        ("同版本内存", "近4倍", "较 2025 年一季度", RED),
        ("12GB+512GB", "1500元", "单套涨价金额", NAVY),
        ("旗舰机调价", "1000元", "18Fold 全版本", SLATE),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "一台千元机，光内存就贵了 1500 块", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "这不是薄利，是卖一台亏一台——所以低端机型被主动砍掉了。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "便宜手机正在消失，比手机变贵更值得注意。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_涨了多少")


def fig2():
    fig, ax = page(
        "少卖 1260 万台，收入几乎没少",
        "小米 2026 年第三季度手机业务",
        source="来源：小米集团 2026 年三季报；CINNO Research、Counterpoint 预测。",
        punch="不是卖不动，是不想卖。",
        foot="说明：ASP 为单机平均售价；出货量为全球口径。")

    columns(ax, [
        ("出货量", SLATE, "-29.1%",
         "· 3070 万台\n"
         "· 去年同期 4330 万台\n"
         "· 少卖 1260 万台",
         "对比", "全球市场\n同比 -14%"),
        ("手机收入", NAVY, "-0.8%",
         "· 几乎没少\n"
         "· 高端占比提升\n"
         "· 低端主动收缩",
         "对比", "量跌价升\n账才对得上"),
        ("单机均价", RED, "1486 元",
         "· 同比 +39.8%\n"
         "· 创历史新高\n"
         "· 6000 元以上 4.4%",
         "对比", "涨的是结构\n不是需求"),
    ], y=0.360, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_钱去哪了")


def fig3():
    fig, ax = page(
        "同一条成本，压到三个品类",
        "涨价的不只是手机",
        source="来源：同花顺 2026-12-04；索尼、任天堂、Valve 公开调整信息。",
        punch="一台还没上市的游戏机，连定价都定不下来。",
        foot="说明：各品类调价原因包含存储成本，也含其他因素。")

    columns(ax, [
        ("游戏主机", RED, "连硬件都不敢亏",
         "· PS5 国行 4 月上调\n"
         "· Switch 2 于 9 月调价\n"
         "· 硬件卖吆喝模式在退",
         "信号", "靠软件赚利润\n这条路变窄"),
        ("新游戏机", SLATE, "定价定不下来",
         "· Steam Machine\n"
         "· 11-19 更新预订\n"
         "· 售价与产量未定",
         "信号", "连报价\n都给不出"),
        ("PC", NAVY, "两个市场在抢",
         "· Mac mini 缺货\n"
         "· 国内二手溢价\n"
         "· AI 开发者在抢购",
         "信号", "同一个零件\n两拨人在抢"),
    ], y=0.360, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_传导链")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
