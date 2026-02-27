# CC-Projects 项目集成工作区

## 工作区规则

### 通用规范
- 所有项目使用统一的代码风格
- 提交信息使用约定式提交（Conventional Commits）
- 每个项目必须有 README.md 说明文档

### 目录结构
```
CC-Projects/
├── CLAUDE.md          # 工作区规则（本文件）
├── frontend/          # 前端项目
├── backend/           # 后端项目
├── shared/            # 共享代码/类型定义
└── docs/              # 项目文档
```

### 工作流程
1. 新功能先在 docs/ 中记录设计
2. 开发完成后运行测试
3. 提交前确保 lint 通过

### 技术偏好
- 语言优先级：TypeScript > JavaScript
- 包管理器：pnpm > yarn > npm
- 测试框架：Vitest / Jest

### 依赖管理
- **所有依赖必须在当前项目文件夹内安装**
- Python 项目使用虚拟环境（venv）
- Node.js 项目使用 node_modules 本地安装
- 禁止全局安装依赖

---

> 此文件为 Claude Code 提供持久的项目指导规则
