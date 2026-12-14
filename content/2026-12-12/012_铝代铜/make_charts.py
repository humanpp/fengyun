# -*- coding: utf-8 -*-
"""《铝比铜便宜九成，空调换热器为什么还是不敢全换》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "这笔账为什么这么诱人",
        source="来源：家电科技期刊卷首语 2026-09-02；公开行业资料。",
        punch="单台省两三百，而空调一台就赚几百。",
        foot="说明：按铜铝价差高峰期口径测算，随价格变动。")

    kpi_row(ax, [
        ("一台空调用铜", "6 公斤", "铜材成本约 500 元", NAVY),
        ("换成铝", "约 120 元", "价格约铜的十分之一", TEAL),
        ("单台可省", "200—300 元", "毛利仅几百元", RED),
        ("铜的对外依存", "约 80%", "空调占全国铜消费 10%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "铝差在哪，四条同时差", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("导热", "铝的导热率只有铜的 60% 左右。"),
        ("焊接", "熔点低、材质软，钎焊温度窗口只有约 25 摄氏度。"),
        ("腐蚀", "潮湿环境易点蚀穿孔，沿海被放大；靠喷锌与涂层补。"),
        ("寿命", "优化后 8—10 年，铜管 15—20 年。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "寿命这道坎",
        "优化后的铝管，还是差 5 到 10 年",
        source="来源：三个皮匠报告《中国空调行业铝应用研究白皮书》2026。",
        punch="差的不只是年数，是沿海地区敢不敢用。",
        foot="说明：铝为喷锌与焊环改良后的优化工艺水平。")

    vbars(ax, [
        ("铜管", 20, NAVY),
        ("优化后铝管", 10, RED),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.150, gap=0.120,
        scale=20.0, label_size=8.6, value_size=13.0, unit=" 年")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "腐蚀这一头，数据是有的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "3003 系列喷锌铝管：中性盐雾 1,000 小时、酸性盐雾 600 小时无泄漏；稀土铝合金加喷锌与阳极氧化，耐盐雾最高 2,000 小时，寿命到 10 年。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_寿命与技术")


def fig3():
    fig, ax = page(
        "三个市场，三种进度",
        "全铝换热器房间空调的占比",
        source="来源：家电科技期刊卷首语 2026-09-02。",
        punch="不是没验证，是验证的地方不在中国。",
        foot="说明：占比为全铝换热器房间空调在当地市场的份额。")

    columns(ax, [
        ("日本", TEAL, "40%—50%",
         "全铝换热器房间\n空调已占近半。\n\n大金 2011 年就\n开发全铝微通道\n热泵空调。",
         "基础", "跑了十几年，\n有长期数据。"),
        ("韩国与东南亚", NAVY, "30%—40%",
         "同一条路线，\n进度略慢。\n\n铝在汽车空调、\n冰箱已规模化。",
         "可借鉴", "场景不同，\n但工艺相通。"),
        ("中国", RED, "仍是少数",
         "标准刚起步：\n团标 2025 年 12 月\n发布，只管生产线；\n国标修订刚启动。",
         "卡在", "缺成品端标准，\n缺长期实测数据。"),
    ], y=0.205, h=0.490, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三个市场")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
