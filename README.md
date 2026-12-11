# name-system · AI 智能取名助手

基于 **FastAPI + LangChain + DeepSeek** 的 AI 起名系统：输入姓氏、性别、字数与风格要求，由大模型 Agent 生成带出处与寓意的候选名字。

## 目录结构

- `zhiliao-ainame/` —— 后端主项目（FastAPI + SQLAlchemy + Alembic + MySQL；JWT 认证、邮箱验证码、DeepSeek 取名 Agent）
- `take-name-app/` —— 移动端前端（uni-app：登录 / 注册 / 取名页面）
- `AI取名模板/` —— Vue 页面模板（index / login / register）
- 其余目录为 FastAPI 学习 demo（apirouter-demo、first-demo、pydantic-demo、request-params、sqlalchemy-demo、uniapp-demo）

## 配置与启动

1. 复制 `.env.example` 为 `.env`，填写 `DEEPSEEK_API_KEY`、`MAIL_PASSWORD`、`JWT_SECRET_KEY` 等敏感信息
2. 本地启动 MySQL，在 `zhiliao-ainame` 目录下执行 Alembic 迁移初始化表结构
3. 在 `zhiliao-ainame` 目录下启动后端：`uvicorn main:app --reload`
4. 前端 `take-name-app` 为 uni-app 项目，用 HBuilderX 导入运行
