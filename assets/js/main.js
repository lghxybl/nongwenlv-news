/**
 * 每日农文旅新闻简报 - 主脚本
 */

// 发布简报
function publishBriefing() {
    if (confirm('确认发布这篇简报吗？发布后将在网站上公开显示。')) {
        // 在实际部署中，这里会调用后端 API 或触发 GitHub Actions
        alert('发布功能需要在服务器环境中执行。\n\n本地测试方法：\n1. 运行 python scripts/publish.py\n2. 或手动将 drafts 文件移动到 published 目录');
    }
}

// 编辑简报
function editBriefing() {
    alert('编辑功能：请直接修改 drafts 目录下的 HTML 文件，然后刷新页面。');
}

// 重新生成
function regenerateBriefing() {
    if (confirm('确认重新生成简报吗？当前草稿将被覆盖。')) {
        alert('重新生成功能需要在服务器环境中执行。\n\n本地测试方法：\n运行 python scripts/generate_briefing.py');
    }
}

// 平滑滚动到锚点
document.addEventListener('DOMContentLoaded', function() {
    // 为所有锚点链接添加平滑滚动
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // 添加滚动动画
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);
    
    // 观察所有分类区块
    document.querySelectorAll('.category-section').forEach(section => {
        section.style.opacity = '0';
        section.style.transform = 'translateY(20px)';
        section.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        observer.observe(section);
    });
});

// 复制链接功能
function copyLink(url) {
    navigator.clipboard.writeText(url).then(() => {
        alert('链接已复制到剪贴板');
    }).catch(err => {
        console.error('复制失败:', err);
    });
}

// 打印简报
function printBriefing() {
    window.print();
}

// 搜索简报内容
function searchBriefings(keyword) {
    if (!keyword) return;
    
    const sections = document.querySelectorAll('.category-section');
    let found = false;
    
    sections.forEach(section => {
        const text = section.textContent.toLowerCase();
        if (text.includes(keyword.toLowerCase())) {
            section.style.display = 'block';
            found = true;
        } else {
            section.style.display = 'none';
        }
    });
    
    if (!found) {
        alert('未找到匹配的内容');
        sections.forEach(s => s.style.display = 'block');
    }
}

// 返回顶部
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// 显示/隐藏返回顶部按钮
window.addEventListener('scroll', () => {
    const btn = document.querySelector('.back-to-top');
    if (btn) {
        if (window.scrollY > 500) {
            btn.style.display = 'block';
        } else {
            btn.style.display = 'none';
        }
    }
});
