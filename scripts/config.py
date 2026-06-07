"""
农文旅新闻简报 - 配置文件
"""

import os
from datetime import datetime

# 项目路径
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRAFTS_DIR = os.path.join(BASE_DIR, "drafts")
PUBLISHED_DIR = os.path.join(BASE_DIR, "published")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# 新闻分类配置
NEWS_CATEGORIES = {
    "policy": {
        "name": "政策类",
        "keywords": [
            "乡村振兴 政策", "文旅发展 规划", "农业现代化 指导意见",
            "财政补贴 乡村", "民宿管理 规定", "非遗保护 政策",
            "农业农村部 会议", "文旅局 发文", "城乡融合 政策"
        ],
        "description": "顶层政策、专项扶持、行业规范、会议发文"
    },
    "project": {
        "name": "项目建设类",
        "keywords": [
            "田园综合体 开工", "农文旅小镇 签约", "康养度假区 建设",
            "民宿集群 改造", "乡村文旅综合体 开业", "文旅投融资",
            "乡村旅游 招商", "智慧文旅 系统", "游客中心 建设"
        ],
        "description": "重大项目、小微项目、招商合作、基建配套"
    },
    "activity": {
        "name": "区域动态 & 文旅活动类",
        "keywords": [
            "丰收节 活动", "民俗节 乡村", "赏花节 旅游",
            "村BA 赛事", "乡村旅游线路 推出", "网红乡村 打卡",
            "A级景区 乡村", "古村落 旅游", "农货展销会"
        ],
        "description": "节庆活动、文体活动、线路产品、景区运营"
    },
    "innovation": {
        "name": "业态创新类",
        "keywords": [
            "农事体验 旅游", "乡村露营 基地", "乡村剧本杀",
            "乡村夜市 经济", "农业文创 融合", "研学旅行 新业态",
            "乡村直播带货", "林下经济 文旅", "非遗旅游 体验"
        ],
        "description": "体验业态、夜间经济、融合业态、直播电商"
    },
    "brand": {
        "name": "农产品 & 品牌类",
        "keywords": [
            "地理标志产品 文旅", "农产品 伴手礼", "区域公共品牌 乡村",
            "乡村特产 推广", "农旅商超 合作", "产地直供 旅游",
            "文创礼盒 农产品", "品牌评选 农业"
        ],
        "description": "农产文旅化、品牌建设、产销联动"
    },
    "heritage": {
        "name": "非遗 & 乡土文化类",
        "keywords": [
            "非遗活化 旅游", "传统技艺 体验", "古村落保护 开发",
            "乡土故事 挖掘", "红色文化 乡村", "乡土博物馆",
            "民俗 旅游体验", "古民居 修缮", "古道 文旅"
        ],
        "description": "非遗活化、古建保护、文化挖掘"
    },
    "market": {
        "name": "市场数据 & 行业趋势类",
        "keywords": [
            "乡村旅游 数据", "民宿入住率 统计", "乡村游 客单价",
            "亲子游 趋势", "短途游 乡村", "农文旅 报告",
            "乡村旅游 接待人次", "行业分析 农文旅", "标杆案例 乡村运营"
        ],
        "description": "运营数据、消费趋势、行业报告、标杆案例"
    },
    "general": {
        "name": "综合资讯类",
        "keywords": [
            "乡村旅游示范村", "精品民宿 评选", "最美乡村 榜单",
            "乡村文旅 人才培训", "返乡创业 政策", "景区安全 通知",
            "农文旅 论坛", "行业交流 考察", "乡村文旅 荣誉"
        ],
        "description": "荣誉榜单、人才建设、安全舆情、交流学习"
    }
}

# 搜索配置
SEARCH_CONFIG = {
    "results_per_category": 5,
    "news_sources": [
        "人民网", "新华网", "央视网", "农业农村部", "文旅部",
        "中国旅游报", "农民日报", "中国新闻网", "澎湃新闻",
        "界面新闻", "财新网", "第一财经", "南方周末",
        "各省文旅厅", "各省农业农村厅"
    ]
}

# 简报配置
BRIEFING_CONFIG = {
    "items_per_category": 5,
    "summary_length": 80,
    "trend_comment_length": 600,
    "publish_time": "21:00"
}

# 网站配置
SITE_CONFIG = {
    "title": "每日农文旅行业新闻简报",
    "subtitle": "聚焦乡村振兴 · 文旅融合 · 农业现代化",
    "author": "农文旅观察",
    "description": "每日精选农文旅行业热点新闻，覆盖政策、项目、活动、创新、品牌、非遗、数据等八大维度",
    "base_url": "https://yourusername.github.io/nongwenlv-news",
    "github_repo": "yourusername/nongwenlv-news"
}

def get_today_str():
    """获取今日日期字符串"""
    return datetime.now().strftime("%Y-%m-%d")

def get_draft_file(date_str=None):
    """获取草稿文件路径"""
    if date_str is None:
        date_str = get_today_str()
    return os.path.join(DRAFTS_DIR, f"briefing_{date_str}.html")

def get_published_file(date_str=None):
    """获取已发布文件路径"""
    if date_str is None:
        date_str = get_today_str()
    return os.path.join(PUBLISHED_DIR, f"briefing_{date_str}.html")
