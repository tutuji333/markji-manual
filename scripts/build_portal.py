from pathlib import Path


HTML = """<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>墨墨记忆卡文档</title>
    <style>
      :root {
        color-scheme: light;
        --bg: #fbfaf7;
        --card: #ffffff;
        --border: #ddd8ce;
        --text: #202020;
        --muted: #5f5f5f;
        --link: #2f5fa7;
        --line: #ece7dd;
      }
      * { box-sizing: border-box; }
      body {
        margin: 0;
        font-family: Georgia, "Times New Roman", "Noto Serif SC", serif;
        background: var(--bg);
        color: var(--text);
      }
      header {
        border-bottom: 1px solid var(--line);
        background: #f6f4ef;
      }
      .header-inner {
        max-width: 980px;
        margin: 0 auto;
        padding: 18px 24px;
        font-size: 0.98rem;
      }
      .header-inner a {
        color: var(--link);
        text-decoration: none;
        margin-right: 18px;
      }
      main {
        max-width: 980px;
        margin: 0 auto;
        padding: 42px 24px 80px;
      }
      h1 {
        margin: 0 0 10px;
        font-size: 2.35rem;
        font-weight: 700;
      }
      .intro {
        max-width: 720px;
        color: var(--muted);
        line-height: 1.8;
        margin-bottom: 28px;
      }
      .layout {
        display: grid;
        grid-template-columns: minmax(0, 1.9fr) minmax(260px, 0.95fr);
        gap: 40px;
        align-items: start;
      }
      section + section {
        margin-top: 28px;
      }
      h2 {
        margin: 0 0 14px;
        font-size: 1.2rem;
        border-bottom: 1px solid var(--line);
        padding-bottom: 8px;
      }
      .doc-list {
        display: grid;
        gap: 12px;
      }
      .doc-item {
        padding: 14px 0;
        border-bottom: 1px solid var(--line);
      }
      .doc-item:last-child {
        border-bottom: 0;
      }
      .doc-item h3 {
        margin: 0 0 6px;
        font-size: 1.08rem;
      }
      .doc-item p,
      .aside p,
      .aside li {
        line-height: 1.7;
        color: var(--muted);
        margin: 0;
      }
      a {
        color: var(--link);
        text-decoration-thickness: 1px;
        text-underline-offset: 0.12em;
      }
      .doc-item a {
        font-weight: 700;
      }
      .aside {
        background: #f6f4ef;
        border: 1px solid var(--border);
        padding: 18px 18px 16px;
      }
      .aside ul {
        padding-left: 1.1rem;
        margin: 10px 0 0;
      }
      .muted {
        color: var(--muted);
      }
      footer {
        margin-top: 42px;
        padding-top: 14px;
        border-top: 1px solid var(--line);
        font-size: 0.96rem;
        color: var(--muted);
      }
      footer a {
        margin-right: 16px;
      }
      @media (max-width: 800px) {
        .layout {
          grid-template-columns: 1fr;
          gap: 28px;
        }
        main {
          padding-top: 32px;
        }
      }
    </style>
  </head>
  <body>
    <header>
      <div class="header-inner">
        <a href="./manual/">使用手册</a>
        <a href="./faq/">常见问答</a>
        <a href="https://github.com/tutuji333/markji-manual/issues/new/choose">反馈</a>
      </div>
    </header>
    <main>
      <h1>墨墨记忆卡文档</h1>
      <p class="intro">
        这里按用途拆成两个独立站点。使用手册负责完整路径和规则说明，常见问答负责高频问题、
        求助入口与故障排查。这样查“怎么用”和查“为什么出问题”时不会混在同一层导航里。
      </p>
      <div class="layout">
        <div>
          <section>
            <h2>阅读入口</h2>
            <div class="doc-list">
              <article class="doc-item">
                <h3><a href="./manual/">使用手册</a></h3>
                <p>适合第一次使用、学习功能路径、查看同步规则、创作说明、协作规则和版本更新。</p>
              </article>
              <article class="doc-item">
                <h3><a href="./faq/">常见问答</a></h3>
                <p>适合快速找答案、确认常见误解、定位异常情况，并查看下一步应该去哪求助。</p>
              </article>
            </div>
          </section>

          <section>
            <h2>怎么选</h2>
            <div class="doc-list">
              <article class="doc-item">
                <h3>想系统学会怎么用</h3>
                <p>先看 <a href="./manual/">使用手册</a>。</p>
              </article>
              <article class="doc-item">
                <h3>只想快速找一个答案</h3>
                <p>先看 <a href="./faq/">常见问答</a>。</p>
              </article>
              <article class="doc-item">
                <h3>已经报错或同步异常</h3>
                <p>直接进入 <a href="./faq/troubleshooting/">故障排查</a>。</p>
              </article>
            </div>
          </section>
        </div>

        <aside class="aside">
          <h2>反馈与协作</h2>
          <p class="muted">线上内容默认只读。需要修改或补充时，可以通过下面这些入口参与。</p>
          <ul>
            <li><a href="https://github.com/tutuji333/markji-manual/issues/new/choose">提交 Issue</a></li>
            <li><a href="https://github.com/tutuji333/markji-manual/compare">提交 PR</a></li>
            <li><a href="mailto:tutuji333@proton.me">邮件反馈</a></li>
            <li><a href="https://markji.discourse.group/">论坛讨论</a></li>
          </ul>
        </aside>
      </div>

      <footer>
        <a href="https://github.com/tutuji333/markji-manual">GitHub 仓库</a>
        <a href="./manual/release-notes/">版本更新</a>
        <a href="./faq/getting-help/">我该去哪里求助</a>
      </footer>
    </main>
  </body>
</html>
"""


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    output = repo_root / "site" / "index.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(HTML, encoding="utf-8")


if __name__ == "__main__":
    main()
