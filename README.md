# REST API 自动化测试与质量看板

基于 [JSONPlaceholder](https://jsonplaceholder.typicode.com/) 的自动化 API 测试框架，附带可视化 HTML 看板和 AI 失败分析功能。

## 功能特性

- **CRUD 全覆盖** — 测试 GET/POST/PUT/DELETE 全部端点
- **Schema 校验** — 验证 posts、comments、users 的响应结构
- **参数化测试** — 基于 pytest fixture 的数据驱动测试
- **AI 失败分析** — 测试失败时自动诊断根因
- **可视化看板** — HTML 报告，可直接部署到 GitHub Pages
- **CI/CD 集成** — 内置 GitHub Actions 工作流

## 技术栈

| 组件 | 技术 |
|------|------|
| HTTP 客户端 | Python requests |
| 测试框架 | pytest |
| 报告生成 | 自定义 HTML + pytest-html |
| AI 分析 | 规则引擎 + 可选 LLM |
| CI/CD | GitHub Actions |

## 快速开始

```bash
pip install -r requirements.txt
pytest -v
```

## 生成看板

```bash
pytest --html=reports/report.html --self-contained-html
python report_generator.py
```

## 部署到 GitHub Pages

1. 推送到 GitHub
2. 启用 Pages（从 `docs/` 目录或通过 GitHub Actions 部署）
3. 看板即成为在线的质量门户

## 测试覆盖

| 接口 | 方法 | 测试内容 |
|------|------|---------|
| /posts | GET | 列表查询、按 ID 查询、不存在处理、分页 |
| /posts/:id/comments | GET | 查询文章评论 |
| /comments | GET | 查询全部评论 |
| /users | GET | 查询全部用户、按 ID 查询 |
| /posts | POST | 创建新文章 |
| /posts/:id | PUT | 更新文章 |
| /posts/:id | DELETE | 删除、不存在处理 |
| Schema 校验 | — | posts、comments、users 结构验证 |

总计：**15+ 个测试**，覆盖正常流程、边界情况和异常场景。

## 项目亮点

本项目展示了：
- ✅ API 测试方法论（CRUD、状态码、Schema）
- ✅ Python 自动化能力（requests + pytest）
- ✅ CI/CD 与报告流水线
- ✅ AI 集成用于测试分析
- ✅ Vibe Coding：AI 辅助开发与调试
