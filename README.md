# 输入输出流重定向：freopen()

C/C++ 文件重定向（STEM86）

Word 文档：[输入输出流重定向freopen.docx](./输入输出流重定向freopen.docx)

## 函数声明

```c
FILE * freopen(const char * filename, const char * mode, FILE * stream);
```

## 参数说明

| 参数 | 含义 |
|---|---|
| `filename` | 需要重定向到的文件名或文件路径 |
| `mode` | 代表文件访问权限的字符串：`r` 读文件，`w` 写文件 |
| `stream` | 需要被重定向的文件流：`stdin` 标准输入流，默认为键盘；`stdout` 标准输出流，默认为屏幕 |

## 要点

- `freopen()` 用于将文件流重定向到指定的文件。
- `filename` 指定需要重定向到的文件名或文件路径。
- `mode` 指定文件访问权限：`r` 表示读文件，`w` 表示写文件。
- `stream` 指定需要被重定向的文件流。
- `stdin` 是标准输入流，默认为键盘；`stdout` 是标准输出流，默认为屏幕。