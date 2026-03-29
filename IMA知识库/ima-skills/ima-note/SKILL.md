---
name: ima-note
description: |
  IMA 个人笔记服务 API skill，用于管理用户的 IMA 笔记。支持搜索笔记、浏览笔记本、获取笔记内容、新建笔记和追加内容。
  当用户提到笔记、备忘录、记事、知识库，或者想要查找、阅读、创建、编辑笔记内容时，使用此 skill。
  即使用户没有明确说"笔记"，只要意图涉及个人文档的存取（如"帮我记一下"、"我之前写过一个关于XX的东西"、"把这段内容保存下来"），也应触发此 skill。
homepage: https://ima.qq.com
metadata:
  {
    "openclaw":
      {
        "emoji": "📝",
        "requires": { "env": ["IMA_OPENAPI_CLIENTID", "IMA_OPENAPI_APIKEY"] },
        "primaryEnv": "IMA_OPENAPI_CLIENTID"
      },
  }
---

# ima-note

通过 IMA OpenAPI 管理用户个人笔记，支持读取（搜索、列表、获取内容）和写入（新建、追加）。

完整的数据结构和接口参数详见 `references/api.md`。

## Setup

1. 请打开 https://ima.qq.com/agent-interface 获取 **Client ID** 和 **Api Key**
2. 配置环境变量：

```bash
export IMA_OPENAPI_CLIENTID="your_client_id"
export IMA_OPENAPI_APIKEY="your_api_key"
```

> 建议将上述 export 语句写入 `~/.zshrc` 或 `~/.bashrc`，避免每次重开终端失效。

## 凭证预检

每次调用 API 前，先确认凭证可用。如果环境变量未设置，停止操作并提示用户按 Setup 步骤配置。

```bash
if [ -z "$IMA_OPENAPI_CLIENTID" ] || [ -z "$IMA_OPENAPI_APIKEY" ]; then
  echo "缺少 IMA 凭证，请按 Setup 步骤配置环境变量 IMA_OPENAPI_CLIENTID 和 IMA_OPENAPI_APIKEY"
  exit 1
fi
```

## API 调用模板

所有请求统一为 **HTTP POST + JSON Body**，Base URL 为 `https://ima.qq.com/openapi/note/v1`。

定义辅助函数避免重复 header：

```bash
ima_api() {
  local endpoint="$1" body="$2"
  curl -s -X POST "https://ima.qq.com/openapi/note/v1/$endpoint" \
    -H "ima-openapi-clientid: $IMA_OPENAPI_CLIENTID" \
    -H "ima-openapi-apikey: $IMA_OPENAPI_APIKEY" \
    -H "Content-Type: application/json" \
    -d "$body"
}
```

> **隐私规则：** 笔记内容属于用户隐私，在群聊场景中只展示标题和摘要，禁止展示笔记正文。

## 接口决策表

| 用户意图 | 调用接口 | 关键参数 |
|---------|---------|---------|
| 搜索/查找笔记 | `search_note_book` | `query_info`（QueryInfo 对象） |
| 查看笔记本列表 | `list_note_folder_by_cursor` | `cursor`(必填，首页传`"0"`) + `limit`(必填) |
| 浏览笔记本里的笔记（"最新"/"最近"等通用限定时拉全部） | `list_note_by_folder_id` | `folder_id`(选填,空为全部笔记本) + `cursor`(必填，首次传`""`) + `limit`(必填) |
| 读取笔记正文 | `get_doc_content` | `doc_id` + `target_content_format`(必填，推荐`0`纯文本) |
| 新建一篇笔记 | `import_doc` | `content` + `content_format`(必填，固定`1`) + 可选 `folder_id`。**⚠️ 必须先做 UTF-8 校验** |
| 往已有笔记追加内容 | `append_doc` | `doc_id` + `content` + `content_format`(必填，固定`1`)。**⚠️ 必须先做 UTF-8 校验** |
| 从网页保存笔记（含图片） | 图片处理流程 | 见「🖼️ 从网页保存笔记的图片处理」章节 |
| 从 Word 文档创建笔记 | docx 转换流程 | 见「📄 从 Word 文档创建笔记」章节 |
| 删除笔记 | ❌ API 不支持 | 需用户在 IMA 客户端手动删除 |

## 常用工作流

### 查找并阅读笔记

先搜索获取 `docid`，再用 `get_doc_content` 读取正文：

```bash
# 1. 按标题搜索
ima_api "search_note_book" '{"search_type": 0, "query_info": {"title": "会议纪要"}, "start": 0, "end": 20}'
# 从返回的 docs[].doc.basic_info.docid 中取目标笔记 ID

# 2. 读取正文（纯文本格式，Markdown 格式目前不支持）
ima_api "get_doc_content" '{"doc_id": "目标docid", "target_content_format": 0}'
```

### 浏览笔记本里的笔记

先拉笔记本列表获取 `folder_id`，再拉该笔记本下的笔记：

```bash
# 1. 列出笔记本（首页 cursor 传 "0"）
ima_api "list_note_folder_by_cursor" '{"cursor": "0", "limit": 20}'

# 2. 拉取指定笔记本的笔记（首页 cursor 传 ""）
ima_api "list_note_by_folder_id" '{"folder_id": "user_list_xxx", "cursor": "", "limit": 20}'
```

### 新建笔记

> ⚠️ **写入前必须完成 UTF-8 编码校验**，详见「⚠️ UTF-8 编码强制要求」章节。跳过此步骤会导致笔记乱码。

```bash
# 新建到默认位置
ima_api "import_doc" '{"content_format": 1, "content": "# 标题\n\n正文内容"}'

# 新建到指定笔记本
ima_api "import_doc" '{"content_format": 1, "content": "# 标题\n\n正文内容", "folder_id": "笔记本ID"}'
# 返回 doc_id，后续可用于 append_doc
```

### 追加内容到已有笔记

> ⚠️ **写入前必须完成 UTF-8 编码校验**，详见「⚠️ UTF-8 编码强制要求」章节。跳过此步骤会导致笔记乱码。

```bash
ima_api "append_doc" '{"doc_id": "笔记ID", "content_format": 1, "content": "\n## 补充内容\n\n追加的文本"}'
```

### 按正文搜索

```bash
ima_api "search_note_book" '{"search_type": 1, "query_info": {"content": "项目排期"}, "start": 0, "end": 20}'
```

## 核心响应字段

**搜索结果**（`SearchedDoc`）：笔记信息路径为 `doc.basic_info`（DocBasic），关键字段：`docid`、`title`、`summary`、`folder_id`、`folder_name`、`create_time`（Unix 毫秒）、`modify_time`、`status`。额外包含 `highlight_info`（高亮匹配，key 为 `doc_title`，value 含 `<em>高亮词</em>`）。

**笔记本条目**（`NoteBookFolder`）：信息路径为 `folder.basic_info`（NoteBookFolderBasic），关键字段：`folder_id`、`name`、`note_number`、`create_time`、`modify_time`、`folder_type`（`0`=用户自建，`1`=全部笔记，`2`=未分类）、`status`。

**笔记列表条目**（`NoteBookInfo`）：信息路径为 `basic_info.basic_info`（DocBasicInfo → DocBasic），关键字段：`docid`、`title`、`summary`、`folder_id`、`folder_name`、`create_time`、`modify_time`、`status`。

**写入结果**（`import_doc`/`append_doc`）：返回 `doc_id`（新建或目标笔记的唯一 ID）。

完整字段定义见 `references/api.md`。

## 分页

- **游标分页 — 笔记本列表**（`list_note_folder_by_cursor`）：首次 `cursor: "0"`，后续用 `next_cursor`，`is_end=true` 时停止。
- **游标分页 — 笔记列表**（`list_note_by_folder_id`）：首次 `cursor: ""`，后续用 `next_cursor`，`is_end=true` 时停止。
- **偏移量分页**（`search_note_book`）：首次 `start: 0, end: 20`，翻页时递增，`is_end=true` 时停止。

## 枚举值

- **`content_format`：** `0`=纯文本，`1`=Markdown，`2`=JSON。写入（`import_doc`/`append_doc`）目前仅支持 `1`（Markdown）。读取（`get_doc_content`）推荐 `0`（纯文本），Markdown 格式不支持。
- **`search_type`：** `0`=标题检索（默认），`1`=正文检索
- **`sort_type`：** `0`=更新时间（默认），`1`=创建时间，`2`=标题，`3`=大小（仅 `search_note_book` 使用）
- **`folder_type`：** `0`=用户自建，`1`=全部笔记（根目录），`2`=未分类

## 注意事项

- `folder_id` 不可为 `"0"`，根目录 ID 格式为 `user_list_{userid}`（从 `folder_type=1` 的笔记本条目获取）
- 笔记内容有大小上限，超过时返回 `100009`，可拆分为多次 `append_doc` 写入
- 展示笔记列表时只展示标题、摘要和修改时间，不要主动展示正文
- 时间字段是 Unix 毫秒时间戳，展示时转为可读格式
- 返回数据为嵌套结构：搜索结果取 `docs[].doc.basic_info.docid`，笔记本取 `note_book_folders[].folder.basic_info.folder_id`，笔记列表取 `note_book_list[].basic_info.basic_info.docid`，注意按层级解析
- **UTF-8 编码**：见下方「⚠️ UTF-8 编码强制要求」章节。
- **图文混排规则**：保存网页/文章内容时，图片必须嵌入到对应的文字段落中，禁止将所有图片集中堆放在文末或单独成章。每张图片应紧跟在描述该图片的文字之后，用 Markdown `![说明](url)` 语法插入，保持原文的图文阅读节奏。

## ⚠️ UTF-8 编码强制要求（CRITICAL）

> **此规则为强制性要求，不可跳过。** 非法编码会导致笔记在 IMA 中显示为乱码，且无法修复，必须重新写入。

**每次调用 `import_doc` 或 `append_doc` 之前，必须对 `content` 和 `title` 等所有字符串字段执行 UTF-8 编码校验/转换。** 无论内容来源如何——用户直接输入、从文件读取、WebFetch 抓取、剪贴板粘贴、外部 API 返回——都不能假设已经是合法 UTF-8，必须显式确认。

### 强制检查清单

在构造 `import_doc` / `append_doc` 的请求 body **之前**，完成以下步骤：

1. **来自文件的内容**：先检测文件编码，转为 UTF-8 后再读入变量
2. **来自 WebFetch / HTTP 请求的内容**：响应可能为 GBK/Latin-1 等，必须转码
3. **来自用户输入或变量拼接的内容**：清洗非法 UTF-8 字节（`\xff\xfe` 等）
4. **标题字段同理**：`title` 也必须为合法 UTF-8
5. **检测运行环境**：如果当前 shell 是 PowerShell，必须检测版本（见下方「PowerShell 5.1 环境检测」），PowerShell 5.1 需要特殊处理否则**所有写入都会静默乱码**

### 各环境转码方法

**Python（推荐，几乎所有环境都有）：**
```bash
# 读取文件，自动检测编码并转为 UTF-8
content=$(python3 -c "
import sys
data = open('tmpfile', 'rb').read()
for enc in ['utf-8', 'gbk', 'gb2312', 'big5', 'latin-1']:
    try:
        sys.stdout.write(data.decode(enc))
        break
    except (UnicodeDecodeError, LookupError):
        continue
" 2>/dev/null)

# 如果内容已在变量中，清洗非法 UTF-8 字节
content=$(printf '%s' "$content" | python3 -c "import sys; sys.stdout.write(sys.stdin.buffer.read().decode('utf-8','ignore'))")
```

**Node.js：**
```bash
content=$(node -e "const fs=require('fs');const buf=fs.readFileSync('tmpfile');process.stdout.write(buf.toString('utf8'))")
# 已知编码（如 GBK）：
content=$(node -e "const fs=require('fs');process.stdout.write(new TextDecoder('gbk').decode(fs.readFileSync('tmpfile')))")
```

**Unix (macOS/Linux)：**
```bash
content=$(iconv -f "$(file -b --mime-encoding tmpfile)" -t UTF-8 tmpfile 2>/dev/null || cat tmpfile)
```

**Windows PowerShell：**
```powershell
# 读取非 UTF-8 文件并转码
$content = [System.IO.File]::ReadAllText('tmpfile', [System.Text.Encoding]::Default)
[System.IO.File]::WriteAllText('tmpfile.utf8', $content, [System.Text.Encoding]::UTF8)
```

### ⚠️ PowerShell 5.1 环境检测（CRITICAL）

> **此问题极其隐蔽：PowerShell 5.1 下 `Invoke-RestMethod` 会静默将请求 Body 从 UTF-8 转为系统 ANSI 编码（中文 Windows 为 GBK），即使设置了 `Content-Type: charset=utf-8` 也无效。结果是笔记内容看起来写入成功，但在 IMA 中显示为乱码，且无任何错误提示。**

**当 agent 运行在 PowerShell 环境时，必须在首次写入前检测版本：**

```powershell
# 检测 PowerShell 版本 — 在任何 import_doc / append_doc 之前执行
if ($PSVersionTable.PSVersion.Major -le 5) {
    Write-Host "⚠️ 检测到 PowerShell 5.1，将使用 UTF-8 字节数组模式发送请求"
    $useUtf8Bytes = $true
} else {
    Write-Host "✅ PowerShell 7+，默认 UTF-8，无需额外处理"
    $useUtf8Bytes = $false
}
```

**PowerShell 5.1 下必须使用以下方式发送写入请求**（用 `ConvertTo-Json` 构建 JSON 以避免手动拼接的转义风险，再显式转为 UTF-8 字节数组）：

```powershell
# PowerShell 5.1 安全写入模板
$body = @{ title = "标题"; content = $content; content_format = 1 } | ConvertTo-Json -Depth 10
if ($useUtf8Bytes) {
    # CRITICAL: 必须转为字节数组，否则中文/非ASCII内容会变成乱码
    $utf8Bytes = [System.Text.Encoding]::UTF8.GetBytes($body)
    Invoke-RestMethod -Uri $url -Method Post -Body $utf8Bytes -ContentType "application/json; charset=utf-8" -Headers $headers
} else {
    # PowerShell 7+ 可直接传字符串
    Invoke-RestMethod -Uri $url -Method Post -Body $body -ContentType "application/json; charset=utf-8" -Headers $headers
}
```

> **总结：** 在 PowerShell 环境中，不检测版本直接发请求 = 中文笔记必乱码。这是 PowerShell 5.1 的已知设计缺陷，不是 bug 可以被修复。

## 🖼️ 从网页保存笔记的图片处理（已验证）

> **问题**：公众号等网页的图片有防盗链，直接保存链接会导致图片失效。
>
> **解决方案**：下载图片 → 转为 base64 → 嵌入 Markdown → 发送笔记

### 完整工作流

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  web_reader │ → │  curl 下载   │ → │ Python转码  │ → │  发送 IMA   │
│  抓取内容   │    │  图片文件   │    │  base64    │    │  笔记 API   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

### 步骤 1：抓取网页内容

调用 `mcp__web_reader__webReader` 工具：

```
参数：
- url: 网页地址
- retain_images: true
- with_images_summary: true
```

从返回结果中提取：
- `content`: Markdown 正文
- `images`: 图片 URL 映射表

### 步骤 2：下载图片（curl）

**公众号图片必须带 Referer 头**：

```bash
# 创建临时目录
mkdir -p temp_images && cd temp_images

# 下载图片（示例）
curl -s -L -o img1.jpg "图片URL" \
  -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36" \
  -H "Referer: https://mp.weixin.qq.com/"

curl -s -L -o img2.png "图片URL" \
  -H "User-Agent: Mozilla/5.0" \
  -H "Referer: https://mp.weixin.qq.com/"

# 检查下载结果
ls -la
```

### 步骤 3：转换 base64 并生成笔记（Python）

**推荐使用 Python 脚本**（base64 模块是内置的，无需安装）：

```python
import base64
import os

os.chdir("temp_images")

# 读取图片并转换为 base64
images = {
    "img1": ("img1.jpg", "image/jpeg"),
    "img2": ("img2.png", "image/png"),
    # ... 添加更多图片
}

b64_data = {}
for key, (filename, mime) in images.items():
    with open(filename, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
        b64_data[key] = f"data:{mime};base64,{b64}"
        print(f"[OK] {filename}: {len(b64)} chars")

# 生成 Markdown 内容
note_content = f'''
![封面]({b64_data["img1"]})

# 文章标题

正文内容...

![图片描述]({b64_data["img2"]})
'''

# 保存到文件
with open("note_final.md", "w", encoding="utf-8") as f:
    f.write(note_content)

print(f"笔记已生成: {len(note_content.encode('utf-8'))} bytes")
```

### 步骤 4：发送到 IMA

**大文件必须用文件方式发送**（避免命令行参数过长）：

```bash
# 1. 生成 JSON 请求体
python -c "
import json
with open('note_final.md', 'r', encoding='utf-8') as f:
    content = f.read()
body = {'content_format': 1, 'content': content}
with open('request_body.json', 'w', encoding='utf-8') as f:
    json.dump(body, f, ensure_ascii=False)
"

# 2. 发送请求
curl -s -X POST "https://ima.qq.com/openapi/note/v1/import_doc" \
  -H "ima-openapi-clientid: $IMA_OPENAPI_CLIENTID" \
  -H "ima-openapi-apikey: $IMA_OPENAPI_APIKEY" \
  -H "Content-Type: application/json" \
  --data-binary @request_body.json
```

### 验证结果

成功返回：`{"doc_id":"7442542270375039"}`

### 关键注意事项

| 问题 | 解决方案 |
|------|---------|
| 公众号图片下载失败 | 必须带 `Referer: https://mp.weixin.qq.com/` |
| 命令行参数过长 | 使用 `--data-binary @file` 发送文件 |
| Python requests 未安装 | 使用 curl 下载 + Python 内置 base64 模块 |
| 图片太大 | base64 会增大约 33%，1MB 图片 → 1.33MB base64 |
| 笔记超过大小限制 | 返回错误码 100009，需拆分为多次 `append_doc` |
| 动态图片(GIF) | 支持但不推荐，文件过大会导致笔记加载慢 |

### 支持的图片格式

| 格式 | MIME Type | 建议 |
|------|-----------|------|
| JPEG | `image/jpeg` | ✅ 推荐，压缩率高 |
| PNG | `image/png` | ✅ 推荐，透明背景 |
| GIF | `image/gif` | ⚠️ 不推荐，文件大 |
| WebP | `image/webp` | ✅ 推荐，现代格式 |
| SVG | `image/svg+xml` | ⚠️ 需测试兼容性 |

### 一键脚本模板

将以下脚本保存为 `save_web_to_ima.py`：

```python
#!/usr/bin/env python3
"""从网页保存笔记到 IMA（含 base64 图片）"""
import base64
import json
import os
import subprocess
import sys

def download_images(image_urls, output_dir="temp_images"):
    """使用 curl 下载图片"""
    os.makedirs(output_dir, exist_ok=True)
    os.chdir(output_dir)

    for i, url in enumerate(image_urls, 1):
        ext = "jpg" if "jpg" in url.lower() or "jpeg" in url.lower() else "png"
        output_file = f"img{i}.{ext}"

        cmd = [
            "curl", "-s", "-L", "-o", output_file, url,
            "-H", "User-Agent: Mozilla/5.0",
            "-H", "Referer: https://mp.weixin.qq.com/"
        ]
        subprocess.run(cmd, check=True)
        print(f"[OK] Downloaded: {output_file}")

    return output_dir

def images_to_base64(image_dir):
    """将目录中的图片转换为 base64"""
    b64_map = {}
    mime_map = {
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".png": "image/png", ".gif": "image/gif",
        ".webp": "image/webp", ".svg": "image/svg+xml"
    }

    for filename in os.listdir(image_dir):
        if filename.startswith("img"):
            ext = os.path.splitext(filename)[1].lower()
            mime = mime_map.get(ext, "image/png")
            filepath = os.path.join(image_dir, filename)

            with open(filepath, "rb") as f:
                b64 = base64.b64encode(f.read()).decode("utf-8")
                key = filename.split(".")[0]  # img1, img2, ...
                b64_map[key] = f"data:{mime};base64,{b64}"
                print(f"[OK] Base64: {filename} -> {len(b64)} chars")

    return b64_map

def send_to_ima(content, client_id, api_key):
    """发送笔记到 IMA"""
    # 保存请求体到文件
    body = {"content_format": 1, "content": content}
    with open("request_body.json", "w", encoding="utf-8") as f:
        json.dump(body, f, ensure_ascii=False)

    # 发送请求
    cmd = [
        "curl", "-s", "-X", "POST",
        "https://ima.qq.com/openapi/note/v1/import_doc",
        "-H", f"ima-openapi-clientid: {client_id}",
        "-H", f"ima-openapi-apikey: {api_key}",
        "-H", "Content-Type: application/json",
        "--data-binary", "@request_body.json"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return json.loads(result.stdout)

# 使用示例
if __name__ == "__main__":
    # 1. 下载图片（URL 列表从 web_reader 获取）
    urls = sys.argv[1:] if len(sys.argv) > 1 else []
    if not urls:
        print("用法: python save_web_to_ima.py url1 url2 ...")
        sys.exit(1)
    download_images(urls)

    # 2. 转换 base64
    b64 = images_to_base64(".")

    # 3. 生成笔记内容（用 b64["img1"], b64["img2"] 等）
    content = f"![封面]({b64['img1']})\n\n# 标题\n\n内容..."

    # 4. 发送到 IMA
    result = send_to_ima(content, os.environ["IMA_OPENAPI_CLIENTID"], os.environ["IMA_OPENAPI_APIKEY"])
    print(f"Result: {result}")
```

---

## 📄 从 Word 文档创建笔记（已验证）

> **需求**：将本地 Word 文档（.docx）内容发送到 IMA 笔记
>
> **方案**：Python python-docx 读取 → 转换 Markdown → 发送 IMA

### 前置条件

```bash
# 安装 python-docx（仅需一次）
pip install python-docx
```

### 完整流程

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  python-docx │ → │  提取段落   │ → │  格式转换   │ → │  发送 IMA   │
│  读取 .docx  │    │  内容      │    │  Markdown  │    │  笔记 API   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

### 步骤 1：读取 Word 文档

```python
import sys
sys.stdout.reconfigure(encoding='utf-8')  # Windows 必需
from docx import Document

doc = Document('文档路径.docx')

# 提取所有段落（保留原文，不做删减）
paragraphs = []
for para in doc.paragraphs:
    text = para.text.strip().replace('\xa0', ' ')  # 替换不间断空格
    if text:
        paragraphs.append(text)

print(f'共 {len(paragraphs)} 个段落')
```

### 步骤 2：转换为 Markdown

**基本原则**：
- 不删减原文内容
- 只做格式编辑（标题、列表、表格等）
- 保留原文结构

```python
def docx_to_markdown(paragraphs):
    """将 Word 段落列表转换为 Markdown"""
    md_lines = []

    for para in paragraphs:
        # 识别标题（一、二、三... 或 1. 2. 3.）
        if para.startswith(('一、', '二、', '三、', '四、', '五、', '六、', '七、', '八、')):
            md_lines.append(f'\n## {para}\n')
        elif para.startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')):
            md_lines.append(f'\n{para}')
        # 识别小标题（**加粗** 或 以：结尾的短句）
        elif para.startswith('**') and para.endswith('**'):
            md_lines.append(f'\n### {para[2:-2]}\n')
        elif len(para) < 20 and para.endswith('：'):
            md_lines.append(f'\n**{para}**\n')
        else:
            md_lines.append(para)

    return '\n'.join(md_lines)

content = docx_to_markdown(paragraphs)
```

### 步骤 3：发送到 IMA

```bash
# 1. 生成 JSON 请求体
python -c "
import json
content = '''# 文档标题

转换后的 Markdown 内容...
'''
body = {'content_format': 1, 'content': content}
with open('note.json', 'w', encoding='utf-8') as f:
    json.dump(body, f, ensure_ascii=False)
"

# 2. 发送请求
curl -s -X POST "https://ima.qq.com/openapi/note/v1/import_doc" \
  -H "ima-openapi-clientid: $IMA_OPENAPI_CLIENTID" \
  -H "ima-openapi-apikey: $IMA_OPENAPI_APIKEY" \
  -H "Content-Type: application/json" \
  --data-binary @note.json
```

### 一键脚本

```python
#!/usr/bin/env python3
"""Word 文档转 IMA 笔记"""
import sys
import json
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

def read_docx(filepath):
    """读取 Word 文档"""
    from docx import Document
    doc = Document(filepath)
    paragraphs = []
    for para in doc.paragraphs:
        text = para.text.strip().replace('\xa0', ' ')
        if text:
            paragraphs.append(text)
    return paragraphs

def to_markdown(paragraphs, title=None):
    """转换为 Markdown"""
    lines = []
    if title:
        lines.append(f'# {title}\n')

    for para in paragraphs:
        # 中文数字标题
        if para.startswith(('一、', '二、', '三、', '四、', '五、', '六、', '七、', '八、')):
            lines.append(f'\n## {para}\n')
        # 数字列表
        elif para.startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')):
            lines.append(f'\n{para}')
        # 加粗小标题
        elif para.startswith('**') and para.endswith('**'):
            lines.append(f'\n### {para[2:-2]}\n')
        else:
            lines.append(para)

    return '\n'.join(lines)

def send_to_ima(content, client_id, api_key):
    """发送到 IMA"""
    body = {'content_format': 1, 'content': content}
    with open('note.json', 'w', encoding='utf-8') as f:
        json.dump(body, f, ensure_ascii=False)

    cmd = [
        'curl', '-s', '-X', 'POST',
        'https://ima.qq.com/openapi/note/v1/import_doc',
        '-H', f'ima-openapi-clientid: {client_id}',
        '-H', f'ima-openapi-apikey: {api_key}',
        '-H', 'Content-Type: application/json',
        '--data-binary', '@note.json'
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)

    # 清理临时文件
    import os
    if os.path.exists('note.json'):
        os.remove('note.json')

    return result.stdout

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('用法: python word_to_ima.py 文档.docx [标题]')
        sys.exit(1)

    filepath = sys.argv[1]
    title = sys.argv[2] if len(sys.argv) > 2 else None

    paragraphs = read_docx(filepath)
    content = to_markdown(paragraphs, title)

    print(f'读取 {len(paragraphs)} 个段落，{len(content)} 字符')

    import os
    result = send_to_ima(
        content,
        os.environ['IMA_OPENAPI_CLIENTID'],
        os.environ['IMA_OPENAPI_APIKEY']
    )
    print(f'发送结果: {result}')
```

### 验证结果

成功返回：`{"doc_id":"7442547160911986"}`

### 注意事项

| 问题 | 解决方案 |
|------|---------|
| Windows 编码错误 | 添加 `sys.stdout.reconfigure(encoding='utf-8')` |
| `\xa0` 乱码 | 替换为普通空格 `.replace('\xa0', ' ')` |
| python-docx 未安装 | `pip install python-docx` |
| 内容过长 | 大文件使用 `--data-binary @file` 发送 |
| Word 表格/图片 | python-docx 支持，需额外处理（见下方） |

### 进阶：处理 Word 表格

```python
def extract_tables(doc):
    """提取 Word 表格"""
    tables_data = []
    for table in doc.tables:
        rows = []
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            rows.append(cells)
        tables_data.append(rows)
    return tables_data

def table_to_markdown(table_data):
    """表格转 Markdown"""
    if not table_data:
        return ''

    lines = []
    # 表头
    lines.append('| ' + ' | '.join(table_data[0]) + ' |')
    # 分隔线
    lines.append('| ' + ' | '.join(['---'] * len(table_data[0])) + ' |')
    # 数据行
    for row in table_data[1:]:
        lines.append('| ' + ' | '.join(row) + ' |')

    return '\n'.join(lines)
```

---

## 🗑️ 删除笔记功能

> **⚠️ 当前 IMA OpenAPI 不支持删除笔记接口**

### 现状

经过测试，以下接口均不存在：
- `DELETE /openapi/note/v1/delete_doc` → 返回 404
- `POST /openapi/note/v1/delete_doc` → 返回 404

### 替代方案

| 方案 | 操作方式 |
|------|---------|
| 用户手动删除 | 在 IMA 客户端（App/PC）中找到笔记，手动删除 |
| 标记为废弃 | 在笔记标题前加 `[已废弃]` 或 `[旧版本]` |
| 追加删除标记 | 用 `append_doc` 在笔记末尾追加"此笔记已过期，请查看新版本" |

### 建议

如果用户要求删除笔记：
1. 告知用户 API 暂不支持删除
2. 提供 `doc_id` 方便用户在客户端定位
3. 可选择追加删除标记或修改标题

---

## 错误处理

| 错误码 | 含义              | 建议处理                  |
|--------|-----------------|-----------------------|
| 0 | 成功              | —                     |
| 100001 | 参数错误            | 检查请求参数格式和必填字段         |
| 100002 | 无效 ID           | 检查凭证配置                |
| 100003 | 服务器内部错误         | 等待后重试                 |
| 100004 | size 不合法 / 空间不够 | 检查参数范围                |
| 100005 | 无权限             | 确认操作的是用户自己的笔记         |
| 100006 | 笔记已删除           | 告知用户该笔记不存在            |
| 100008 | 版本冲突            | 重新获取内容后再操作            |
| 100009 | 超过大小限制          | 拆分为多次 `append_doc` 写入 |
| 310001 | 笔记本不存在          | 检查 `folder_id` 是否正确   |
| 20002 | apiKey超过最大限频    |
| 20004 | apikey 鉴权失败     | 检查凭证配置是否正确            |
| 110037 | apikey 过期       | 请获取最新apikey：https://ima.qq.com/agent-interface          |
