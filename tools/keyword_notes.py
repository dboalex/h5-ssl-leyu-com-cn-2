from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

# 示例配置数据，仅作为演示用途
DEMO_KEYWORD = "乐鱼体育"
DEMO_URL = "https://h5-ssl-leyu.com.cn"

@dataclass
class KeywordNote:
    """关键词笔记数据结构"""
    keyword: str
    url: str
    note: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = self.created_at

    def update_note(self, new_note: str):
        """更新笔记内容"""
        self.note = new_note
        self.updated_at = datetime.now()

    def add_tag(self, tag: str):
        """添加标签"""
        if tag not in self.tags:
            self.tags.append(tag)
            self.updated_at = datetime.now()

    def display(self) -> str:
        """返回格式化的笔记显示字符串"""
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return (
            f"关键词：{self.keyword}\n"
            f"关联 URL：{self.url}\n"
            f"笔记：{self.note or '暂无'}\n"
            f"标签：{tag_str}\n"
            f"创建时间：{self.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"更新时间：{self.updated_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
        )


def format_notes_table(notes: List[KeywordNote]) -> str:
    """将笔记列表格式化为表格字符串"""
    if not notes:
        return "（无笔记）"
    
    header = f"{'关键词':<12} {'URL':<30} {'标签':<20} {'更新时间':<20}"
    separator = "-" * 80
    lines = [header, separator]

    for note in notes:
        tag_str = ", ".join(note.tags) if note.tags else "无"
        url_short = note.url[:28] + "..." if len(note.url) > 30 else note.url
        time_str = note.updated_at.strftime("%Y-%m-%d %H:%M")
        lines.append(
            f"{note.keyword:<12} {url_short:<30} {tag_str:<20} {time_str:<20}"
        )

    return "\n".join(lines)


def create_demo_notes() -> List[KeywordNote]:
    """创建一组示例笔记，包含核心关键词和 URL"""
    note1 = KeywordNote(
        keyword=DEMO_KEYWORD,
        url=DEMO_URL,
        note="这是乐鱼体育的官方入口示例。",
        tags=["娱乐", "体育"]
    )

    note2 = KeywordNote(
        keyword="示例关键词",
        url="https://example.com",
        note="这是一个占位笔记，用于展示多笔记格式。",
        tags=["示例", "测试"]
    )

    note3 = KeywordNote(
        keyword=DEMO_KEYWORD,
        url=DEMO_URL,
        note="乐鱼体育平台体验记录。",
        tags=["体验", "体育"]
    )

    return [note1, note2, note3]


def search_notes_by_keyword(notes: List[KeywordNote], keyword: str) -> List[KeywordNote]:
    """根据关键词搜索笔记（不区分大小写）"""
    return [note for note in notes if keyword.lower() in note.keyword.lower()]


def search_notes_by_tag(notes: List[KeywordNote], tag: str) -> List[KeywordNote]:
    """根据标签搜索笔记"""
    return [note for note in notes if tag in note.tags]


def display_all_notes(notes: List[KeywordNote]) -> None:
    """打印所有笔记的详细内容"""
    for i, note in enumerate(notes, 1):
        print(f"--- 笔记 {i} ---")
        print(note.display())
        print()


if __name__ == "__main__":
    print("=== 关键词笔记演示 ===\n")

    notes = create_demo_notes()
    print("所有笔记：")
    display_all_notes(notes)

    print("=== 表格格式 ===")
    print(format_notes_table(notes))

    print("\n=== 搜索关键词 '乐鱼体育' ===")
    results = search_notes_by_keyword(notes, DEMO_KEYWORD)
    display_all_notes(results)

    print("=== 搜索标签 '体育' ===")
    results = search_notes_by_tag(notes, "体育")
    display_all_notes(results)