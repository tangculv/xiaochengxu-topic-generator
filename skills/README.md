---
title: 公众号创作全流程 Skills
version: 1.0
created: 2026-04-05
---

# 公众号创作全流程 Skills

本目录收录了覆盖公众号内容创作完整链路的一组 Skill，可在 Claude / Cursor / OpenClaw 等支持 Skills 的 AI 平台中直接使用。

---

## 技能总览

| # | Skill 文件 | 功能说明 |
|---|-----------|---------|
| 1 | [01-热点搜集筛选.md](01-热点搜集筛选.md) | 从微信、微博、知乎、抖音等平台搜集热点，按相关度、时效性筛选 |
| 2 | [02-热点评估.md](02-热点评估.md) | 对候选热点进行多维评分，输出"值不值得写"的结论 |
| 3 | [03-公众号文章创作.md](03-公众号文章创作.md) | 根据热点和风格模板创作完整公众号文章，支持多种写作风格 |
| 4 | [04-配图头图生成.md](04-配图头图生成.md) | 为文章生成封面图及配图的 AI 绘图提示词（兼容 DALL-E / Midjourney / SD） |
| 5 | [05-公众号排版.md](05-公众号排版.md) | 将 Markdown 文章转换为公众号可粘贴的富文本排版格式 |
| 6 | [06-公众号发布草稿箱.md](06-公众号发布草稿箱.md) | 调用微信公众平台 API，将文章和配图自动推送至草稿箱 |
| 附 | [风格训练.md](风格训练.md) | 用自己的历史文章训练专属写作风格，让 AI 模仿你的笔触 |

---

## 全流程示意图

```
热点搜集筛选 (Skill 1)
      ↓
热点评估 (Skill 2)
      ↓ 通过评估的热点
公众号文章创作 (Skill 3) ← 风格训练 (附)
      ↓
配图 / 头图生成 (Skill 4)
      ↓
公众号排版 (Skill 5)
      ↓
发布到草稿箱 (Skill 6)
```

---

## 快速开始

### 方式一：在 Claude 对话中直接引用

将对应 Skill 文件的内容粘贴为系统 Prompt，或在对话中发送：

```
请按照《公众号文章创作》Skill 的要求，帮我写一篇关于"XXX热点"的文章，风格选"知识博主"。
```

### 方式二：安装到 Claude Code / OpenClaw

```bash
# 将整个 skills/ 目录放置在 Claude 可读取的路径下
# 或在 CLAUDE.md 中 import 需要的 Skill
```

### 方式三：Cursor Rules

将需要的 Skill 内容复制到 `.cursorrules` 中，或在 Composer 中加载对应 Skill 文件。

---

## 写作风格支持

本套 Skills 内置以下风格模板，文章创作时可按需选择：

| 风格 ID | 风格名称 | 适合场景 |
|--------|---------|---------|
| `style-knowledge` | 知识博主 | 深度干货、涨知识类 |
| `style-narrative` | 故事叙事 | 情感共鸣、人物故事类 |
| `style-opinion` | 观点评论 | 热点点评、立场鲜明类 |
| `style-practical` | 实用教程 | 工具推荐、操作步骤类 |
| `style-humor` | 幽默吐槽 | 轻松娱乐、反差笑点类 |

自定义风格：见 [风格训练.md](风格训练.md)

---

## 参考来源

- [baoyu-skills](https://github.com/JimLiu/baoyu-skills) — 宝玉博主公众号发布、信息图等实用 Skills
- [ljg-skills](https://github.com/lijigang/ljg-skills) — 李继刚内容铸卡、论文阅读等 Skills
