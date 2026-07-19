# 故障排查

本文件用于排查安装、浏览器审查、方案编辑、审批回传、状态恢复和数据校验问题。任何故障都不得通过“自动批准”“跳过哈希校验”或“直接写入 approved”来绕过。

## 浏览器没有自动打开

### 现象

本地服务已经启动，但没有出现审查页面。

### 检查

查看终端或 `review/server.log` 中是否已经出现 `/api/health` 返回成功，以及是否输出了本地地址，例如：

```text
http://127.0.0.1:5050
```

### 处理

1. 复制日志中实际地址到浏览器打开。
2. 确认浏览器允许访问本机回环地址。
3. Windows 检查 `os.startfile()` 是否被系统策略阻止。
4. Linux 或 macOS 检查默认浏览器和桌面会话是否可用。
5. 在无图形界面的远程环境中使用端口转发，并在本地浏览器打开转发后的地址。

浏览器自动打开失败时，服务应继续运行，工作流保持 `WAITING_FOR_REVIEW_DECISION`，不得退回聊天审批或自动继续。

## 页面无法访问

### 可能原因

- Flask 服务没有成功启动
- 端口已被占用
- 服务进程已退出
- 页面地址使用了错误端口
- 防火墙或浏览器策略阻止本地连接

### 检查

```bash
python -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:5050/api/health').read().decode())"
```

若实际端口不是 5050，请替换为日志中的端口。

### 处理

确认服务应从 5050 开始自动寻找空闲端口。不要手动修改 `review_request.json` 中的请求信息来适配旧页面。

## 端口被占用

使用以下命令检查端口。

Windows PowerShell：

```powershell
Get-NetTCPConnection -LocalPort 5050 -ErrorAction SilentlyContinue
```

Linux：

```bash
ss -ltnp | grep ':5050'
```

macOS：

```bash
lsof -iTCP:5050 -sTCP:LISTEN
```

不要直接终止不属于当前项目的进程。审查服务应自动选择下一个空闲端口，并把真实端口写入锁文件和日志。

## 页面为空白或没有方案内容

检查：

- `review_request.json` 是否存在且为有效 JSON
- `content` 是否为空
- `stage`、`request_id` 和 `content_hash` 是否存在
- 浏览器开发者工具中 `/api/review-request` 是否返回 200
- 前端控制台是否有 JavaScript 错误

页面必须显示当前阶段、请求编号、待审查文件、生成时间、完整内容和 SHA-256。只显示按钮或占位文本时，该阶段不得视为可审批。

## 页面哈希与文件哈希不一致

常见原因是换行符、编码或内容在生成请求后发生变化。

项目统一使用 UTF-8 和规范化换行符计算哈希：

```python
normalized = content.replace("\r\n", "\n").replace("\r", "\n")
```

确认 `.gitattributes` 已生效，并且生成 `review_request.json` 后没有继续修改待审查内容。若内容发生变化，必须创建新的 `request_id` 和 `content_hash`，不能沿用旧请求。

## 提交后没有生成 review_decision.json

检查服务器日志和浏览器网络请求：

- `POST /api/review-decision` 是否发送
- HTTP 状态码和响应正文
- `request_id`、`stage`、`content_hash` 是否与请求完全一致
- `decision` 是否为 `approved`、`revision_required` 或 `rejected`
- 项目目录是否具有写权限

后端应使用临时文件和 `os.replace()` 原子写入。校验失败时不得生成有效决定文件。

## 工作流一直等待审批

先确认 `review_decision.json` 是否存在，再检查：

```text
request_id
stage
content_hash
status = confirmed
```

任何一项不匹配时，等待是正确行为。不要手动把旧文件改成当前请求。应从当前页面重新提交，或重新启动当前阶段审查流程生成新请求。

## 旧审批结果被误用

新阶段启动前必须归档或移除旧 `review_decision.json`。等待函数不能只判断文件存在，而要逐项匹配当前请求。

如发现旧结果解除阻塞，应停止使用该版本，并按照 `SECURITY.md` 私密报告，因为这属于审批边界缺陷。

## lock.json 无法释放

锁文件应记录 PID、端口、阶段和请求编号。处理前先确认对应进程是否仍在运行。

不要直接删除仍有活动服务的锁。只有确认进程已死亡或锁明显陈旧后，才允许由启动程序覆盖或清理。

## 浏览器页面关闭后工作流没有继续

关闭页面不等于提交决定。重新打开日志中的地址并完成审批。如果服务已经退出，应重新启动当前阶段，生成新的请求编号，不得把“页面关闭”解释为批准。

## revision_required 没有返回修改流程

检查 `review_decision.json` 中是否为：

```json
{
  "decision": "revision_required",
  "status": "confirmed"
}
```

同时检查工作流状态是否进入对应的修改状态，并保留用户意见。不得把退回修改处理成批准或终止。

## rejected 后仍继续执行

这是高风险状态机问题。应立即停止后续任务，保存日志、请求和决定文件，并提交 Bug。若能够绕过审批继续生成正式文件，请按照 `SECURITY.md` 私密报告。

## JSON 无法解析

确认文件使用 UTF-8，无注释、无尾随逗号，字符串中的反斜杠和换行已正确转义。不要用文本编辑器直接修改系统生成的审批文件。

方案 JSON 错误时，高级编辑器应显示具体行号、列号和原因，并保留最近一次有效表单数据。

## Schema 校验失败

错误提示应包含字段路径，例如：

```text
scientific_questions[1].dependencies 引用了不存在的问题 SQ03
```

常见问题包括：

- 必填字段缺失
- 数值被保存为字符串
- 依赖引用不存在
- 循环依赖
- 内部 ID 重复
- 受保护字段修改但没有 `manual_overrides`
- 状态值不在允许枚举中

## 表单与高级 JSON 内容不同步

不要继续提交审批。先保存当前有效版本，检查模式切换时是否完成：

- JSON 语法校验
- Schema 校验
- 未知字段保留
- 内部 ID 保留
- 数组顺序保留
- 依赖引用保留
- 数值和布尔类型保留

无效 JSON 不得覆盖当前有效表单数据。

## 安装依赖失败

确认 Python 版本：

```bash
python --version
```

需要 Python 3.10 或更高版本。重新创建虚拟环境并安装：

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

参与开发时再安装：

```bash
python -m pip install -r requirements-dev.txt
```

## CI 失败

依次检查：

```bash
ruff check .
python -m pytest
python -m mypy scripts
```

CI 还会校验 JSON、YAML、版本一致性和关键文件存在性。不要通过关闭测试或删除失败用例来修复功能问题。

## 仍无法解决

按照 `SUPPORT.md` 提交 Issue，并提供最小复现、版本、操作系统、Python 版本、浏览器、当前阶段、脱敏日志和相关状态文件。安全问题必须按 `SECURITY.md` 私密报告。