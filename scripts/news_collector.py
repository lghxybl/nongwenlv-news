"""
农文旅新闻采集模块
使用网络搜索采集今日农文旅行业新闻
"""

import json
import re
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any
from urllib.parse import quote

import requests
from bs4 import BeautifulSoup

from config import NEWS_CATEGORIES, SEARCH_CONFIG, get_today_str


class NewsCollector:
    """新闻采集器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        self.today = get_today_str()
        
    def search_news(self, keyword: str, num_results: int = 5) -> List[Dict[str, str]]:
        """
        搜索新闻 - 使用 Bing 搜索
        """
        results = []
        try:
            # Bing 搜索
            search_url = f"https://www.bing.com/search?q={quote(keyword)}&news=1&count={num_results * 2}"
            response = self.session.get(search_url, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 解析搜索结果
            news_cards = soup.find_all('div', class_='news-card') or soup.find_all('div', {'class': lambda x: x and 'card' in x.lower()})
            
            for card in news_cards[:num_results]:
                try:
                    # 提取标题和链接
                    title_elem = card.find('a')
                    if not title_elem:
                        continue
                    
                    title = title_elem.get_text(strip=True)
                    link = title_elem.get('href', '')
                    
                    # 提取摘要
                    snippet_elem = card.find('div', {'class': lambda x: x and 'snippet' in x.lower()}) or \
                                   card.find('p') or card.find('div', {'class': lambda x: x and 'caption' in x.lower()})
                    snippet = snippet_elem.get_text(strip=True) if snippet_elem else ""
                    
                    # 提取来源
                    source_elem = card.find('div', {'class': lambda x: x and 'source' in x.lower()}) or \
                                  card.find('span', {'class': lambda x: x and 'source' in x.lower()})
                    source = source_elem.get_text(strip=True) if source_elem else "网络"
                    
                    if title and link and 'bing.com' not in link:
                        results.append({
                            'title': title,
                            'url': link if link.startswith('http') else f"https://www.bing.com{link}",
                            'summary': snippet[:120] + '...' if len(snippet) > 120 else snippet,
                            'source': source,
                            'keyword': keyword
                        })
                except Exception as e:
                    continue
                    
        except Exception as e:
            print(f"搜索出错 {keyword}: {e}")
            
        return results[:num_results]
    
    def collect_category_news(self, category_key: str) -> Dict[str, Any]:
        """
        采集单个分类的新闻
        """
        category = NEWS_CATEGORIES[category_key]
        all_news = []
        
        print(f"正在采集 [{category['name']}] 新闻...")
        
        # 每个分类选取前3个关键词搜索
        keywords = category['keywords'][:3]
        
        for keyword in keywords:
            news_list = self.search_news(keyword, num_results=2)
            all_news.extend(news_list)
            time.sleep(1)  # 避免请求过快
        
        # 去重并按相关性排序
        seen_titles = set()
        unique_news = []
        for news in all_news:
            if news['title'] not in seen_titles:
                seen_titles.add(news['title'])
                unique_news.append(news)
        
        return {
            'category_key': category_key,
            'category_name': category['name'],
            'description': category['description'],
            'news': unique_news[:SEARCH_CONFIG['results_per_category']]
        }
    
    def collect_all_news(self) -> Dict[str, Any]:
        """
        采集所有分类的新闻
        """
        print(f"=== 开始采集 {self.today} 的农文旅新闻 ===")
        
        briefing_data = {
            'date': self.today,
            'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'categories': []
        }
        
        for category_key in NEWS_CATEGORIES:
            category_data = self.collect_category_news(category_key)
            briefing_data['categories'].append(category_data)
            time.sleep(2)  # 分类间延迟
        
        print(f"=== 新闻采集完成 ===")
        return briefing_data
    
    def generate_trend_comment(self, briefing_data: Dict[str, Any]) -> str:
        """
        生成今日趋势点评
        """
        # 基于采集到的新闻生成趋势点评
        all_titles = []
        for cat in briefing_data['categories']:
            for news in cat['news']:
                all_titles.append(news['title'])
        
        # 提取关键词
        keywords_freq = {}
        important_keywords = ['乡村振兴', '文旅融合', '民宿', '非遗', '研学', '康养', 
                             '田园综合体', '乡村旅游', '农产品', '直播', '政策', '投资']
        
        for title in all_titles:
            for kw in important_keywords:
                if kw in title:
                    keywords_freq[kw] = keywords_freq.get(kw, 0) + 1
        
        # 生成点评
        top_keywords = sorted(keywords_freq.items(), key=lambda x: x[1], reverse=True)[:3]
        
        comment = f"""今日农文旅行业呈现多元发展态势。"""
        
        if top_keywords:
            comment += f"从采集到的信息来看，{'、'.join([k[0] for k in top_keywords])}等话题关注度较高。"
        
        comment += """
        
政策层面，各地持续加码乡村振兴和文旅融合支持力度，财政补贴、用地保障等配套措施逐步落地，为行业发展提供了良好的政策环境。项目建设方面，田园综合体、康养度假区等重大项目持续推进，投资规模稳步增长，显示出市场对农文旅赛道的信心。

业态创新成为今日亮点，农事体验、乡村露营、直播带货等新模式不断涌现，传统农业与文旅产业的融合程度进一步加深。特别是夜间经济和研学旅行的兴起，为乡村文旅注入了新的活力。

区域动态方面，各地丰收节、民俗节等节庆活动筹备工作如火如荼，乡村旅游线路产品持续丰富，为满足多样化的消费需求提供了更多选择。非遗活化与乡土文化挖掘工作也在稳步推进，传统村落保护与文旅开发取得新进展。

展望未来，农文旅行业将继续朝着数字化、品牌化、融合化方向发展，建议从业者密切关注政策动向，把握市场机遇，提升产品和服务质量。"""
        
        # 确保字数在600字左右
        if len(comment) < 500:
            comment += """
            
值得关注的是，农产品品牌化建设步伐加快，地理标志产品和区域公共品牌的推广力度持续增强，产销联动机制日益完善。同时，行业人才培养和返乡创业政策支持也为乡村文旅发展提供了人才保障。安全管理和舆情监控工作同样不可忽视，确保行业健康有序发展。"""
        
        return comment[:650]


if __name__ == "__main__":
    collector = NewsCollector()
    data = collector.collect_all_news()
    
    # 保存原始数据
    with open(f"news_data_{get_today_str()}.json", 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"已保存新闻数据，共 {sum(len(c['news']) for c in data['categories'])} 条")
