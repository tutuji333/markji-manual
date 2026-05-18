# 墨墨记忆卡文档站

这是墨墨记忆卡文档体系的公开仓库。

- 站点入口：`https://tutuji333.github.io/markji-manual/`
- 使用手册：`https://tutuji333.github.io/markji-manual/manual/`
- 常见问答：`https://tutuji333.github.io/markji-manual/faq/`
- 仓库地址：`https://github.com/tutuji333/markji-manual`
- 论坛入口：`https://markji.discourse.group/`
- 反馈邮箱：`tutuji333@proton.me`

## 这个仓库是做什么的

- 给终端用户提供两套可公开访问的站点：
  - 使用手册：负责完整功能路径和规则说明
  - 常见问答：负责高频问题、求助入口和故障排查
- 给维护者提供一套稳定的文档协作和发布流程
- 把论坛、需求文档、客服邮件中的稳定知识沉淀回手册

## 如果你只是想看手册

直接访问对应站点即可：

- 使用手册：`https://tutuji333.github.io/markji-manual/manual/`
- 常见问答：`https://tutuji333.github.io/markji-manual/faq/`
- 根入口页：`https://tutuji333.github.io/markji-manual/`

## 如果你想反馈问题

- 文档错误、过时内容、不清楚的说明：提 [Issue](https://github.com/tutuji333/markji-manual/issues/new/choose)
- 直接修改文档：提 [PR](https://github.com/tutuji333/markji-manual/compare)
- 不方便使用 GitHub：发邮件到 `tutuji333@proton.me`
- 想讨论、提愿望、分享案例：去 [论坛](https://markji.discourse.group/)

## 如果你想参与协作

1. 先阅读 `CONTRIBUTING.md`
2. 先判断内容应进入正文、FAQ、故障排查还是版本更新
3. 提交 Issue 或直接发起 PR
4. 合并到 `main` 后自动发布到 GitHub Pages

## 本地预览

```powershell
python -m pip install -r requirements-docs.txt
python -m mkdocs serve -f mkdocs.yml
python -m mkdocs serve -f mkdocs-faq.yml -a 127.0.0.1:8001
```

## 发布流程

1. 修改或新增文档
2. 提交 PR
3. 审核通过后合并到 `main`
4. GitHub Actions 自动构建
5. GitHub Pages 自动发布
