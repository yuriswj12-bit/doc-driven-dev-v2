# DDD V2.0 · Doc-Driven Development

**把一次需求交给 AI，把可复现的验收结果留给下一个人。**

适合新项目启动、接手已有代码、修复交互问题和跨会话交接。这里的 DDD 指文档驱动开发。核心规则用英文编写，Agent 跟随用户语言工作。

[Skill 入口](SKILL.md) · [项目模板](assets/templates.md) · [验收示例](references/checks.md) · [MIT](LICENSE)

## 快速使用

1. 下载并解压仓库，或运行 `git clone https://github.com/yuriswj12-bit/doc-driven-dev-v2.git`。
2. 支持目录式 Skill 的工具可把含有 SKILL.md 的整个目录放入工具指定的技能目录，文件夹命名为 `doc-driven-dev-v2`。按工具要求重新加载。
3. 普通聊天模型可直接上传或粘贴 SKILL.md。需要生成文档时再提供 assets/templates.md。没有执行能力时，要求模型明确列出待验证项。

### 复制一句开始

- **新项目** — 使用 doc-driven-dev-v2 开发一个 CSV 导入工具。先验证重复提交能否避免重复写入，再交付一条可运行的导入流程。
- **接手项目** — 使用 DDD V2.0 核对工作区与交接记录，保护未提交改动，继续当前任务并给出实际测试结果。
- **仅交接** — 用 DDD V2.0 压缩当前现场，保留失败尝试和下一步命令，不修改业务代码。

## 可选初始化

在本仓库根目录使用 Python 3.9+，将路径换成已存在的目标项目目录。脚本仅依赖标准库。

```bash
python scripts/init.py /path/to/project --level standard
python scripts/init.py /path/to/project --level standard --apply
```

| 参数 | 适用场景 | 创建内容 |
| --- | --- | --- |
| light | 小任务需要留档 | PROJECT.md |
| standard | 多轮开发 | AGENTS.md 与产品、技术、工作记录 |
| complex | 长期协作 | AGENTS.md 与六份专项文档 |

默认只预览，写入时跳过同名文件。模板中的方括号需要按项目实际情况填写。已有项目沿用现有组织方式。单次修复可直接跳过初始化。

## English quick start

Copy the complete folder as `doc-driven-dev-v2` into the skills directory supported by your agent, or give a chat model the contents of SKILL.md. Ask it to “Use doc-driven-dev-v2 to reproduce this bug, fix it and show the actual regression check.” Supply the linked templates and examples on demand.

The skill works as text alone. The optional Python 3.9+ command above previews a documentation scaffold for an existing directory. Add `--apply` to create missing files. Fill the prompts with verified facts. No network or third-party dependencies are needed for scaffolding. Tool access, delegation and runtime verification depend on the host.

Licensed under MIT. Contributions with a reproducible example and expected behavior are welcome.
