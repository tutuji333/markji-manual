from pathlib import Path


HTML = """<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>墨墨记忆卡文档入口</title>
    <style>
      :root {
        color-scheme: light;
        --bg: #f7f6f2;
        --card: #ffffff;
        --border: #e5e0d6;
        --text: #222;
        --muted: #666;
        --link: #2f5fa7;
      }
      * { box-sizing: border-box; }
      body {
        margin: 0;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        background: linear-gradient(180deg, #f7f6f2 0%, #fdfcf9 100%);
        color: var(--text);
      }
      main {
        max-width: 980px;
        margin: 0 auto;
        padding: 72px 24px 96px;
      }
      h1 {
        margin: 0 0 12px;
        font-size: 2.5rem;
        letter-spacing: -0.03em;
      }
      .intro {
        max-width: 700px;
        color: var(--muted);
        line-height: 1.8;
        margin-bottom: 32px;
      }
      .grid {
        display: grid;
        gap: 20px;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      }
      .card {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 24px;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.04);
      }
      .card h2 {
        margin: 0 0 10px;
        font-size: 1.35rem;
      }
      .card p {
        margin: 0 0 16px;
        color: var(--muted);
        line-height: 1.7;
      }
      .card a {
        color: var(--link);
        font-weight: 600;
        text-decoration: none;
      }
      .links {
        display: flex;
        flex-wrap: wrap;
        gap: 14px 18px;
        margin-top: 36px;
        color: var(--muted);
        font-size: 0.95rem;
      }
      .links a {
        color: var(--link);
        text-decoration: none;
      }
    </style>
  </head>
  <body>
    <main>
      <h1>墨墨记忆卡文档入口</h1>
      <p class="intro">
        这里拆成两个独立站点：一个负责完整使用手册，一个负责常见问答与故障排查。
        这样用户查“怎么用”和查“为什么出问题”时不会混在一起。
      </p>
      <section class="grid">
        <article class="card">
          <h2>使用手册</h2>
          <p>适合第一次使用、学习功能路径、查看同步规则、创作和协作说明。</p>
          <a href="./manual/">进入使用手册 →</a>
        </article>
        <article class="card">
          <h2>常见问答</h2>
          <p>适合快速找答案、查看高频问题、定位报错和异常排查入口。</p>
          <a href="./faq/">进入常见问答 →</a>
        </article>
      </section>
      <div class="links">
        <a href="https://github.com/tutuji333/markji-manual">GitHub 仓库</a>
        <a href="https://github.com/tutuji333/markji-manual/issues/new/choose">提交 Issue</a>
        <a href="mailto:tutuji333@proton.me">邮件反馈</a>
        <a href="https://markji.discourse.group/">论坛讨论</a>
      </div>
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
