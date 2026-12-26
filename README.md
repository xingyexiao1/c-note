# 学习笔记仓库

这里用来存放我整理的学习笔记，以及发布笔记用的 Skill，内容会持续更新。

## 笔记目录

| 分类 | 笔记 | 格式 |
|---|---|---|
| C/C++ | 输入输出流重定向：`freopen()` | [Markdown](./notes/freopen-输入输出流重定向/freopen.md) · [Word](./notes/freopen-输入输出流重定向/输入输出流重定向freopen.docx) |
| C/C++ | 指针变量的初始化 | [Markdown](./notes/pointer-init-指针变量的初始化/pointer-init.md) · [Word](./notes/pointer-init-指针变量的初始化/指针变量的初始化pointer-init.docx) |

## 技能

| 技能 | 说明 |
|---|---|
| [c-note-publish](./skills/c-note-publish/SKILL.md) | 发布笔记流程；附带 [Markdown→Word 脚本](./skills/c-note-publish/scripts/make_note_docx.py) |

## 目录结构

```text
c-note/
├── README.md
├── notes/
│   ├── freopen-输入输出流重定向/
│   │   ├── freopen.md
│   │   └── 输入输出流重定向freopen.docx
│   └── pointer-init-指针变量的初始化/
│       ├── pointer-init.md
│       └── 指针变量的初始化pointer-init.docx
└── skills/
    └── c-note-publish/
        ├── SKILL.md
        └── scripts/
            └── make_note_docx.py
```

## 说明

- 每篇笔记在 `notes/` 下使用单独的文件夹，文件夹名称包含英文和中文（例如 `freopen-输入输出流重定向`）。
- Markdown 笔记可以直接在 GitHub 上在线阅读。
- Word 文档是同一份笔记的导出格式，方便下载和打印。
- 新增笔记时，在 `notes/` 下新建对应笔记文件夹，并更新本目录。
- 发布笔记的完整流程见 [c-note-publish Skill](./skills/c-note-publish/SKILL.md)。