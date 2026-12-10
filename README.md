<div align="center">

<img src="skills/chat-visual-learning-tutor/assets/icon.svg" width="72" height="72" alt="Chat Visual Learning Tutor logo">

# Learn Skill

**Chat Visual Learning Tutor · 对话式可视化学习导师**

从实际问题出发，用知识地图建立整体认知，从大白话逐层深入专业原理与真实源码。

[下载 Skill ZIP](https://github.com/413hy/learn-skill/raw/refs/heads/main/dist/skill.zip) · [安装指南](#安装) · [使用示例](docs/usage.md) · [查看 Skill 源码](skills/chat-visual-learning-tutor/SKILL.md)

</div>

---

## 为什么需要它？

学习新技术时，真正困难的往往不是记住定义，而是不知道各个概念为什么存在、彼此有什么关系，以及在真实代码中如何工作。

Learn Skill 将 Chat 变成一个可以随时追问、深入支线、返回主线的学习环境。不需要固定课程、独立网站或提前填写学习偏好。**告诉导师你想学什么，就可以开始。**

An adaptive, Chinese-first learning skill for exploring technical concepts, repositories and real source code through navigable diagrams and problem-driven conversation.

## 核心能力

| 能力 | 体验 |
| --- | --- |
| 主题即入口 | 只说“我想学 TCP”或给出仓库链接，即可开始 |
| 问题驱动 | 先讲为什么需要它、不使用会怎样，再讲机制、限制和取舍 |
| ELI10 → 专业原理 | 具体问题、大白话、类比边界、数据流、协议、算法和实现逐层深入 |
| 知识地图 | 架构图、时序图、数据流图、流程图、调用图；按节点名称或编号下钻 |
| 真实源码 | 关联已核实的文件、函数、调用关系与版本；不编造实现 |
| 自由导航 | 随时追问陌生术语、比较方案、返回上一级、回到项目或源码 |
| 续学记录 | 区分已讲过、明确理解、仍困惑、待核实，并按需生成续学摘要 |

## 安装

### ChatGPT 网页端（推荐）

1. [下载完整安装包 skill.zip](https://github.com/413hy/learn-skill/raw/refs/heads/main/dist/skill.zip)。
2. 在 ChatGPT 侧栏打开 **Plugins（插件）→ Skills（技能）→ Add（添加）→ Upload from your computer（从电脑上传）**。
3. 选择下载的 ZIP，按界面完成扫描与安装。
4. 在新会话中选择 **对话式可视化学习导师**，然后直接说：“我想学 Cloudflare Workers。”

[打开 ChatGPT Skills](https://chatgpt.com/skills) · [OpenAI 官方 Skills 帮助](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

如果已经在同一账号及工作空间安装，不必每个会话重新上传；可在新会话选择或按自然语言调用。换账号或工作空间时，按其权限重新安装或共享。上传与调用能力受工作空间设置、客户端及产品支持限制。GitHub 仓库本身不会自动为 ChatGPT 安装或同步 Skill。

### 命令行 Agent（Codex、Claude Code 等）

使用 [skills CLI](https://github.com/vercel-labs/skills)（需满足其 Node.js 版本要求）：

```bash
npx skills add 413hy/learn-skill --skill chat-visual-learning-tutor
```

安装过程选择你实际使用的 Agent。希望跨项目使用时可加 `-g`；安装后按客户端要求刷新或重启会话。

```bash
# 查看仓库可安装的技能
npx skills add 413hy/learn-skill --list

# 全局安装到支持的 Agent（交互选择）
npx skills add 413hy/learn-skill --skill chat-visual-learning-tutor -g
```

在 Codex 中可按客户端支持情况用 `$chat-visual-learning-tutor` 显式调用。其他支持 Agent Skills 规范的客户端可选择对应技能或将完整技能目录复制到其文档指定的位置。不同产品的 UI、自动调用和工具能力不完全相同；这里提供的是通用技能源码，不是独立 MCP 或插件服务。

## 开始学习

直接输入下列任意一句即可，不必重复教学规范：

> 我想学 Cloudflare Workers。

> 带我理解 TLS，以及为什么 HTTPS 需要它。

> 带我深入学习 edgetunnel 和相关的底层网络知识。

> 帮我理解这个 GitHub 仓库：[仓库链接]

> 这个函数到底在干什么？（附代码）

### 体验示意：一张可探索的知识地图

下面是简化的学习路线示例，不是任何特定仓库的运行架构。

```mermaid
flowchart TD
    A["① 实际问题：浏览器如何安全访问网站"]
    B["② HTTP：请求与响应"]
    C["③ TLS：身份验证与通信保护"]
    D["④ TCP：可靠传输"]
    E["⑤ 源码：在实际项目中寻找实现"]
    A -->|理解应用层| B
    A -->|理解安全机制| C
    A -->|理解传输层| D
    B -->|按需定位| E
    C -->|按需定位| E
    D -->|按需定位| E
```

这些连线代表学习路径，不代表协议依赖或项目调用。你可以直接说“展开③”“这个箭头什么意思”“回到源码”“继续”，也可以随时换主题。

详见 [使用示例与自然语言导航](docs/usage.md)。

## 仓库结构

```text
learn-skill/
├── README.md
├── CHANGELOG.md
├── docs/
│   └── usage.md
├── dist/
│   └── skill.zip
├── scripts/
│   └── package.py
└── skills/
    └── chat-visual-learning-tutor/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── assets/icon.svg
        └── references/
            ├── navigation.md
            ├── scenarios.md
            ├── source-learning.md
            ├── teaching-patterns.md
            └── visual-methods.md
```

`skills/chat-visual-learning-tutor/` 是唯一教学规则源；`dist/skill.zip` 是用于上传安装的完整发布包。无需安装外部教学仓库、MCP 或运行项目代码。

## 开发与更新

```bash
git clone https://github.com/413hy/learn-skill.git
cd learn-skill
python3 scripts/package.py
python3 scripts/package.py --check
```

修改技能源码后重新生成 ZIP，并在发布前执行 `--check` 确保安装包与源码内容一致。脚本使用 Python 3 标准库，不需要安装第三方依赖；它检查基本目录、入口元数据与打包一致性，不替代宿主的安全扫描或真实多轮教学测试。

## 参考

- [Agent Skills 规范](https://agentskills.io/specification)：技能目录与按需读取资源。
- [Anthropic Skills](https://github.com/anthropics/skills)：技能集合的组织方式与使用文档。
- [Vercel Skills CLI](https://github.com/vercel-labs/skills)：仓库发现与安装体验。
- [PocketFlow Tutorial Codebase Knowledge](https://github.com/The-Pocket/PocketFlow-Tutorial-Codebase-Knowledge)、[System Design Primer](https://github.com/donnemartin/system-design-primer)、[OSSU Computer Science](https://github.com/ossu/computer-science)、[developer-roadmap](https://github.com/kamranahmedse/developer-roadmap)：教学组织方式，详见 [教学方法](skills/chat-visual-learning-tutor/references/teaching-patterns.md)。

以上项目是方法与结构参考，不是本技能的运行依赖。

## 能力边界

图表能否点击或渲染取决于客户端；无法交互时仍可用节点名称、编号和自然语言导航。源码学习依赖可访问的仓库或文件；不能访问时只讲有依据的概念，不假装已核实源码。跨会话续学依赖可用上下文或用户保存的摘要；安装技能不等于自动同步每次学习进度。

欢迎通过 [Issues](https://github.com/413hy/learn-skill/issues) 提供实际教学反馈、错误案例和改进建议。
