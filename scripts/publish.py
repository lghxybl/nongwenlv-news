"""
简报发布脚本
将草稿发布到已发布目录
"""

import os
import sys
import shutil
from datetime import datetime

from config import get_today_str, get_draft_file, DRAFTS_DIR, PUBLISHED_DIR


def publish_briefing(date_str: str = None) -> str:
    """
    发布指定日期的简报
    """
    if date_str is None:
        date_str = get_today_str()
    
    draft_file = get_draft_file(date_str)
    published_file = os.path.join(PUBLISHED_DIR, f"briefing_{date_str}.html")
    
    if not os.path.exists(draft_file):
        print(f"错误：草稿不存在: {draft_file}")
        print("请先运行 generate_briefing.py 生成草稿")
        return None
    
    # 读取草稿内容
    with open(draft_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 替换状态标签
    content = content.replace(
        '<span class="status-badge draft">待审阅</span>',
        '<span class="status-badge published">已发布</span>'
    )
    
    # 移除审阅区域
    review_section_start = content.find('<div class="review-section">')
    review_section_end = content.find('</div>', review_section_start) + 6
    
    if review_section_start != -1:
        content = content[:review_section_start] + content[review_section_end:]
    
    # 保存到已发布目录
    with open(published_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    # 删除草稿文件
    os.remove(draft_file)
    
    # 删除对应的 JSON 数据文件
    json_file = os.path.join(DRAFTS_DIR, f"data_{date_str}.json")
    if os.path.exists(json_file):
        os.remove(json_file)
    
    print(f"✅ 简报已发布: {published_file}")
    print(f"📅 发布日期: {date_str}")
    print(f"🕐 发布时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return published_file


def list_drafts():
    """
    列出所有待审阅的草稿
    """
    drafts = []
    for filename in os.listdir(DRAFTS_DIR):
        if filename.startswith('briefing_') and filename.endswith('.html'):
            date_str = filename.replace('briefing_', '').replace('.html', '')
            drafts.append(date_str)
    
    return sorted(drafts, reverse=True)


def main():
    """
    主函数
    """
    import argparse
    
    parser = argparse.ArgumentParser(description='发布农文旅新闻简报')
    parser.add_argument('--date', '-d', help='指定日期 (格式: YYYY-MM-DD)，默认为今日')
    parser.add_argument('--list', '-l', action='store_true', help='列出所有待审阅草稿')
    
    args = parser.parse_args()
    
    if args.list:
        drafts = list_drafts()
        if drafts:
            print("📋 待审阅草稿列表：")
            for draft in drafts:
                print(f"  - {draft}")
        else:
            print("📭 暂无待审阅草稿")
        return
    
    # 发布简报
    date_str = args.date or get_today_str()
    published = publish_briefing(date_str)
    
    if published:
        print("\n💡 提示：")
        print("  1. 提交更改到 GitHub: git add . && git commit -m '发布简报' && git push")
        print("  2. 网站将自动更新")


if __name__ == "__main__":
    main()
