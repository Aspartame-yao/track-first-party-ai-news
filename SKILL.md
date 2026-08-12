---
name: track-first-party-ai-news
description: Monitor, deduplicate, verify, connect, and summarize first-party AI updates from official labs, documentation, changelogs, GitHub releases, arXiv, OpenReview, Hugging Face papers and model cards, and author project pages. Use for trustworthy AI daily or weekly briefs, release tracking, research radar, or topic-specific intelligence with primary-source evidence.
---

# 一手 AI 资讯雷达

正式简报只收录能回溯到一手来源的信息。媒体、社交帖子和聚合站只作为发现线索。

## 流程

1. 读取 [source-policy.md](references/source-policy.md)，按官方产品、研究、模型、代码和作者来源建立监控表。
2. 增量抓取并保存发布时间、发现时间、规范 URL、作者、版本和原始摘要。
3. 使用 `scripts/dedupe_items.py` 规范化 URL 和去重；再把同一事件的论文、模型、代码、Demo 与文档关联。
4. 对比上次快照，提炼真正变化；区分新发布、版本更新、论文、开源、预告和纠错。
5. 逐条标记官方事实、作者观点、分析推断、状态与置信度。
6. 按用户主题、技术影响、可验证性、新颖性和实际可用性排序。
7. 输出日报或周报，同时保存机器可读 JSON 和历史差异。

结构见 [item-schema.md](references/item-schema.md)，Git 参考见 [sources.md](references/sources.md)。

## 质量门

- 正式条目至少包含一个一手 URL。
- `published_at` 与 `discovered_at` 分开，避免旧闻翻炒。
- 无法回溯的信息进入 `unverified`，不进入正式摘要。
- 不把 Star、点赞或媒体热度等同于技术价值。
- 结论必须紧邻证据链接，引用原文时遵守版权限制。
