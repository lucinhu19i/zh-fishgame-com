import json
import datetime

class SiteSummary:
    def __init__(self, name, url, keywords, description, tags):
        self.name = name
        self.url = url
        self.keywords = keywords
        self.description = description
        self.tags = tags
        self.created_at = datetime.datetime.utcnow()

    def to_dict(self):
        return {
            "name": self.name,
            "url": self.url,
            "keywords": self.keywords,
            "tags": self.tags,
            "description": self.description,
            "created_utc": self.created_at.isoformat()
        }

    def formatted_summary(self):
        kw_list = ", ".join(self.keywords)
        tag_list = ", ".join(self.tags)
        lines = [
            f"站点名称：{self.name}",
            f"访问地址：{self.url}",
            f"核心关键词：{kw_list}",
            f"标签分类：{tag_list}",
            f"简短说明：{self.description}",
            f"摘要时间：{self.created_at.strftime('%Y-%m-%d %H:%M UTC')}"
        ]
        return "\n".join(lines)


def load_default_sites():
    return [
        SiteSummary(
            name="捕鱼游戏乐园",
            url="https://zh-fishgame.com",
            keywords=["捕鱼游戏", "街机", "射击", "街机捕鱼"],
            description="一个专注于经典捕鱼游戏玩法与资讯的在线平台，提供多种捕鱼游戏介绍和攻略。",
            tags=["捕鱼", "游戏", "街机", "休闲"]
        ),
        SiteSummary(
            name="深海捕鱼网",
            url="https://deep-fish.example.com",
            keywords=["深海捕鱼", "大鱼挑战", "炮台升级"],
            description="模拟深海渔猎体验，收集稀有鱼种并升级捕鱼装备。",
            tags=["捕鱼", "模拟", "升级", "RPG"]
        ),
        SiteSummary(
            name="渔乐无限",
            url="https://fish-fun.example.org",
            keywords=["捕鱼游戏", "多人联机", "竞技排行榜"],
            description="支持多人在线竞赛的捕鱼游戏社区，实时排行与奖励机制。",
            tags=["捕鱼", "多人", "竞技", "排行榜"]
        )
    ]


def generate_report(sites):
    lines = []
    lines.append("=" * 48)
    lines.append("  内置站点摘要报告")
    lines.append(f"  生成时间：{datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
    lines.append("=" * 48)
    lines.append("")
    for idx, site in enumerate(sites, 1):
        lines.append(f"--- 站点 {idx} ---")
        lines.append(site.formatted_summary())
        lines.append("")
    lines.append("=" * 48)
    lines.append(f"共收录站点：{len(sites)} 个")
    lines.append("=" * 48)
    return "\n".join(lines)


def export_json(sites):
    return json.dumps([s.to_dict() for s in sites], ensure_ascii=False, indent=2)


def main():
    site_list = load_default_sites()

    print("\n生成摘要报告：\n")
    report = generate_report(site_list)
    print(report)

    print("\n\nJSON 数据：\n")
    json_output = export_json(site_list)
    print(json_output)

    print("\n程序执行完毕，未发起任何外部请求。")


if __name__ == "__main__":
    main()