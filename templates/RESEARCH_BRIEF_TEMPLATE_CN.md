# 研究简报

> **用于 `/idea-discovery-graphics`、`/idea-discovery` 或 `/research-pipeline` 的文档化输入模板。** 提供详细上下文，替代一行式提示。
>
> **长度建议**：核心简报控制在 **1–2 页（约 4–8k 字符）**。下游消费的 research-wiki `query_pack.md` 有 8,000 字符硬上限——简报过长会挤占 gaps / 失败 idea / 论文上下文的空间。长材料（完整笔记、日志、草稿）放单独文件，按路径引用。

## 问题陈述
[2-3 段：当前经典数值求解器或神经场/神经算子方法在什么物理、几何或数值瓶颈上失效？]

## 背景与物理/建模设定

- **领域**: [如：计算机图形学、物理仿真模拟、算子学习 / 科学机器学习、神经场与可微物理、神经数值方法]
- **子方向**: [如：面向 3D 弹性/流体的神经算子（Operator Learning）、大变形弹性体与摩擦接触 IPC、神经预条件子、神经隐式场/3DGS 物理耦合、生成式 4D 物理动力学、Walk-on-Spheres]
- **控制方程 / 变分能量 / 数据设定**: [如：超弹性势能 $\Psi(\mathbf{F})$、不可压 Navier–Stokes、PDEBench / MeshGraphNets / 多视角真实采集数据]
- **表征、模型架构与软件栈**: [如：FNO / DeepONet / MeshGraphNets / Transformer、SIREN / HashGrid / 3DGS、四面体 FEM / MPM / MAC 网格；PyTorch / JAX / Taichi / NVIDIA Warp / PolyFEM / Mitsuba 3]
- **同范式强基线**: [如：FNO / Geo-FNO / MeshGraphNets / Transolver / 3DGS，以及/或 GPU PCG/AMG、CHOLMOD、IPC Toolkit、Taichi MPM]
- **已读关键论文**: [3-5 篇]
- **已尝试的方法与失败经验**: [如：长时程自回归漂移、OOD 几何/边界泛化下降、频谱偏置、单元翻转 $\det\mathbf{F}\le 0$、训练或单场景拟合开销等]

## 约束条件

- **算力**: [如：4x RTX 4090 / A100，100 GPU 小时]
- **时间线**: [如：3 个月内截稿]
- **目标会议/期刊**: [如：SIGGRAPH / SIGGRAPH Asia / ACM TOG / Eurographics / JCP / CVPR / NeurIPS / ICLR]

## 期望方向

- [ ] 算子学习（Operator Learning）/ 神经物理代理模型 / 物理基础模型
- [ ] 经典或混合神经–经典数值求解器 / 新离散格式
- [ ] 神经场 / 3DGS 与可微物理、逆问题（材质参数反演 / 几何优化 / 控制）
- [ ] 生成式 / 强化学习物理动力学与角色/软体动画
- [ ] 改进现有方法或代码库：[哪个？]
- [ ] 数值收敛阶 / 稳定性 / 泛化误差理论分析

## 物理先验与领域知识

[相关守恒量、对称性或目标约束：如 $\det(\mathbf{F}) > 0$、接触保真度、能量演化、$\mathrm{SO}(3)$ 等变/客观性、$\nabla \cdot \mathbf{u} = 0$、OOD 几何/分辨率泛化]

## 非目标

[明确不想做的事情 —— 如对经典数值、混合求解、算子学习、神经场、PINN 及生成式物理路线均保持开放，此处可留空或只写你明确排除的约束]

## 已有结果（如有）

[1D/2D 构造解（MMS）初步收敛曲线、单步耗时剖析、渲染/仿真序列现象 —— 负面结果同样极具价值]
