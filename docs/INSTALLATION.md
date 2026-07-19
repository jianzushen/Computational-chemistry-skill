# 安装说明

Computational Chemistry Skill 以完整仓库目录作为 Skill 使用，不是可通过 `pip install computational-chemistry-skill` 安装的独立 Python 包。请保留 `SKILL.md`、工作流、脚本、Schema、模板和参考文件之间的相对目录结构。

## 环境要求

- Windows 10/11、Linux 或 macOS
- Python 3.10 或更高版本
- Git
- 支持自定义 Skill 或本地 Agent 工作流的 AI 工具
- 可访问本机回环地址 `127.0.0.1` 的浏览器
- 用户自行准备的计算化学软件、许可证和本地或集群计算环境

本项目不会自动安装 Quantum ESPRESSO、CP2K、Gaussian、ORCA、GROMACS、LAMMPS、VASP 或其他科研软件，也不会配置商业许可证或超算账户。

## 获取仓库

本仓库为私有仓库时，当前 GitHub 账户必须具有访问权限。

```bash
git clone https://github.com/jianzushen/Computational-chemistry-skill.git
cd Computational-chemistry-skill
```

更新现有副本前，请先保存或提交本地修改：

```bash
git status
git pull --ff-only
```

## 创建 Python 虚拟环境

### Windows PowerShell

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

如果 PowerShell 阻止激活脚本，可以仅对当前进程临时调整策略：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Linux 或 macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 验证运行依赖

```bash
python -c "import flask, jsonschema, yaml; print('Runtime dependencies OK')"
```

看到 `Runtime dependencies OK` 表示浏览器审查页面和结构化数据校验所需的基础依赖已经可导入。

## 安装开发与测试依赖

只有参与开发、修改工作流或运行测试时才需要：

```bash
python -m pip install -r requirements-dev.txt
```

可用以下命令执行测试与基础检查：

```bash
python -m pytest
ruff check .
```

测试通过只说明对应软件测试断言成立，不代表任何科研计算已经收敛或科学结论成立。

## 加载 Skill

在支持自定义 Skill 的 AI 工具中，选择仓库根目录中的 `SKILL.md` 作为入口。必须加载完整仓库目录，不能只复制单个 `SKILL.md` 文件，否则工作流引用的脚本、Schema、模板和参考资料将无法使用。

加载后可使用以下最小请求验证 Skill 是否被识别：

```text
为金刚石结构体相硅设计截断能和 k 点收敛测试方案。
请先生成阶段 1 方案，并打开浏览器页面让我审查。
```

正确行为是先生成阶段 1 方案，再启动本地审查页面，并在获得有效用户决定前保持阻塞。

## 浏览器审查要求

审查服务器只应绑定本机回环地址。脚本会先检查 `/api/health`，确认服务可用后再调用系统浏览器。

如果浏览器没有自动打开，工作流应显示真实本地地址，例如：

```text
http://127.0.0.1:5050
```

此时可手动在浏览器中打开地址。浏览器未自动打开不能被视为批准，也不应自动切换为聊天审批。

在远程 Linux、容器或 SSH 环境中运行时，需要由用户自行配置安全的端口转发。不要把审查服务直接暴露到公共网络。

## 项目数据位置

建议把真实科研项目放在仓库外部的独立工作目录，或放在已被 `.gitignore` 排除的 `workspace/`、`runs/`、`local_projects/` 中。不要将以下内容提交到仓库：

- SSH 私钥和账户凭据
- 商业软件许可证文件或许可证服务器配置
- 未脱敏的集群路径和身份信息
- 大型波函数、轨迹、检查点和二进制输出
- 未经授权的未发表结构或合作数据

## 卸载

从 AI 工具中移除该 Skill 后，删除对应的完整仓库副本即可。删除前先确认其中没有唯一的项目状态、审查记录、真实输入输出或尚未备份的数据。
