# 可复用的教学方法与参考来源

在需要选讲解路径时使用；不是每轮都要读取的课程。以下是对公开仓库组织方法的独立归纳和适配，不复制其教程或要求用户安装其工具。来源检查日期：2026-12-10；以下链接可能继续更新，不视为固定版本规范。

## 概念连到真实实现

参考 [PocketFlow Tutorial Codebase Knowledge 的 nodes.py](https://github.com/The-Pocket/PocketFlow-Tutorial-Codebase-Knowledge/blob/main/nodes.py)：该文件包含识别抽象、分析关系、组织章节、编写讲解的阶段，教学内容以具体用例连接动机和实现。

应用方式：提取少量重要职责，为当前节点保留“概念 → 职责 → 文件/符号 → 证据”的映射；选一个最小场景，同一份输入贯穿各层。先解释可观察结果，再逐步进入机制和代码。代码片段以足够说明输入、条件和数据变化为准，省略必须标注。

只借鉴组织方法；不要整库读完才开始、一次输出全书、强制所有代码少于固定行数，或把自动生成教程当源码事实。

## 设计连接问题、约束和代价

参考 [System Design Primer：How to approach a system design interview question](https://github.com/donnemartin/system-design-primer#how-to-approach-a-system-design-interview-question)：以用例和约束进入高层设计，再展开核心组件和取舍。

应用方式：用一个最小的“没有它会怎样”场景解释重要组件；说明有效条件和增加的成本。比较两项技术时固定场景、层次、约束和评价维度。代码支持“做了什么”；作者动机及历史起因需要额外证据。

不要套用面试问卷、容量估算前置流程或刷题要求。普通学习主题直接选一个合理场景开始。

## 区分核心、前置和选学

参考 [OSSU Computer Science](https://github.com/ossu/computer-science)：课程组织区分入门、核心和高阶内容，并列前置条件。

应用方式：将“理解当前问题所需的最小前置知识”与“可选拓展”分开；用户不懂一个词时先补足当前所需的含义，愿意深入再开支线。说明可跳过的范围，保留返回点。

不要把全套课程变成入场条件，不要求先修完整个学科。已讲、理解、跳过的状态按对话证据记录，不根据课程进度猜测。

## 用稳定节点承载可探索主题

参考 [developer-roadmap](https://github.com/kamranahmedse/developer-roadmap) 和 [实际读取的贡献说明](https://github.com/nilbuild/developer-roadmap/blob/master/contributing.md)。本次访问前一入口被重定向至后一仓库；不据此推断迁移原因或历史。贡献说明用主题文件及节点 ID 连接节点内容。

应用方式：每个节点对应一个可独立展开的主题，重画后仍保留身份；使用名称/编号回答“展开它”。本 Skill 另外维护对话返回点和当前问题；这是为 Chat 增加的规则，不声称该仓库提供相同的返回栈。

不要求建立交互网站或点击才能学习。知识路线的连线不是运行时的模块调用。
