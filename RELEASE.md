# 发布流程

本文件规定 Computational Chemistry Skill 的正式版本发布条件。版本号遵循语义化版本，格式为 `MAJOR.MINOR.PATCH`。

## 发布原则

发布不仅要求代码可以运行，还必须确认科学规则、浏览器审批、数据来源链、文档和版本信息一致。以下情况不得发布正式版本：

- 任一阻塞阶段可以绕过用户审批
- 旧 `review_decision.json` 可以被新请求接受
- 错误 `request_id`、`stage` 或 `content_hash` 可以解除阻塞
- 表单模式与高级 JSON 模式发生字段丢失或类型漂移
- 静态检查被错误描述为计算收敛
- 论文说明使用计划参数替代用户实际运行参数
- 商业软件结果被错误改写为由开源软件产生
- 验证文件包含凭据、绝对路径或未发表数据
- README、安装命令或目录结构与实际项目不一致

## 版本类型

### PATCH

用于不改变既有外部数据结构和工作流语义的缺陷修复、文档修正和兼容性修复。

### MINOR

用于向后兼容的新阶段能力、新软件映射、新表单字段、新分析模块或新验证规则。

### MAJOR

用于不兼容的 Schema、状态机、审批协议、目录结构或阶段语义变化。必须提供迁移说明。

## 发布前检查

### 代码与依赖

- [ ] 主分支已同步且工作区无未提交修改
- [ ] `requirements.txt` 与实际运行依赖一致
- [ ] `requirements-dev.txt` 与 CI、测试工具一致
- [ ] `pyproject.toml` 配置有效
- [ ] 第三方组件已记录在 `THIRD_PARTY_NOTICES.md`
- [ ] 未提交许可证受限资源和大型科研输出

### 版本一致性

以下文件必须使用同一版本号：

- [ ] `VERSION`
- [ ] `README.md` 版本徽章
- [ ] `CITATION.cff`
- [ ] `CHANGELOG.md`
- [ ] `SKILL.md` 元数据
- [ ] 发布标签与 GitHub Release

建议运行：

```bash
python -c "from pathlib import Path; print(Path('VERSION').read_text().strip())"
```

### 自动测试

- [ ] `ruff check .`
- [ ] `python -m mypy scripts`
- [ ] `python -m pytest tests/unit`
- [ ] `python -m pytest tests/integration`
- [ ] `python -m pytest tests/e2e`
- [ ] Windows 与 Ubuntu CI 全部通过
- [ ] JSON、YAML 和 Schema 校验通过

### 浏览器回传验收

每个需要审批的阶段都必须真实验证：

- [ ] 生成新的请求编号和内容哈希
- [ ] 服务健康后才打开浏览器
- [ ] 页面显示完整内容、阶段、请求编号和 SHA-256
- [ ] 未提交决定时保持阻塞
- [ ] `approved` 进入正确下一阶段
- [ ] `revision_required` 返回修改流程并保留意见
- [ ] `rejected` 明确终止
- [ ] 旧决定被拒绝
- [ ] 错误请求编号被拒绝
- [ ] 错误阶段被拒绝
- [ ] 错误内容哈希被拒绝
- [ ] 决定文件原子写入
- [ ] 服务停止、端口释放和锁清理完成

公共审查组件发生修改后，必须从第一阶段重新执行全部回归测试。

### 方案编辑器验收

- [ ] 现有方案可以正确加载到表单
- [ ] 科学问题和任务可以增删、排序和设置依赖
- [ ] 受保护字段自动生成 `manual_overrides`
- [ ] 缺少修改理由时阻止提交
- [ ] 表单与高级 JSON 双向同步
- [ ] 无效 JSON 不覆盖有效表单
- [ ] 未知字段、内部 ID、顺序和类型不丢失
- [ ] 旧版本数据兼容
- [ ] 自然语言差异与技术 Diff 一致

### 科学与来源链验收

- [ ] 每个计算任务明确软件、模块、参数和证据用途
- [ ] 不同任务避免无意义重复，并说明相互佐证关系
- [ ] 可支持和不可支持的结论均已记录
- [ ] 计划参数与实际参数分离
- [ ] 结论可以追溯到处理数据、实际输出、实际输入和模型版本
- [ ] 软件名称、版本、许可证和引用说明准确
- [ ] 开源替代仅作为复现或迁移建议

### 文档与仓库检查

- [ ] README 首屏、功能描述和目录结构与实际项目一致
- [ ] `docs/INSTALLATION.md` 命令实际可执行
- [ ] `docs/USAGE.md` 提示词与当前状态机一致
- [ ] `docs/BROWSER_REVIEW.md` 与接口和文件结构一致
- [ ] `docs/FORM_EDITOR.md` 与当前页面一致
- [ ] `docs/TROUBLESHOOTING.md` 覆盖已知故障
- [ ] 所有内部链接与图片路径有效
- [ ] `SECURITY.md`、`SUPPORT.md` 和贡献规范有效
- [ ] `CITATION.cff` 可被 GitHub 正确解析

### 隐私与安全检查

- [ ] 无 Token、API Key、密码和私钥
- [ ] 无许可证文件和许可证服务器地址
- [ ] 无真实集群账户、内部 IP 和用户绝对路径
- [ ] 无未经授权的未发表数据
- [ ] 本地审查服务默认绑定 `127.0.0.1`
- [ ] 日志不记录完整敏感正文和凭据
- [ ] 示例与截图已经脱敏

## 更新发布信息

发布前：

1. 在 `CHANGELOG.md` 将未发布内容移动到新版本标题。
2. 更新 `VERSION`。
3. 更新 `CITATION.cff` 的 `version` 和 `date-released`。
4. 更新 README 版本徽章。
5. 更新 `SKILL.md` 版本元数据。
6. 为不兼容变化添加迁移说明。
7. 提交发布准备更改。

推荐提交信息：

```text
release: prepare v1.1.0
```

## 创建标签

确认 CI 和端到端验收通过后：

```bash
git switch main
git pull --ff-only
git tag -a v1.1.0 -m "Computational Chemistry Skill v1.1.0"
git push origin v1.1.0
```

标签必须指向已通过验收的主分支提交，不得在失败的 CI 提交上创建正式标签。

## GitHub Release 内容

Release 至少包含：

- 版本定位
- 主要新增功能
- 关键修复
- 科学规则或软件映射变化
- Schema、状态机和审批协议变化
- 兼容性与迁移说明
- 已知限制
- 验证摘要
- `CHANGELOG.md` 链接
- 引用方式

不得在 Release 中声称尚未真实验收的功能已经稳定。

## 发布后验证

发布后重新执行：

- [ ] 从标签克隆到全新目录
- [ ] 按安装文档创建环境
- [ ] 加载根目录 `SKILL.md`
- [ ] 运行最小阶段 1 示例
- [ ] 打开浏览器并完成一次批准回传
- [ ] 验证版本号、引用信息和文档链接
- [ ] 确认 GitHub Release 与标签一致

发现阻断性问题时，应立即停止推荐该版本，修复后发布新的补丁版本，不得直接移动已经公开的版本标签。