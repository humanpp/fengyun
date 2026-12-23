# -*- coding: utf-8 -*-
"""《广州化妆品出口涨 33%，卖出去的多数还是别人的牌子》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "千亿产值，七千多家备案人",
        "广州美妆的四个数",
        source="来源：《2026 广州化妆品产业白皮书》（2026-11-05）。",
        punch="产品出海赚辛苦钱，品牌出海赚时间的钱。",
        foot="说明：产值为广州市化妆品产业年产值口径，出口为海关商品金额口径。")

    kpi_row(ax, [
        ("年产值", "超 1,000 亿元", "连续 7 年全国第一", NAVY),
        ("注册人备案人", "7,881 家", "截至 2026 年 8 月底", TEAL),
        ("备案产品", "138 万件", "超 138 万件", SLATE),
        ("化妆品出口", "64.8 亿元", "1—7 月同比 +33%", RED),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么数量多、头部少", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("制度", "备案人可以是品牌方，不必是工厂：做品牌门槛低"),
        ("分工", "工厂、品牌、服务商分开，一个人也能推产品"),
        ("结果", "参与的人多、竞争多、价格薄，头部难长大"),
        ("出口", "销往 170 多个国家和地区，2026 年增速 33%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "一个城市里的分工",
        "区与区之间，摆的是不同环节",
        source="来源：《2026 广州化妆品产业白皮书》。",
        punch="工厂、实验室、贸易商、口岸，摆在不同区。",
        foot="说明：为公开产业载体表述，不代表具体政策优惠。")

    columns(ax, [
        ("制造", NAVY, "白云、花都、从化",
         "白云美湾、\n\n中国美都、\n湾区美谷。\n\n工厂最集中，\n\n配方、灌装、\n包装都在这。",
         "分工", "把产能\n做厚。"),
        ("研发", RED, "黄埔",
         "南方美谷。\n\n定位研发、\n\n功效评价、\n检测与注册。\n\n高新技术企业\n397 家。",
         "分工", "把技术\n做深。"),
        ("出海", TEAL, "越秀、海珠、南沙",
         "越秀做贸易，\n\n海珠做数智美妆，\n南沙是跨境枢纽。\n\n出口 64.8 亿元，\n\n销往 170 多国。",
         "分工", "把通道\n做实。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图2_分区分工")


def fig3():
    fig, ax = page(
        "从产品出海到品牌出海",
        "中间隔着三道门",
        source="来源：《2026 广州化妆品产业白皮书》与公开报道。",
        punch="不是不会卖，是卖之前要先在文件上花几年钱。",
        foot="说明：为行业路径描述，不代表具体企业经验。")

    columns(ax, [
        ("合规", NAVY, "第一道门",
         "成分限制、\n\n标签规范、\n功效宣称证据。\n\n每个市场\n一套标准。\n\n法规一改，\n\n配方与备案\n都要重做。",
         "成本", "固定支出，\n摊不进订单。"),
        ("渠道", RED, "第二道门",
         "面对的不是\n\n采购经理，\n是货架、主播、\n经销商与消费者。\n\n铺货要垫资，\n\n动销要投流，\n退换要兜底。",
         "难点", "会做货，\n不等于会卖。"),
        ("品牌", TEAL, "第三道门",
         "品牌的核心\n\n不是名字，\n是信任。\n\n本地公司、\n售后、稳定供货、\n口碑被验证。\n\n要设点设厂。",
         "代价", "一次组织\n能力重建。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三道门")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
