# 安装

## 要求

使用 Git 获取仓库。只有在运行随附的确定性审查脚本时才需要 Python 3.10+；脚本仅使用标准库。本项目不会安装第三方科研软件、商业软件许可证，也不会配置超算账户。

## 加载 Skill

```bash
git clone https://github.com/jianzushen/computational-chemistry-skill.git
cd computational-chemistry-skill
```

请保持根目录 `SKILL.md` 以及相对的 `references/`、`scripts/` 目录完整。在支持自定义 Skill 的平台中，按该平台规范加载本仓库，并选择根目录 `SKILL.md` 作为入口。未验证平台不承诺一键安装。

手动安装时，应将完整仓库目录复制到 Agent 环境要求的 Skill 位置，不能只复制 `SKILL.md`。通过请求“阶段 1 计算方案”验证识别结果，并确认 Skill 会在生成模型前等待用户审批。

## 更新与卸载

检查本地改动后使用 `git pull` 更新。卸载时删除 Agent 的 Skill 位置中的完整目录。不要使用 `pip install computational-chemistry-skill`：本项目不是已发布的 Python 包。
