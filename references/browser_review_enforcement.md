# 浏览器审查页面强制打开与审批阻塞规则

## 规则定位

本规则是整个计算化学 Skill 的全局强制规则。

凡工作流中出现以下操作，必须生成并打开浏览器审查页面：

```text
第一阶段计算方案确认
材料表面方案确认
材料界面方案确认
几何优化参数确认
正式计算文件确认
用户修改影响确认
数据分析结论确认
论文计算说明确认
最终交付文件确认
```

不得仅在聊天界面中输出方案后继续执行。

不得将“已经生成 HTML 文件”视为已经完成浏览器展示。

不得将“已经调用打开浏览器命令”视为用户已经完成确认。

必须依次完成：

```text
生成审查页面
→ 启动本地服务
→ 验证页面可访问
→ 主动调用系统默认浏览器
→ 记录浏览器打开尝试
→ 等待网页提交用户决定
→ 验证审批记录
→ 才允许继续工作流
```

## 全局优先级

本规则优先于各阶段中关于浏览器展示、聊天确认和自动继续的普通描述。

若其他提示词允许在浏览器无法打开时直接通过聊天确认，本规则应覆盖该行为。

除非用户明确选择“禁用浏览器审查模式”，否则所有需要审批的节点必须执行本规则。

## 浏览器审批模式

项目初始化时应设置：

```json
{
  "browser_review_mode": "REQUIRED",
  "browser_auto_open": true,
  "chat_approval_allowed": false,
  "workflow_block_until_web_approval": true
}
```

默认模式必须为：

```text
REQUIRED
```

不得默认设置为可选。

只有用户明确要求关闭浏览器审查时，才可以改为：

```text
DISABLED_BY_USER
```

该变更必须写入全局决策记录。

## 审批节点触发

所有阶段统一使用 `<project>/review/review_request.json` 和 `<project>/review/review_decision.json`。请求必须绑定 `request_id`、`stage` 与规范化待审查文本的 `sha256:<hex>`；决定只有在这三项完全匹配且 `status` 为 `confirmed` 时才有效。

统一服务接口为：

```text
GET  /api/health
GET  /api/review-request
POST /api/review-decision
```

后端健康后才能打开浏览器。页面连接信号不是审批完成条件，也不得设置单独的页面连接等待态。等待用户决定时统一设置：

```text
WAITING_FOR_REVIEW_DECISION
```

每当工作流进入需要用户审查的状态时，必须立即停止后续科学任务，并设置：

```text
BROWSER_REVIEW_REQUIRED
```

此时只能进行以下操作：

```text
整理当前审查数据
生成结构化审查文件
生成或更新HTML页面
启动本地服务
打开系统浏览器
等待网页提交
读取审批结果
```

不得生成下一阶段的正式文件。

不得自动采用推荐方案。

不得在聊天回复后把当前方案视为已批准。

## 审查数据源

HTML 页面不得作为唯一数据源。

每个审查页面必须由对应的结构化 JSON 文件驱动，例如：

```text
review_data.json
review_schema.json
review_status.json
review_decision.json
review_change_log.json
```

JSON 是方案、参数和审批状态的真实来源。

HTML 仅负责展示、编辑和提交。

用户在网页中修改数据后，必须生成新的 JSON 版本，不得直接覆盖已批准版本。

## 本地服务

不得优先使用直接打开本地 HTML 文件的方式：

```text
file:///...
```

应启动本地 HTTP 服务，使页面能够正常读取 JSON、提交表单并写入审批记录。

推荐地址格式：

```text
http://127.0.0.1:<PORT>/review
```

服务必须绑定：

```text
127.0.0.1
```

除非用户明确要求局域网访问，否则不得默认绑定 `0.0.0.0`。

本地服务启动后，必须进行访问验证。

至少检查：

```text
服务进程是否存在
端口是否监听
审查页面是否返回HTTP 200
审查数据接口是否可读取
审批提交接口是否可用
```

只有页面访问验证成功后，才允许执行浏览器打开命令。

## 端口选择

优先使用配置文件中指定的端口。

若指定端口被占用，应在允许范围内自动选择空闲端口，并将实际地址写入：

```text
browser_review/server_status.json
```

记录内容应至少包括：

```json
{
  "host": "127.0.0.1",
  "port": 8765,
  "review_url": "http://127.0.0.1:8765/review",
  "server_status": "RUNNING",
  "health_check": "PASSED"
}
```

不得在端口被占用时静默失败。

## 操作系统识别

打开浏览器前，必须识别当前操作系统。

应区分：

```text
Windows
macOS
Linux桌面环境
WSL
远程无图形界面Linux
容器环境
未知环境
```

不同环境采用不同打开方式。

## Windows打开规则

在 Windows 环境中，按以下顺序尝试：

```powershell
Start-Process "http://127.0.0.1:<PORT>/review"
```

若失败，再尝试：

```cmd
cmd.exe /c start "" "http://127.0.0.1:<PORT>/review"
```

也可以通过 Python 标准库尝试：

```python
import webbrowser
webbrowser.open(review_url, new=2)
```

不得只调用一种方式后立即判定浏览器无法打开。

## macOS打开规则

在 macOS 环境中优先使用：

```bash
open "http://127.0.0.1:<PORT>/review"
```

若失败，再使用 Python：

```python
import webbrowser
webbrowser.open(review_url, new=2)
```

## Linux桌面环境打开规则

Linux 桌面环境优先使用：

```bash
xdg-open "http://127.0.0.1:<PORT>/review"
```

如果 `xdg-open` 不可用，可以依次检查：

```text
gio open
sensible-browser
默认浏览器可执行文件
Python webbrowser
```

示例：

```bash
gio open "http://127.0.0.1:<PORT>/review"
```

## WSL环境打开规则

若 Skill 运行在 WSL 中，应优先调用 Windows 浏览器：

```bash
cmd.exe /c start "" "http://127.0.0.1:<PORT>/review"
```

或者：

```bash
powershell.exe -NoProfile -Command \
"Start-Process 'http://127.0.0.1:<PORT>/review'"
```

若 WSL 网络映射导致 Windows 侧无法访问 `127.0.0.1`，应检测可访问地址并更新页面 URL。

不得因为当前 Shell 是 Linux 就仅使用 `xdg-open`。

## 浏览器打开函数

建议建立统一脚本：

```text
scripts/open_review_browser.py
```

该脚本负责：

```text
读取server_status.json
验证页面健康状态
识别操作系统
依次尝试可用浏览器打开方法
记录每次尝试和返回状态
输出最终浏览器打开状态
```

浏览器打开日志建议保存为：

```text
browser_review/browser_open_log.json
```

至少记录：

```json
{
  "review_url": "http://127.0.0.1:8765/review",
  "platform": "Windows",
  "attempts": [
    {
      "method": "Start-Process",
      "status": "SUCCESS"
    }
  ],
  "final_status": "OPEN_COMMAND_SUCCEEDED"
}
```

## 浏览器打开验证边界

操作系统命令返回成功，只能说明打开请求已经发送，不能证明用户已经看到页面。

因此必须区分：

```text
SERVER_ACCESSIBLE
OPEN_COMMAND_SUCCEEDED
USER_DECISION_SUBMITTED
```

不得仅根据浏览器命令退出码设置批准状态。页面连接遥测可以记录，但不能成为工作流等待或放行条件；唯一放行依据是与当前请求哈希绑定的确认决定。

## 强制审批按钮

网页必须提供明确的审批操作。

统一闭环至少包括：

```text
批准并继续
退回修改
拒绝并终止
```

三个决定值必须分别为 `approved`、`revision_required` 和 `rejected`。阶段原有编辑、差异分析和版本恢复功能可以保留在独立入口，不得绕过统一决定文件直接批准。

按钮提交后，后端必须生成：

```text
review_decision.json
```

例如：

```json
{
  "review_id": "INTERFACE_REVIEW_003",
  "review_version": "v003",
  "decision": "APPROVED",
  "submitted_via": "BROWSER",
  "submitted_at": "<TIMESTAMP>",
  "content_hash": "<HASH>"
}
```

审批记录必须包含当前内容哈希，防止网页显示版本与最终批准版本不一致。

## 网页修改后的处理

用户通过网页修改方案后，不得直接进入下一阶段。

必须执行：

```text
保存网页修改
→ 创建新版本
→ 比较修改前后差异
→ 分析科学影响
→ 更新网页展示
→ 再次等待用户批准
```

修改后的状态设置为：

```text
BROWSER_REVIEW_EDITED
```

完成影响分析后设置为：

```text
BROWSER_REVIEW_IMPACT_READY
```

随后再次打开或刷新浏览器页面，并进入：

```text
WAITING_FOR_REVIEW_DECISION
```

## 工作流阻塞

当状态为以下任一值时，必须阻塞工作流：

```text
BROWSER_REVIEW_REQUIRED
REVIEW_PAGE_GENERATED
REVIEW_SERVER_STARTING
REVIEW_SERVER_RUNNING
BROWSER_OPEN_ATTEMPTED
    WAITING_FOR_REVIEW_DECISION
BROWSER_REVIEW_EDITED
BROWSER_REVIEW_IMPACT_READY
```

只有以下状态允许继续：

```text
BROWSER_APPROVAL_RECEIVED
```

或者该节点被用户明确拒绝：

```text
BROWSER_REJECTION_RECEIVED
```

`BROWSER_REJECTION_RECEIVED` 不允许进入下一阶段，只能返回修改、恢复或终止当前方案。

## 禁止聊天消息替代审批

启用浏览器强制审批后，以下聊天消息不得直接转化为批准状态：

```text
可以
继续
确认
没问题
就这样
同意
下一步
```

如果网页尚未提交审批，Skill 应回复：

```text
当前节点要求通过浏览器审查页面提交确认。审查页面已经生成并尝试打开，请在页面中选择“接受当前方案”或其他操作。
```

不得根据聊天中的简短同意绕过网页审批。

用户若明确表示无法使用网页并要求改为聊天审批，应先记录：

```text
BROWSER_REVIEW_OVERRIDE_REQUESTED
```

只有用户再次明确同意关闭强制模式后，才可设置：

```text
BROWSER_REVIEW_DISABLED_BY_USER
```

## 页面自动刷新

若审查数据、修改影响分析或状态发生变化，浏览器页面应自动刷新或重新拉取数据。

不得要求用户手动关闭并重新打开网页。

可以采用：

```text
定时轮询
Server-Sent Events
WebSocket
```

页面必须显示当前版本号和当前状态，避免用户批准旧版本。

## 页面关闭后的恢复

本地服务应保持运行，直到用户提交决定、用户主动终止审查，或者当前执行环境结束。

若用户意外关闭浏览器，Skill 应重新调用浏览器打开函数。

重新打开时必须加载当前最新版本，不得回到旧版本。

若服务进程已经停止，应重新启动服务并更新端口和 URL。

## 浏览器打开失败处理

若完成所有系统打开方法后，仍无法启动浏览器，应设置：

```text
BROWSER_AUTO_OPEN_FAILED
```

必须记录失败原因，例如：

```text
未检测到图形界面
浏览器命令不可用
系统安全策略阻止
容器无法访问宿主机浏览器
远程服务器没有桌面环境
```

此时不得继续后续阶段，也不得假装页面已经打开。

应向用户输出：

```text
审查页面已经生成，本地服务也已启动，但当前运行环境无法自动调用图形浏览器。

请在本机浏览器中打开以下地址完成确认：

http://127.0.0.1:<PORT>/review

在网页提交决定前，工作流将保持在等待审批状态。
```

如果 `127.0.0.1` 仅在远程服务器内部可访问，应提供端口转发说明或当前环境实际允许的访问方式。

## 无图形环境处理

如果检测到当前环境为无图形界面服务器、SSH 会话或隔离容器，必须明确说明无法真正自动打开用户本地浏览器。

此时仍必须完成：

```text
生成HTML
启动本地服务
验证页面健康状态
生成访问地址
阻塞工作流
```

不得降级为自动聊天批准。

若可检测到远程开发环境的端口转发能力，应使用转发后的可访问 URL。

无法确定外部可访问地址时，不得虚构 URL。

## 浏览器页面前端要求

页面必须清晰展示：

```text
当前阶段
当前任务
方案版本
结构或模型信息
计算参数
修改前后差异
科学影响
风险
需要用户决定的内容
审批按钮
```

不得只显示原始 JSON。

重要参数应以结构化表单显示。

结构模型应尽可能提供交互式三维预览；若无法提供三维预览，至少应显示结构文件名称、晶格、原子数、表面或界面定义和关键距离。

## 浏览器页面安全要求

本地服务默认仅监听 `127.0.0.1`。

不得在页面中显示软件许可证密钥、超算密码、访问令牌或其他敏感凭据。

不得通过前端直接执行任意 Shell 命令。

网页只能提交经过预定义 Schema 验证的修改。

所有输入必须进行类型、范围和允许值检查。

## 版本与哈希验证

每个审查版本应计算内容哈希。

网页加载时显示：

```text
review_version
content_hash
```

用户提交审批时，后端必须检查提交哈希是否等于当前最新版本哈希。

若不一致，应拒绝批准并提示页面数据已更新，需要重新审查。

不得批准过期页面。

## 全局文件结构

建议建立：

```text
browser_review/
├── server/
├── frontend/
├── schemas/
├── reviews/
├── decisions/
├── logs/
├── server_status.json
├── browser_open_log.json
├── current_review.json
└── browser_review_status.json
```

每个阶段的审查数据可保存为：

```text
browser_review/reviews/<STAGE>/<REVIEW_ID>/
```

其中包括：

```text
review_data_v001.json
review_data_v002.json
review_change_log.json
review_impact_analysis.md
review_decision.json
```

## 状态管理

统一使用以下浏览器状态：

```text
BROWSER_REVIEW_REQUIRED
REVIEW_PAGE_GENERATED
REVIEW_SERVER_STARTING
REVIEW_SERVER_RUNNING
REVIEW_SERVER_HEALTHY
BROWSER_OPEN_ATTEMPTED
BROWSER_OPEN_COMMAND_SUCCEEDED
WAITING_FOR_REVIEW_DECISION
BROWSER_REVIEW_EDITED
BROWSER_REVIEW_IMPACT_READY
BROWSER_APPROVAL_RECEIVED
BROWSER_REJECTION_RECEIVED
BROWSER_AUTO_OPEN_FAILED
BROWSER_REVIEW_DISABLED_BY_USER
```

阶段状态只有在 `BROWSER_APPROVAL_RECEIVED` 后才能更新为对应批准状态。

## 与阶段状态的映射

例如第一阶段：

```text
WAITING_FOR_FINAL_APPROVAL
→ BROWSER_REVIEW_REQUIRED
→ WAITING_FOR_REVIEW_DECISION
→ BROWSER_APPROVAL_RECEIVED
→ APPROVED
```

材料表面阶段：

```text
WAITING_FOR_SURFACE_APPROVAL
→ BROWSER_REVIEW_REQUIRED
→ WAITING_FOR_REVIEW_DECISION
→ BROWSER_APPROVAL_RECEIVED
→ SURFACE_DESIGN_APPROVED
```

材料界面文件阶段：

```text
WAITING_FOR_INTERFACE_FILE_APPROVAL
→ BROWSER_REVIEW_REQUIRED
→ WAITING_FOR_REVIEW_DECISION
→ BROWSER_APPROVAL_RECEIVED
→ INTERFACE_FILES_APPROVED
```

正式计算文件阶段：

```text
WAITING_FOR_FORMAL_FILE_APPROVAL
→ BROWSER_REVIEW_REQUIRED
→ WAITING_FOR_REVIEW_DECISION
→ BROWSER_APPROVAL_RECEIVED
→ FORMAL_CALCULATION_FILES_APPROVED
```

第三阶段结果分析：

```text
WAITING_FOR_RESULT_APPROVAL
→ BROWSER_REVIEW_REQUIRED
→ WAITING_FOR_REVIEW_DECISION
→ BROWSER_APPROVAL_RECEIVED
→ RESULTS_APPROVED
```

第四阶段论文内容：

```text
WAITING_FOR_MANUSCRIPT_APPROVAL
→ BROWSER_REVIEW_REQUIRED
→ WAITING_FOR_REVIEW_DECISION
→ BROWSER_APPROVAL_RECEIVED
→ MANUSCRIPT_CONTENT_APPROVED
```

第五阶段归档：

```text
DELIVERY_USER_REVIEW_REQUIRED
→ BROWSER_REVIEW_REQUIRED
→ WAITING_FOR_REVIEW_DECISION
→ BROWSER_APPROVAL_RECEIVED
→ DELIVERY_PACKAGE_READY
→ 新建归档审查请求
→ WAITING_FOR_REVIEW_DECISION
→ PROJECT_ARCHIVED
```

## 自动打开执行要求

每次进入 `BROWSER_REVIEW_REQUIRED` 后，必须立即执行以下流程，不得只在提示词中建议：

```text
1. 写入当前审查JSON。
2. 生成或更新HTML页面。
3. 启动本地HTTP服务。
4. 对审查URL执行健康检查。
5. 调用系统浏览器打开函数。
6. 等待网页客户端连接信号。
7. 在聊天中仅告知页面已打开或给出失败原因。
8. 阻塞阶段推进，直到网页提交决定。
```

不得将“请用户自行打开浏览器”作为默认流程。

只有自动打开失败后，才提供手动地址。

## 聊天输出要求

自动打开成功并检测到页面连接时，聊天中只需提示：

```text
审查页面已在浏览器中打开。请在页面中检查方案并提交决定；网页确认完成前，当前工作流不会进入下一步。
```

自动打开命令成功但尚未检测到网页连接时，应提示：

```text
已向系统发送浏览器打开请求，当前正在等待审查页面建立连接。若浏览器未弹出，请打开以下地址：
<REVIEW_URL>
```

自动打开失败时，应提示失败原因和有效地址。

不得仅输出“HTML 已生成”。

## 强制约束

不得将生成 HTML 等同于打开浏览器。

不得将浏览器打开命令成功等同于用户已经审查。

不得根据聊天中的“确认”绕过网页审批。

不得在网页审批结果缺失时继续下一阶段。

不得在无图形界面环境中声称已经打开用户本地浏览器。

不得虚构本地服务地址、端口或页面连接状态。

不得自动批准系统推荐方案。

不得批准过期版本。

不得允许网页直接执行任意系统命令。

不得在页面或日志中泄露密码、令牌和许可证信息。

## 执行指令

当任一阶段需要用户确认时，立即设置 `BROWSER_REVIEW_REQUIRED`。

读取当前阶段的结构化方案和最新版本，生成审查页面与后端服务。

启动本地 HTTP 服务并验证页面与接口可访问。

识别操作系统和运行环境，依次尝试适用的浏览器打开方法。

记录服务健康时间、打开命令与返回状态，证明浏览器打开晚于服务健康。

浏览器打开后保持 `WAITING_FOR_REVIEW_DECISION`，持续验证统一决定文件的 `request_id`、`stage`、`content_hash` 和 `status`。

若用户修改方案，创建新版本，完成差异与科学影响分析，再次更新网页并等待审批。

只有收到与当前最新版本哈希一致的网页批准记录后，才设置 `BROWSER_APPROVAL_RECEIVED`，并允许对应阶段进入批准状态。

若自动打开浏览器失败，停止工作流，提供真实可访问地址和失败原因，并继续等待网页审批。

不得以聊天确认代替网页审批，除非用户明确关闭浏览器强制审批模式。
