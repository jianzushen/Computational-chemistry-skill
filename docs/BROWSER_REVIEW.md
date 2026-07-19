# 浏览器审查与回传机制

浏览器审查用于在关键阶段让用户核对当前方案、内容哈希、风险变化和下一步影响。它是阻塞式人工审批机制，不是普通预览页面。

## 核心数据流

```text
阶段脚本生成 review_request.json
                    ↓
启动本地 Flask 服务
                    ↓
/api/health 返回可用
                    ↓
系统打开当前阶段浏览器页面
                    ↓
用户核对内容并提交决定
                    ↓
服务器校验请求并原子写入 review_decision.json
                    ↓
阶段脚本轮询并校验决定文件
                    ↓
批准、退回修改或终止
```

浏览器不会直接向 AI 对话发送消息。恢复执行依赖阶段脚本仍在等待，或后续重新读取与当前请求匹配的决定文件。

## 目录与文件

每个项目使用统一审查目录：

```text
project/
└── review/
    ├── review_request.json
    ├── review_decision.json
    ├── session.json
    ├── lock.json
    ├── server.log
    └── history/
```

`review_request.json` 由阶段脚本生成。`review_decision.json` 只能由审查后端在用户提交后生成。旧请求和决定进入 `history/`，不得被新阶段复用。

## 审查请求

请求至少包含：

```json
{
  "schema_version": 1,
  "request_id": "唯一请求编号",
  "stage": "stage1",
  "title": "第一阶段研究方案审查",
  "content_file": "stage1_output.md",
  "content_hash": "sha256:...",
  "content": "完整待审查内容",
  "created_at": "ISO-8601 时间",
  "status": "pending"
}
```

请求编号必须在每次新审查时重新生成。内容发生任何变化时，必须重新计算哈希并创建新请求。

## 内容规范化与 SHA-256

为避免 Windows 与 Linux 换行差异导致同一文本产生不同哈希，计算前统一换行符：

```python
normalized = content.replace("\r\n", "\n").replace("\r", "\n")
content_hash = "sha256:" + hashlib.sha256(
    normalized.encode("utf-8")
).hexdigest()
```

页面显示的哈希、请求文件中的哈希和阶段脚本等待的哈希必须完全一致。

## 启动顺序

正确顺序为：

1. 生成新请求并归档旧决定。
2. 获取项目级锁。
3. 从默认端口开始寻找空闲端口。
4. 启动 Flask 后台服务。
5. 轮询 `/api/health`。
6. 健康检查成功后调用系统浏览器。
7. 阻塞等待匹配的决定文件。

不得在服务尚未可用时先打开浏览器。

Windows 优先使用 `os.startfile(url)`，其他系统使用 `webbrowser.open(url)`。自动打开失败时，必须输出真实地址并继续等待，不能自动回退到聊天审批。

## 页面必须显示的内容

审查页面至少显示：

- 当前阶段名称
- 请求编号
- 待审查文件名
- 请求生成时间
- 完整待审查内容
- 内容 SHA-256
- 当前版本与上一版本差异
- 主要科学问题与任务
- 工作量、证据链、结果范围和风险变化
- 用户意见输入框
- 批准、退回修改、拒绝三个操作

页面只显示按钮、空白区域或截断后的关键内容时，不得视为有效审查页面。

## 决策提交

浏览器提交：

```json
{
  "request_id": "当前请求编号",
  "stage": "stage1",
  "content_hash": "sha256:...",
  "decision": "approved",
  "comment": "用户意见"
}
```

`decision` 只允许：

- `approved`
- `revision_required`
- `rejected`

后端必须重新读取当前请求文件，不可信任浏览器单方面提交的哈希或阶段。

## 后端校验

后端写入决定前必须确认：

- 当前请求仍为 `pending`
- `request_id` 完全一致
- `stage` 完全一致
- `content_hash` 完全一致
- `decision` 属于允许枚举
- 意见字段类型和长度符合要求
- 当前请求没有已经确认的重复决定

任何校验失败都不得生成有效 `review_decision.json`。

## 决策文件

有效结果至少包含：

```json
{
  "schema_version": 1,
  "request_id": "当前请求编号",
  "stage": "stage1",
  "content_hash": "sha256:...",
  "decision": "approved",
  "comment": "用户意见",
  "status": "confirmed",
  "confirmed_at": "ISO-8601 时间"
}
```

写入采用临时文件加 `os.replace()`：

```python
def write_json_atomic(path: Path, data: dict) -> None:
    temp_path = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        temp_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)
```

这样等待进程不会读取到部分写入的 JSON。

## 阶段脚本等待规则

等待函数不能只检查文件是否存在。只有以下条件全部满足时才返回：

```text
request_id == 当前请求编号
stage == 当前阶段
content_hash == 当前内容哈希
status == confirmed
```

轮询过程中遇到 JSON 尚未写完、短暂读取失败或旧文件，应继续等待并记录日志。

## 三种决定

### approved

进入下一阶段。只有该结果允许继续生成后续候选或正式文件。

### revision_required

返回当前阶段修改，保存用户意见并生成新版本。修改后必须重新生成 `request_id` 和 `content_hash`，再次打开审查页面。

### rejected

终止当前工作流或进入明确的拒绝状态。不得继续生成输入文件、提交计算或形成证据结论。

## 独立浏览器窗口

每个阶段可以独立启动新的服务和浏览器页面。前一阶段完成后，应：

- 保存并归档请求和决定
- 停止当前 Flask 服务
- 释放端口
- 删除或更新锁文件
- 下一阶段重新生成请求并打开新页面

下一阶段不得依赖上一阶段的 JavaScript、localStorage、内存状态或仍在运行的旧服务。

## 锁与端口

`lock.json` 建议包含：

```json
{
  "pid": 12345,
  "port": 5050,
  "request_id": "...",
  "stage": "stage1",
  "created_at": "..."
}
```

启动时检查锁对应进程是否仍在运行。活动锁不得覆盖；确认进程已经死亡后可以清理陈旧锁。端口冲突时自动尝试下一个空闲端口。

## 超时和异常

以下情况均不能视为批准：

- 浏览器页面被关闭
- 浏览器自动打开失败
- 等待超时
- Flask 服务退出
- 决定文件无效
- 锁文件陈旧
- 页面连接建立但用户未提交

如果父进程存在执行时间限制，可以在限制前结束本次等待命令，但后台服务继续运行。后续恢复时先重新检查当前请求对应的决定文件，再决定是否继续等待。

## 验收要求

每个需要浏览器审批的阶段必须测试：

- 服务健康后才打开浏览器
- 页面显示完整内容和哈希
- 未提交时保持阻塞
- `approved` 正确进入下一阶段
- `revision_required` 正确回退
- `rejected` 正确终止
- 旧决定被拒绝
- 错误请求编号被拒绝
- 错误阶段被拒绝
- 错误哈希被拒绝
- 原子写入有效
- 服务停止、端口释放和锁清理有效

任一阶段失败时，不得宣布回传机制已经修复。修改公共审查组件后，应从第一阶段重新执行全部回归验收。