"""
GA4風マーケティングダッシュボードHTMLジェネレーター
Claude Codeで自動生成したサンプルデータを使ってHTMLレポートを生成します
"""
import json
import random
from datetime import datetime, timedelta

# 再現性のためシード固定
random.seed(42)

def generate_sample_ga4_data():
    """サンプルGA4データを生成（実際の計測データではありません）"""
    base_date = datetime(2026, 4, 1)
    daily = []
    for i in range(30):
        d = base_date + timedelta(days=i)
        sessions = random.randint(800, 2000)
        users = int(sessions * random.uniform(0.7, 0.9))
        bounce_rate = round(random.uniform(38, 62), 1)
        conv_rate = round(random.uniform(1.2, 4.8), 2)
        daily.append({
            "date": d.strftime("%m/%d"),
            "sessions": sessions,
            "users": users,
            "bounce_rate": bounce_rate,
            "conv_rate": conv_rate,
            "revenue": round(sessions * conv_rate / 100 * random.uniform(3000, 8000), 0),
        })
    return daily

def generate_channel_data():
    channels = [
        {"name": "Organic Search", "sessions": 12450, "conv_rate": 3.2, "color": "#4285F4"},
        {"name": "Direct",         "sessions":  8320, "conv_rate": 4.1, "color": "#34A853"},
        {"name": "Social",         "sessions":  5610, "conv_rate": 1.8, "color": "#FBBC05"},
        {"name": "Email",          "sessions":  3890, "conv_rate": 5.6, "color": "#EA4335"},
        {"name": "Paid Search",    "sessions":  2740, "conv_rate": 6.3, "color": "#9C27B0"},
        {"name": "Referral",       "sessions":  1580, "conv_rate": 2.9, "color": "#00BCD4"},
    ]
    return channels

def generate_top_pages():
    pages = [
        {"path": "/",                "views": 18420, "avg_time": "2:34"},
        {"path": "/services",        "views":  9830, "avg_time": "3:12"},
        {"path": "/blog/ai-tips",    "views":  7650, "avg_time": "4:45"},
        {"path": "/pricing",         "views":  5420, "avg_time": "2:58"},
        {"path": "/contact",         "views":  4210, "avg_time": "1:22"},
        {"path": "/blog/claude-code","views":  3980, "avg_time": "5:31"},
        {"path": "/about",           "views":  3120, "avg_time": "1:48"},
        {"path": "/case-studies",    "views":  2890, "avg_time": "4:02"},
    ]
    return pages

def build_html(daily_data, channel_data, top_pages):
    today = datetime.now().strftime("%Y年%m月%d日")
    total_sessions = sum(d["sessions"] for d in daily_data)
    total_users    = sum(d["users"]    for d in daily_data)
    avg_bounce     = round(sum(d["bounce_rate"] for d in daily_data) / len(daily_data), 1)
    avg_conv       = round(sum(d["conv_rate"]   for d in daily_data) / len(daily_data), 2)
    total_revenue  = int(sum(d["revenue"]        for d in daily_data))

    # Chart data for Chart.js
    labels_json    = json.dumps([d["date"] for d in daily_data])
    sessions_json  = json.dumps([d["sessions"] for d in daily_data])
    users_json     = json.dumps([d["users"] for d in daily_data])
    conv_json      = json.dumps([d["conv_rate"] for d in daily_data])

    ch_labels  = json.dumps([c["name"] for c in channel_data])
    ch_sessions= json.dumps([c["sessions"] for c in channel_data])
    ch_colors  = json.dumps([c["color"] for c in channel_data])

    pages_rows = ""
    for i, p in enumerate(top_pages, 1):
        bar_w = int(p["views"] / top_pages[0]["views"] * 100)
        pages_rows += f"""
        <tr>
          <td class="rank">{i}</td>
          <td class="path">{p['path']}</td>
          <td class="views-cell">
            <div class="bar-wrap">
              <div class="bar" style="width:{bar_w}%"></div>
              <span>{p['views']:,}</span>
            </div>
          </td>
          <td class="time">{p['avg_time']}</td>
        </tr>"""

    html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Liatris Analytics Dashboard – 2026年4月</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.2/dist/chart.umd.min.js"></script>
  <style>
    :root {{
      --bg: #f8f9fc;
      --card: #ffffff;
      --primary: #4285F4;
      --accent: #34A853;
      --warn: #FBBC05;
      --danger: #EA4335;
      --text: #1a1a2e;
      --muted: #6c757d;
      --border: #e2e8f0;
      --radius: 12px;
      --shadow: 0 2px 12px rgba(0,0,0,.08);
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
           background: var(--bg); color: var(--text); }}
    header {{
      background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
      color: #fff; padding: 20px 32px;
      display: flex; align-items: center; justify-content: space-between;
    }}
    header h1 {{ font-size: 1.3rem; font-weight: 700; letter-spacing: -.5px; }}
    header .period {{ font-size: .85rem; opacity: .7; }}
    .badge {{
      background: rgba(66,133,244,.2); color: #93c5fd;
      border: 1px solid rgba(66,133,244,.3);
      padding: 4px 10px; border-radius: 20px; font-size: .75rem;
    }}
    .note {{
      background: #fff8e1; border-left: 4px solid var(--warn);
      padding: 10px 16px; font-size: .82rem; color: #555;
      margin: 12px 32px 0;
    }}
    main {{ padding: 24px 32px; }}
    .kpi-grid {{
      display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; margin-bottom: 24px;
    }}
    .kpi {{
      background: var(--card); border-radius: var(--radius);
      padding: 20px; box-shadow: var(--shadow);
      border-top: 3px solid var(--primary);
    }}
    .kpi:nth-child(2) {{ border-color: var(--accent); }}
    .kpi:nth-child(3) {{ border-color: var(--warn); }}
    .kpi:nth-child(4) {{ border-color: var(--danger); }}
    .kpi:nth-child(5) {{ border-color: #9C27B0; }}
    .kpi-label {{ font-size: .78rem; color: var(--muted); margin-bottom: 8px; text-transform: uppercase; letter-spacing: .5px; }}
    .kpi-value {{ font-size: 1.8rem; font-weight: 700; line-height: 1; }}
    .kpi-sub   {{ font-size: .75rem; color: var(--muted); margin-top: 4px; }}
    .charts-grid {{
      display: grid; grid-template-columns: 2fr 1fr; gap: 16px; margin-bottom: 24px;
    }}
    .card {{
      background: var(--card); border-radius: var(--radius);
      padding: 20px; box-shadow: var(--shadow);
    }}
    .card h2 {{ font-size: .95rem; font-weight: 600; margin-bottom: 16px; color: var(--text); }}
    .bottom-grid {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 16px;
    }}
    table {{ width: 100%; border-collapse: collapse; font-size: .85rem; }}
    th {{ text-align: left; padding: 8px 10px; color: var(--muted);
         border-bottom: 2px solid var(--border); font-weight: 600; font-size: .75rem; text-transform: uppercase; }}
    td {{ padding: 10px 10px; border-bottom: 1px solid var(--border); }}
    td.rank {{ color: var(--muted); font-size: .8rem; width: 28px; }}
    td.path {{ font-family: monospace; font-size: .82rem; }}
    td.views-cell {{ width: 45%; }}
    .bar-wrap {{ display: flex; align-items: center; gap: 8px; }}
    .bar {{ height: 8px; background: var(--primary); border-radius: 4px; min-width: 4px; }}
    td.time {{ color: var(--muted); font-size: .82rem; text-align: right; }}
    .channel-row {{ display: flex; align-items: center; padding: 10px 0; border-bottom: 1px solid var(--border); gap: 12px; }}
    .channel-dot {{ width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }}
    .channel-name {{ flex: 1; font-size: .85rem; }}
    .channel-sessions {{ font-size: .85rem; font-weight: 600; }}
    .channel-conv {{ font-size: .78rem; color: var(--muted); margin-top: 1px; }}
    footer {{ text-align: center; padding: 20px; font-size: .78rem; color: var(--muted); }}
    @media(max-width:900px){{
      .kpi-grid {{ grid-template-columns: repeat(2,1fr); }}
      .charts-grid,.bottom-grid {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>
<header>
  <div>
    <h1>📊 Liatris Analytics Dashboard</h1>
    <div class="period">2026年4月 月次レポート（自動生成）</div>
  </div>
  <div class="badge">Claude Code 自動生成</div>
</header>
<div class="note">
  ⚠️ このダッシュボードのデータはすべて <strong>フィクション</strong>（generate_dashboard.py によるサンプル生成）です。実際の計測値ではありません。
</div>
<main>
  <div class="kpi-grid">
    <div class="kpi">
      <div class="kpi-label">総セッション</div>
      <div class="kpi-value">{total_sessions:,}</div>
      <div class="kpi-sub">過去30日間</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">ユニークユーザー</div>
      <div class="kpi-value">{total_users:,}</div>
      <div class="kpi-sub">過去30日間</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">平均直帰率</div>
      <div class="kpi-value">{avg_bounce}%</div>
      <div class="kpi-sub">業界平均: 55%</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">平均CVR</div>
      <div class="kpi-value">{avg_conv}%</div>
      <div class="kpi-sub">先月比 +0.4pt</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">推定売上</div>
      <div class="kpi-value">¥{total_revenue:,}</div>
      <div class="kpi-sub">※フィクション値</div>
    </div>
  </div>

  <div class="charts-grid">
    <div class="card">
      <h2>セッション数 / ユーザー数（日別）</h2>
      <canvas id="lineChart" height="120"></canvas>
    </div>
    <div class="card">
      <h2>チャネル別セッション</h2>
      <canvas id="doughnutChart" height="180"></canvas>
    </div>
  </div>

  <div class="bottom-grid">
    <div class="card">
      <h2>上位ページ（ページビュー数）</h2>
      <table>
        <thead><tr><th>#</th><th>ページ</th><th>PV数</th><th>滞在時間</th></tr></thead>
        <tbody>{pages_rows}</tbody>
      </table>
    </div>
    <div class="card">
      <h2>チャネル別詳細</h2>
      {"".join(f'''<div class="channel-row">
        <div class="channel-dot" style="background:{c["color"]}"></div>
        <div class="channel-name">{c["name"]}</div>
        <div>
          <div class="channel-sessions">{c["sessions"]:,}</div>
          <div class="channel-conv">CVR {c["conv_rate"]}%</div>
        </div>
      </div>''' for c in channel_data)}
    </div>
  </div>
</main>
<footer>Generated by Claude Code on {today} · Data is fictional sample · Liatris Analytics Demo</footer>

<script>
const labels   = {labels_json};
const sessions = {sessions_json};
const users    = {users_json};
const convRates= {conv_json};

new Chart(document.getElementById('lineChart'), {{
  type: 'line',
  data: {{
    labels,
    datasets: [
      {{
        label: 'セッション',
        data: sessions,
        borderColor: '#4285F4',
        backgroundColor: 'rgba(66,133,244,.1)',
        fill: true,
        tension: 0.4,
        pointRadius: 2,
      }},
      {{
        label: 'ユーザー',
        data: users,
        borderColor: '#34A853',
        backgroundColor: 'rgba(52,168,83,.1)',
        fill: true,
        tension: 0.4,
        pointRadius: 2,
      }},
    ]
  }},
  options: {{
    responsive: true,
    plugins: {{ legend: {{ position: 'top' }} }},
    scales: {{ y: {{ beginAtZero: false }} }}
  }}
}});

new Chart(document.getElementById('doughnutChart'), {{
  type: 'doughnut',
  data: {{
    labels: {ch_labels},
    datasets: [{{ data: {ch_sessions}, backgroundColor: {ch_colors}, borderWidth: 2 }}]
  }},
  options: {{
    responsive: true,
    plugins: {{
      legend: {{ position: 'bottom', labels: {{ font: {{ size: 11 }} }} }}
    }}
  }}
}});
</script>
</body>
</html>"""
    return html

if __name__ == "__main__":
    start = datetime.now()
    print("GA4風マーケティングダッシュボード生成開始...")
    daily   = generate_sample_ga4_data()
    channels= generate_channel_data()
    pages   = generate_top_pages()
    html    = build_html(daily, channels, pages)

    out = "/tmp/zenn_artifact/index.html"
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)

    elapsed = (datetime.now() - start).total_seconds()
    print(f"完了: {out} ({len(html):,} bytes, {elapsed:.2f}秒)")
    print(f"データ行数: 日別{len(daily)}行, チャネル{len(channels)}種, ページ{len(pages)}件")
