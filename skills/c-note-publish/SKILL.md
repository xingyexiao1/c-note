---
name: c-note-publish
description: Use when the user asks to 发布笔记 / 把笔记上传 GitHub / 制作笔记文档并归档到 c-note / 更新笔记 README / 把笔记放文件夹. Converts a slide, screenshot, or existing Markdown note into a Markdown + Word note under notes/<english>-<中文>/, updates README, then commits and pushes to the xingyexiao1/c-note repository.
---

# 发布笔记到 c-note

目标是一次完成：整理笔记 → Markdown/Word 文档 → notes 文件夹 → README 索引 → GitHub 提交推送。适用于用户说“发布笔记”“把这篇笔记传到 GitHub”“按之前的方式整理笔记”等场景。

## 仓库约定

- 仓库：`https://github.com/xingyexiao1/c-note.git`（公开，默认分支 `main`）。
- 本地克隆：`D:\deepseek工作区\c-note`；不存在时先 clone 到会话工作区下的 `c-note`，并以 `git remote get-url origin` 为准。
  - 克隆命令：`git clone https://github.com/xingyexiao1/c-note.git "D:\deepseek工作区\c-note"`
- 每篇笔记一个文件夹：`notes/<英文关键词>-<中文主题>/`。
  - Markdown：`<英文关键词>.md`（例：`freopen.md`）。
  - Word：`<中文主题><英文关键词>.docx`（例：`输入输出流重定向freopen.docx`）。
- `README.md` 是笔记索引，必须包含笔记目录表、目录结构树和说明。
- GitHub 认证使用 GCM 的 OAuth（`credential.helper=manager`）；**不要索要、读取或写入 PAT**。认证失效时运行 `git credential-manager github login --browser --force`，让用户完成浏览器授权。

## 流程

### 1. 整理 Markdown 笔记

- 素材是照片、截图或幻灯片时，先读取图片内容；遵循课堂笔记格式：标题、来源行、按主题分节、代码块、表格、要点。可以借用 `class-notes` 技能的写作规则，但文件要放进本仓库，不要写到桌面。
- 用户已有 Markdown 时沿用其结构，只做必要整理。
- 文件头部固定为：
  - `# 主题`
  - `> 课程或场景 ｜ 日期 ｜ [返回目录](../../README.md)`
- 只写素材中有依据的知识，不增加“延伸、自测、总结”等板块；代码块必须标注语言。

### 2. 建文件夹并生成 Word

- 新建或复用 `notes/<slug>/`；文件名按上面的约定，已有命名保持原样。
- 用本技能脚本把 Markdown 转成 Word，保证内容同源：
  - 找到带 `python-docx` 的 Python：当前会话有 `load_workspace_dependencies` 时用其返回的 `python`，否则尝试 `python`、`py -3`。
  - 运行：`python "C:\Users\33816\.dsh\skills\c-note-publish\scripts\make_note_docx.py" "<note.md>" "<note.docx>"`
  - 检查输出文件存在且非空，标题、代码块、表格、要点都齐全；Word 内容不能独立于 Markdown 编造。
  - 当前环境有 `office-docx` 技能时，可用它做进一步校验。
- 根目录不要保留同一篇笔记的旧 Word 文件，只在 `notes/.../` 下保留一份。

### 3. 更新 README

- 在“笔记目录”表格加入或更新一行：
  - `| 分类 | 笔记 | 格式 |`
  - `| C/C++ | 主题 | [Markdown](./notes/<slug>/<english>.md) · [Word](./notes/<slug>/<中文主题><英文关键词>.docx) |`
- 在“目录结构”代码块加入新文件夹及两个文件。
- 已存在的笔记只更新对应行和路径，不重复添加。
- 检查相对链接对应的文件存在；中文路径保持原样。

### 4. 提交并推送

- 进入仓库后检查：
  - `git status --short`
  - `git remote -v`
  - 只暂存本次相关文件：`git add -- <md> <docx> README.md`
  - `git diff --cached --check`
  - 不要提交无关改动；如有无关改动，保留或询问用户，不要顺带 commit。
- 使用中文提交信息，例如 `添加 freopen 笔记` 或 `更新笔记 README`。
- 如远程有新提交，先 `git pull --rebase origin main`，再推送。
- 推送 `main`：`git push origin main`。
- 认证失败时用 GCM OAuth 重新登录后重试；不要回退到账号密码或 PAT。
- 验证：
  - `git status -sb` 显示 `main...origin/main` 同步；
  - `git ls-remote origin refs/heads/main` 与本地 `git rev-parse HEAD` 一致；
  - 远程树中存在 `notes/<slug>/` 的两个文件及更新后的 README。

### 5. 回报

- 用 2–5 行说明：笔记路径、Word 路径、README 已更新、commit 哈希、远程地址。
- 不复述笔记全文；用户需要时再给链接。
