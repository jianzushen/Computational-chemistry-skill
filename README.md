<p align="center"><img src="assets/computational-chemistry-skill-preview.png" alt="Computational Chemistry Skill" width="100%"></p>

# Computational Chemistry Skill

**中文** · [English](README_EN.md)

![版本](https://img.shields.io/badge/version-1.0.0-2563EB) ![许可证](https://img.shields.io/badge/license-MIT-blue)

Computational Chemistry Skill 是面向计算化学、量子化学、材料表面与界面研究的人在回路工作流。它将研究问题转换为具有证据功能的计算方案，协助准备可审查的模型与输入，指导分析用户返回的真实记录，并为论文和交付保留来源追踪。

## 原则与边界

Skill 负责规划、生成、检查、指导和记录；用户负责科研决策、许可证、本地或超算执行及最终结论。它绝不运行正式科研软件、提交作业、连接远程系统，或未经批准删除用户文件；静态检查通过和程序正常结束均不等于计算收敛或科学结论。计划参数与实际参数必须分开记录；非开源软件必须如实报告，开源方案仅是复现建议。

## 工作流与快速开始

1. 获取仓库并加载根目录 [`SKILL.md`](SKILL.md)。
2. 提供研究目标、实验现象、结构、限制条件和所需证据。
3. 审查并批准阶段 1 方案。
4. 按需要批准表面和界面候选。
5. 请求下一批依赖安全的输入文件。
6. 用户审查后在本地或超算手动运行。
7. 返回实际输入、输出、日志和结构进行验收。
8. 请求编号化处理教程或证据分析。
9. 基于真实记录撰写计算说明并归档来源链。

详见[安装](docs/INSTALLATION.md)、[使用与提示词](docs/USAGE.md)和[故障排查](docs/TROUBLESHOOTING.md)。

## 研究流程与软件边界

项目覆盖阶段 1 方案、表面设计、界面设计、正式文件生成、结果处理/证据分析、论文与交付。能力、输出、参数映射、开源替代和引用限制位于 [`references/`](references/)。软件支持依赖用户实际版本并需核实；不同程序关键字不被视为一一等价。

## 示例、隐私与贡献

可公开的最小提示词见 [`examples/minimal_project_prompt.md`](examples/minimal_project_prompt.md)。未经授权请勿分享未发表数据、凭据、受许可证限制的资源或真实项目输出。参见[安全](SECURITY.md)、[支持](SUPPORT.md)和[贡献](CONTRIBUTING.md)。

## 目录结构

```text
SKILL.md  agents/  references/  scripts/  evals/  tests/
examples/  docs/  project_control/  assets/  .github/
```

确定性 Python 审查脚本只使用标准库，用于检查记录和生成审查材料；不执行科研计算或远程命令。

## 引用与许可证

请使用 [`CITATION.cff`](CITATION.cff) 中的软件元数据引用本项目。v1.0.0 发布于 2026-07-19，采用 [MIT License](LICENSE)。
