"""
简报生成模块
将采集的新闻数据生成 HTML 简报页面
"""

import json
import os
from datetime import datetime
from typing import Dict, Any

from config import (
    NEWS_CATEGORIES, BRIEFING_CONFIG, SITE_CONFIG,
    get_today_str, get_draft_file, DRAFTS_DIR, PUBLISHED_DIR, TEMPLATES_DIR
)
from news_collector import NewsCollector


class BriefingGenerator:
    """简报生成器"""
    
    def __init__(self):
        self.collector = NewsCollector()
        
    def generate_html(self, briefing_data: Dict[str, Any], is_draft: bool = True) -> str:
        """
        生成简报 HTML 页面
        """
        date_str = briefing_data['date']
        trend_comment = self.collector.generate_trend_comment(briefing_data)
        
        # 生成分类内容
        categories_html = ""
        for cat in briefing_data['categories']:
            categories_html += self._generate_category_section(cat)
        
        # 状态标签
        status_badge = '<span class="status-badge draft">待审阅</span>' if is_draft else '<span class="status-badge published">已发布</span>'
        
        # 审阅按钮（仅草稿）
        review_section = """
        <div class="review-section">
            <h3>审阅操作</h3>
            <p>请检查以下内容，确认无误后点击发布：</p>
            <div class="review-actions">
                <button class="btn btn-primary" onclick="publishBriefing()">批准发布</button>
                <button class="btn btn-secondary" onclick="editBriefing()">编辑修改</button>
                <button class="btn btn-danger" onclick="regenerateBriefing()">重新生成</button>
            </div>
        </div>
        """ if is_draft else ""
        
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>每日农文旅简报 - {date_str}</title>
    <link rel="stylesheet" href="../assets/css/style.css">
</head>
<body>
    <header class="site-header">
        <div class="container">
            <h1>{SITE_CONFIG['title']}</h1>
            <p class="subtitle">{SITE_CONFIG['subtitle']}</p>
            <nav class="main-nav">
                <a href="../index.html">首页</a>
                <a href="../archive.html">历史简报</a>
                <a href="../about.html">关于</a>
            </nav>
        </div>
    </header>

    <main class="container">
        <article class="briefing">
            <header class="briefing-header">
                <div class="briefing-meta">
                    <span class="date">{date_str}</span>
                    {status_badge}
                </div>
                <h2>每日农文旅行业新闻简报</h2>
                <p class="briefing-desc">覆盖政策、项目、活动、创新、品牌、非遗、数据等八大维度</p>
            </header>

            <div class="briefing-content">
                {categories_html}
                
                <section class="trend-comment">
                    <h2>今日趋势点评</h2>
                    <div class="comment-content">
                        {trend_comment}
                    </div>
                </section>
            </div>

            {review_section}
        </article>
    </main>

    <footer class="site-footer">
        <div class="container">
            <p>{SITE_CONFIG['title']} | 每日更新</p>
            <p class="copyright">© {datetime.now().year} {SITE_CONFIG['author']}</p>
        </div>
    </footer>

    <script src="../assets/js/main.js"></script>
</body>
</html>"""
        
        return html
    
    def _generate_category_section(self, category: Dict[str, Any]) -> str:
        """
        生成分类新闻区块
        """
        news_items = ""
        for i, news in enumerate(category['news'], 1):
            news_items += f"""
                <div class="news-item">
                    <div class="news-rank">{i}</div>
                    <div class="news-content">
                        <h3><a href="{news['url']}" target="_blank" rel="noopener">{news['title']}</a></h3>
                        <p class="news-summary">{news['summary']}</p>
                        <div class="news-meta">
                            <span class="source">来源：{news['source']}</span>
                        </div>
                    </div>
                </div>
            """
        
        if not news_items:
            news_items = '<p class="no-news">今日暂无相关新闻</p>'
        
        return f"""
        <section class="category-section" id="{category['category_key']}">
            <h2>
                <span class="category-icon">{self._get_category_icon(category['category_key'])}</span>
                {category['category_name']}
            </h2>
            <p class="category-desc">{category['description']}</p>
            <div class="news-list">
                {news_items}
            </div>
        </section>
        """
    
    def _get_category_icon(self, category_key: str) -> str:
        """获取分类图标"""
        icons = {
            'policy': '📋',
            'project': '🏗️',
            'activity': '🎉',
            'innovation': '💡',
            'brand': '🏷️',
            'heritage': '🏛️',
            'market': '📊',
            'general': '📰'
        }
        return icons.get(category_key, '📄')
    
    def create_draft(self) -> str:
        """
        创建简报草稿
        """
        print("=== 开始生成简报草稿 ===")
        
        # 采集新闻
        briefing_data = self.collector.collect_all_news()
        
        # 生成 HTML
        html = self.generate_html(briefing_data, is_draft=True)
        
        # 保存草稿
        draft_file = get_draft_file()
        with open(draft_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        # 同时保存 JSON 数据
        json_file = os.path.join(DRAFTS_DIR, f"data_{get_today_str()}.json")
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(briefing_data, f, ensure_ascii=False, indent=2)
        
        print(f"草稿已保存: {draft_file}")
        return draft_file
    
    def publish(self, date_str: str = None) -> str:
        """
        发布简报（将草稿移动到已发布目录）
        """
        if date_str is None:
            date_str = get_today_str()
        
        draft_file = get_draft_file(date_str)
        published_file = os.path.join(PUBLISHED_DIR, f"briefing_{date_str}.html")
        
        if not os.path.exists(draft_file):
            raise FileNotFoundError(f"草稿不存在: {draft_file}")
        
        # 读取草稿并更新状态
        with open(draft_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 替换状态标签
        content = content.replace(
            '<span class="status-badge draft">待审阅</span>',
            '<span class="status-badge published">已发布</span>'
        )
        
        # 移除审阅区域
        content = content.replace(
            '''<div class="review-section">
            <h3>审阅操作</h3>
            <p>请检查以下内容，确认无误后点击发布：</p>
            <div class="review-actions">
                <button class="btn btn-primary" onclick="publishBriefing()">批准发布</button>
                <button class="btn btn-secondary" onclick="editBriefing()">编辑修改</button>
                <button class="btn btn-danger" onclick="regenerateBriefing()">重新生成</button>
            </div>
        </div>''',
            ''
        )
        
        # 保存到已发布目录
        with open(published_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # 删除草稿
        os.remove(draft_file)
        
        print(f"简报已发布: {published_file}")
        return published_file


if __name__ == "__main__":
    generator = BriefingGenerator()
    draft = generator.create_draft()
    print(f"简报草稿生成完成: {draft}")
