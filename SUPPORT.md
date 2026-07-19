# 支持政策 / Support Policy

## 支持范围 / Scope of Support

Computational Chemistry Skill 是一个面向计算化学、量子化学、材料模拟和高性能计算项目的 AI 辅助科研工作流。

本项目主要支持科研问题拆解、计算方案设计、材料模型规划、软件输入文件生成、本地或超算脚本准备、计算结果检查、数据处理指导、科学证据分析、计算方法撰写和项目归档。

本项目不是量子化学或材料模拟计算引擎，不会代替用户执行正式计算，不会自动提交超算任务，也不会在缺少真实输入和输出文件的情况下确认计算结果或科学结论。

支持请求应与本仓库的代码、文档、工作流、模型规划、输入生成、静态检查、数据处理规则、科学证据逻辑或项目使用方式直接相关。

Computational Chemistry Skill is an AI-assisted research workflow for computational chemistry, quantum chemistry, materials modeling, and high-performance computing projects.

The project supports scientific-question decomposition, calculation planning, model preparation, software input generation, local or HPC script preparation, returned-result inspection, data-processing guidance, evidence-oriented interpretation, computational-method writing, and project archiving.

This project is not a quantum-chemistry or materials-simulation engine. It does not execute production calculations, submit HPC jobs automatically, or validate scientific conclusions without the actual input and output records.

Support requests should be directly related to this repository, its workflow, documentation, model-planning logic, generated files, static validation, data-processing rules, scientific evidence logic, or usage.

## 获取帮助前 / Before Requesting Support

提交支持请求前，请先完成以下检查：

- 阅读 [README.md](README.md) 或 [README_EN.md](README_EN.md)；
- 阅读与问题相关的项目文档；
- 搜索现有 Issues 和 Pull Requests；
- 确认问题可以在仓库最新版本或默认分支中复现；
- 记录当前工作流阶段和已经完成的步骤；
- 准备经过匿名化和最小化处理的示例；
- 删除私人路径、账号信息、许可证信息和未公开科研数据；
- 确认问题不属于需要私密报告的安全漏洞。

Before requesting support, please:

- read [README.md](README.md) or [README_EN.md](README_EN.md);
- review the documentation relevant to the task;
- search existing Issues and Pull Requests;
- confirm that the problem still occurs on the latest repository version or default branch;
- identify the current workflow stage and the steps already completed;
- prepare a minimized and anonymized example;
- remove private paths, account information, license details, and unpublished research data;
- confirm that the report does not contain a security vulnerability requiring private disclosure.

## 使用咨询 / Usage Questions

以下问题应使用 `Question / 使用咨询` Issue 表单：

- 仓库下载、安装或 Skill 加载；
- 工作流启动和研究目标描述；
- 当前任务应从哪个阶段开始；
- 表面、界面、缺陷、掺杂或吸附模型的准备要求；
- 输入文件生成前需要提供哪些信息；
- 几何优化完成后需要返回哪些文件；
- 如何检查输出文件是否完整；
- 如何处理结合能、CDD、Bader、DOS、PDOS、COHP 或 QTAIM 数据；
- 当前证据可以支持哪些科学结论；
- 如何记录真实计算软件和实际运行参数；
- 如何整理项目文件和可复现性记录。

进入仓库的 `Issues` 页面，点击 `New issue`，选择：

`Question / 使用咨询`

提交时应使用完整语句说明：

- 当前研究目标；
- 当前工作流阶段；
- 已经完成的步骤；
- 当前已有文件；
- 遇到的具体困难；
- 希望获得的回答形式。

Questions concerning installation, workflow operation, model preparation, generated files, data processing, interpretation, or documentation should be submitted through:

`Question / 使用咨询`

The report should describe the current research objective, workflow stage, completed steps, available files, specific difficulty, and preferred form of assistance.

## 错误报告 / Bug Reports

能够稳定复现的项目错误应使用 `Bug Report / 错误报告` Issue 表单。

适合公开提交的错误包括：

- README 或其他文档中的错误；
- Issue 表单或 Pull Request 模板无法正常显示；
- 输入文件生成内容与批准参数不一致；
- 结构处理脚本意外改变晶格、元素、坐标或固定原子；
- 软件关键字、文件格式或版本映射错误；
- 静态检查遗漏明显问题；
- 阶段状态、审批记录或来源追踪错误；
- 数据处理步骤存在单位、参考值或编号问题；
- 中英文文档内容不一致；
- 在匿名化测试数据上可以复现的普通功能错误。

进入仓库的 `Issues` 页面，点击 `New issue`，选择：

`Bug Report / 错误报告`

错误报告应尽量包含：

- 问题概述；
- 受影响模块；
- 最小复现步骤；
- 预期行为；
- 实际行为；
- Skill 版本或提交编号；
- 操作系统和运行环境；
- 相关科研软件及版本；
- 经过匿名化的最小示例；
- 已尝试的解决方法；
- 问题影响范围。

Reproducible problems in the repository, workflow, generated files, validation logic, state handling, provenance, or documentation should be submitted through:

`Bug Report / 错误报告`

The report should include the affected area, reproduction steps, expected behavior, actual behavior, repository version, environment, related scientific software, minimized example, attempted solutions, and impact.

## 功能建议 / Feature Requests

新工作流、软件支持、科学规则、模型场景、数据处理方式或文档改进，应使用 `Feature Request / 功能建议` Issue 表单。

功能建议不应只列出希望增加的名称，而应说明需要解决的科研或使用问题。

建议内容应包括：

- 当前存在的问题；
- 适用的研究体系；
- 建议的完整工作方式；
- 所需输入；
- 预期输出；
- 主要影响阶段；
- 科学或技术依据；
- 相关软件和版本；
- 用户确认节点；
- 证据功能；
- 前置条件和后续依赖；
- 对现有工作流的影响；
- 建议的验证方式。

涉及以下内容的建议，应特别说明科学依据和适用边界：

- 表面能、吸附能、结合能和缺陷形成能；
- 电荷密度差和电荷转移分析；
- DOS、PDOS、COHP、COOP 和 QTAIM；
- 周期边界、真空层和晶格匹配；
- 自旋、磁性、Hubbard U 和色散修正；
- 软件参数映射；
- 非开源软件与开源复现方案；
- 论文计算方法和结果来源追踪。

进入仓库的 `Issues` 页面，点击 `New issue`，选择：

`Feature Request / 功能建议`

Requests for new workflows, software support, scientific rules, research scenarios, data-processing procedures, or documentation improvements should be submitted through:

`Feature Request / 功能建议`

A feature request should describe the problem to be solved, intended research scenario, proposed workflow, required inputs, expected outputs, scientific basis, affected stages, approval points, evidence role, dependencies, compatibility impact, and validation plan.

## 安全漏洞 / Security Vulnerabilities

以下问题不得通过公开 Issue、Discussion 或 Pull Request 报告：

- 未经授权执行本地命令；
- 自动启动正式计算程序；
- 自动提交、查询、终止或重启超算任务；
- 自动建立 SSH 连接或执行远程命令；
- 命令注入；
- 路径穿越；
- 未经确认覆盖、移动或删除文件；
- 项目目录外的未授权写入；
- 凭据、令牌、私钥或许可证信息泄露；
- 未公开科研数据泄露；
- HTML、Markdown 或脚本注入；
- 权限绕过；
- 其他可能造成数据、文件或账户风险的问题。

请使用 GitHub 的私密漏洞报告入口，或发送电子邮件至：

[jianzu.shen@outlook.com](mailto:jianzu.shen@outlook.com)

邮件主题建议填写：

    [Security] Computational Chemistry Skill vulnerability report

请先阅读 [SECURITY.md](SECURITY.md)，并按照其中的要求准备报告。

Do not report security vulnerabilities through a public Issue, Discussion, or Pull Request.

Security concerns involving unauthorized command execution, automatic HPC submission, remote execution, command injection, path traversal, file overwrite, credential exposure, private-data leakage, HTML injection, or permission bypass must be reported privately.

Use GitHub private vulnerability reporting or contact:

[jianzu.shen@outlook.com](mailto:jianzu.shen@outlook.com)

Read [SECURITY.md](SECURITY.md) before submitting the report.

## 不应公开上传的内容 / Content That Must Not Be Uploaded Publicly

请勿在公开 Issue、Pull Request、Discussion、评论、截图或测试文件中提交：

- 密码；
- API Key；
- GitHub Personal Access Token；
- SSH 私钥；
- 超算账户凭据；
- 云平台访问密钥；
- 软件许可证密钥；
- 许可证服务器密码；
- 用户私人绝对路径；
- 未发表材料结构；
- 原始实验数据；
- 未公开计算输入和输出；
- 论文草稿；
- 审稿意见；
- 合作单位保密信息；
- 商业软件本体；
- 受限制数据库；
- 无再分发许可的赝势、基组、力场或参数文件。

需要展示问题时，应优先使用人工构造的最小示例，或对真实项目文件进行匿名化和最小化处理。

Do not publicly upload credentials, private keys, license information, private absolute paths, unpublished structures, raw experimental data, private calculation records, manuscript drafts, reviewer comments, confidential project information, commercial software files, restricted databases, or third-party files without redistribution permission.

Use a synthetic minimal example or an anonymized and minimized reproduction case.

## 科研问题与项目支持的边界 / Scientific Support Boundaries

本项目可以帮助研究者：

- 将科研问题拆分为可计算任务；
- 明确不同计算的证据功能；
- 设计模型和对照体系；
- 生成并检查输入文件；
- 指导结果提取和整理；
- 判断数据是否具有可比性；
- 分析现有结果能够支持的结论；
- 识别证据不足和需要补充的计算；
- 根据真实输入输出撰写计算方法；
- 准备开源复现建议；
- 整理来源追踪和交付文件。

本项目不能保证：

- 所有生成的输入文件均会数值收敛；
- 所有第三方软件版本均完全兼容；
- 所有模型都能够代表真实实验结构；
- 程序正常结束即意味着结果科学可靠；
- 单项计算能够证明完整反应机理；
- 理论结果一定与实验结果一致；
- 提供计算资源、商业软件许可证或超算账户；
- 代替用户运行计算；
- 代替研究者承担最终科研判断和发表责任。

The project can help formulate calculations, prepare models and files, guide processing, assess evidence, document actual methods, and organize reproducible records.

The project does not guarantee numerical convergence, universal software compatibility, experimental validity of every model, agreement with experiments, access to computing resources, or acceptance of scientific conclusions. Final research responsibility remains with the user.

## 第三方软件支持 / Third-Party Software Support

本项目可能生成或分析与 Quantum ESPRESSO、CP2K、Gaussian、ORCA、GROMACS、LAMMPS、OpenMM、Psi4、NWChem、Multiwfn、LOBSTER、Bader、Critic2、ASE、pymatgen 和其他科研软件相关的文件。

本项目只能处理自身生成逻辑、参数映射、模板、检查规则和文档中的问题。

第三方软件自身的以下问题通常应提交给其官方维护者或用户社区：

- 安装失败；
- 编译失败；
- 软件内部崩溃；
- 官方模块缺陷；
- 许可证激活问题；
- 第三方服务器不可用；
- 与本项目无关的数值算法问题；
- 官方功能请求。

但如果问题由本项目生成了错误或危险的输入、脚本、路径或参数映射引起，则可以在本仓库报告。

This repository can support its own templates, mappings, validation rules, and documentation. Installation failures, compilation problems, internal crashes, license activation, or defects within third-party scientific software should normally be reported to the corresponding software maintainers.

A report belongs in this repository when the problem is caused by files, parameters, paths, scripts, mappings, or instructions generated by Computational Chemistry Skill.

## 响应与维护 / Response and Maintenance

本项目当前由个人维护，不能保证固定的首次响应时间、修复时间或功能实现周期。

维护者会根据以下因素处理请求：

- 是否能够复现；
- 是否影响核心工作流；
- 是否存在安全或数据风险；
- 是否可能导致严重科学错误；
- 是否影响多个软件或研究场景；
- 是否提供了完整且最小化的信息；
- 是否具有清晰的适用范围和验证方式；
- 当前维护时间和项目优先级。

提交 Issue 不代表建议一定会被实现。

维护者可能要求：

- 补充复现步骤；
- 提供匿名化示例；
- 拆分范围过大的问题；
- 将普通问题改为功能建议；
- 将公开问题转为私密安全报告；
- 补充科学依据；
- 说明适用软件和版本；
- 关闭无法复现、超出范围或长期无响应的 Issue。

This project is currently maintained by an individual. No fixed response time, resolution time, or implementation schedule is guaranteed.

Reports are prioritized according to reproducibility, security impact, risk of scientific error, workflow impact, scope, available evidence, and current maintenance capacity.

Submitting an Issue does not guarantee that the request will be implemented.

## 社区行为 / Community Conduct

所有公开和私密支持交流都必须遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

技术争议应围绕：

- 可复现步骤；
- 实际模型；
- 真实输入和输出；
- 软件官方文档；
- 方法文献；
- 明确的公式和参考定义；
- 经过验证的测试；
- 已知限制。

请避免人身攻击、无依据推断、重复催促、恶意讨论或公开他人私人信息。

All support interactions must comply with [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

Technical discussions should focus on reproducible steps, actual models, real input and output records, official documentation, method references, explicit definitions, verified tests, and known limitations.

## 联系方式 / Contact

普通使用问题、错误报告和功能建议请通过仓库的 Issue 表单提交。

安全、隐私、凭据泄露和未公开科研数据相关问题请私密联系：

[jianzu.shen@outlook.com](mailto:jianzu.shen@outlook.com)

General questions, bug reports, and feature requests should be submitted through the repository Issue forms.

Security, privacy, credential-exposure, and unpublished-data concerns should be reported privately to:

[jianzu.shen@outlook.com](mailto:jianzu.shen@outlook.com)
