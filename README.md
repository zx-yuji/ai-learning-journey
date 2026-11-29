# AI 学习之旅

一套把「学 AI → 记录 → 分享 → 获得反馈」跑通的最小可用结构。基于 MkDocs Material + GitHub Pages + giscus，全部免费。

## 它解决了什么

| 你的需求 | 对应方案 |
| --- | --- |
| 把经历记下来 | `docs/til/posts/` 下每天一篇 Markdown，blog 插件自动按日期归档 |
| 得到反馈 | giscus 评论区（读者用 GitHub 账号留言）+ GitHub Issues |
| 分享给别人 | GitHub Pages 免费托管，推送后一条命令发布成网站 |

## 目录结构

```
ai-learning-journey/
├── mkdocs.yml                     # 站点配置（导航、主题、blog 插件）
├── requirements.txt               # 依赖
├── docs/
│   ├── index.md                   # 首页
│   ├── about.md                   # 关于页
│   ├── resources.md               # 学习资源页
│   ├── records/                    # 学习记录：日期索引 + 每天一个页面
│   │   ├── index.md
│   │   └── 2026-11-28.md
│   ├── reviews/                    # 老师点评：同样按日期分
│   │   ├── index.md
│   │   └── 2026-11-28.md
│   ├── insights/                   # 我的心得：自己的想法与判断
│   │   └── index.md
│   └── til/
│       └── posts/                 # 你的 TIL 笔记都放这里
│           ├── .meta.yml          # 让所有文章自动开启评论
│           └── 2026-11-27.md      # 示例笔记（照着写就行）
├── templates/
│   └── til-template.md            # 新笔记模板，复制它开始写
├── overrides/
│   └── partials/
│       └── comments.html          # giscus 评论区（需填 ID）
└── .github/ISSUE_TEMPLATE/
    └── feedback.md                # 反馈 Issue 模板
```

## 第一步：确认用户名（已填好 zx-yuji）

本项目已经把 GitHub 用户名填成 `zx-yuji`（展示昵称保留 `yuji`），你不需要改任何东西就能直接用。

如果你 fork 了本项目想改成自己的，全局搜索 `zx-yuji` 替换成你的用户名即可，涉及 `mkdocs.yml`、`overrides/partials/comments.html` 和 `docs/*.md`。

## 第二步：本地预览

```bash
# 进入项目目录
cd ai-learning-journey

# 创建虚拟环境（只需一次）
python -m venv .venv

# 激活（Windows）
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 安装依赖（只需一次）
pip install -r requirements.txt

# 启动本地预览
mkdocs serve
```

打开 http://127.0.0.1:8000 就能看到效果。修改文件后页面会自动刷新。

## 第三步：发布到 GitHub Pages

1. 在 GitHub 上新建一个仓库，名字建议就用 `ai-learning-journey`
2. 把本项目推上去：

```bash
git init
git add .
git commit -m "初始化学习主页"
git remote add origin https://github.com/zx-yuji/ai-learning-journey.git
git branch -M main
git push -u origin main
```

3. 一条命令构建并发布：

```bash
mkdocs gh-deploy
```

它会自动创建 `gh-pages` 分支。然后去仓库 **Settings → Pages**，把 Source 选为 `gh-pages` 分支，保存。

以后每次写完笔记，执行：

```bash
git add . && git commit -m "新增 TIL" && git push
mkdocs gh-deploy
```

## 第四步：配置 giscus（让评论区跑起来）

> 目前评论区的脚本里是占位 ID，不配置的话不会显示。

1. **安装 giscus App**：打开 https://github.com/apps/giscus ，点 Install，选择你的仓库并授权
2. **生成配置**：打开 https://giscus.app/ ，按页面提示填写仓库名，它会生成一段 `<script>` 代码
3. **复制四个值**填到 `overrides/partials/comments.html`：

| 脚本里的字段 | 填到哪里 |
| --- | --- |
| `data-repo` | 填 `zx-yuji/ai-learning-journey`（本项目已填好） |
| `data-repo-id` | 替换 `REPLACE_WITH_REPO_ID` |
| `data-category-id` | 替换 `REPLACE_WITH_CATEGORY_ID` |

4. 确认仓库的 **Settings → Features → Discussions** 已勾选

重新执行 `mkdocs gh-deploy`，评论区就出现了。

## 日常使用流程

1. 复制 `templates/til-template.md` 到 `docs/til/posts/`，文件名用当天日期，如 `2026-11-28.md`
2. 改掉 front matter 里的 `title`、`date`、`tags`
3. 写内容——用自己的话，写清楚一个点就算成功
4. 推送并发布（见上面的命令）

blog 插件会自动把它加到时间线里，不需要手动维护目录。

## 学习资源出处

这套方法里的资源都是我在 GitHub 上实际搜到的：

- [youngyangyang04/llm-master](https://github.com/youngyangyang04/llm-master) — 中文 LLM 全栈学习路线
- [dipakkr/awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering) — AI 工程资源合集
- [giscus/giscus](https://github.com/giscus/giscus) — 评论系统
- [kepano/kepano-obsidian](https://github.com/kepano/kepano-obsidian) — Obsidian 知识库模板（如果你后面想用 Obsidian 写笔记）

## 可选：用 Obsidian 本地写

目前直接用 Markdown 文件写就够了。如果你以后想要双链、图谱等知识管理功能，可以装 Obsidian，把 `docs/` 目录作为 vault 打开，笔记格式是兼容的。
