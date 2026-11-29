#!/usr/bin/env python3
"""Build Hao's personal free-resources nav site from the verified 64-item dataset.
Preserves ITEMS/DAILY verbatim from the old wool file; only re-groups, re-brands
and re-skins. Wool becomes ONE group (last), not the theme.
"""
import re, pathlib
SRC = pathlib.Path.home()/"workspace/goals/all-web-wool-deals-collection-website/files/quan-wang-hao-yang-mao-ji-he/quan-wang-hao-yang-mao-ji-he.html"
OUT = pathlib.Path.home()/"workspace/free-resources-nav/index.html"
src = SRC.read_text(encoding="utf-8")

def extract(var):
    m = re.search(r"var "+var+r" = \[(.*?)\];\n", src, re.S)
    assert m, var
    return m.group(1)

items = extract("ITEMS")
daily = extract("DAILY")
assert items.count("{n:") == 64, items.count("{n:")

CATS_JS = """var GROUPS=[
 {k:'ai',t:'免费 AI',d:'国内外大模型、绘画设计工具，打开就能免费用。'},
 {k:'cloud',t:'免费云 · 开发',d:'免费服务器、托管、数据库，个人项目够用的免费层。'},
 {k:'vpn',t:'免费节点 · VPN',d:'只收有独立审计的大厂免费版。'},
 {k:'learn',t:'免费学习 · 工具',d:'免费课程、证书、存储和邮箱。'},
 {k:'wool',t:'羊毛优惠',d:'日常省钱的一个分支，不是本站主题。'}
];
var CATS=[
 {k:'aicn',g:'ai',r:'cn',t:'国内免费 AI',d:'不用翻墙、打开就能用的国产大模型。'},
 {k:'ai',g:'ai',r:'gl',t:'国外免费 AI 对话',d:'海外大模型的免费版额度对比。'},
 {k:'img',g:'ai',r:'gl',t:'AI 绘画 · 设计',d:'免费生图、做海报、做 UI 的工具。'},
 {k:'cloud',g:'cloud',r:'gl',t:'免费云服务器 · VPS',d:'真·永久免费的只有甲骨文和谷歌两家。'},
 {k:'dev',g:'cloud',r:'gl',t:'开发者免费额度',d:'建站、托管、数据库、CI 的免费层。'},
 {k:'vpn',g:'vpn',r:'gl',t:'免费节点 · VPN',d:'只收有独立审计的大厂免费版。'},
 {k:'learn',g:'learn',r:'gl',t:'免费学习 · 证书',d:'真免费带证书的和只能免费旁听的，分清楚再学。'},
 {k:'tool',g:'learn',r:'gl',t:'免费存储 · 邮箱',d:'白送的云存储和加密邮箱。'},
 {k:'shop',g:'wool',r:'cn',t:'电商购物',d:'下单前先过一遍返利和优惠券入口。'},
 {k:'food',g:'wool',r:'cn',t:'外卖餐饮',d:'三家外卖的券包和免费领券口令。'},
 {k:'pay',g:'wool',r:'cn',t:'支付 · 银行',d:'支付宝、微信、云闪付和各家银行的日常立减金。'},
 {k:'life',g:'wool',r:'cn',t:'出行 · 生活 · 国补',d:'火车票、生活缴费、数码国补这类金额大的。'}
];"""

html = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="light dark" />
<meta name="description" content="Hao 的个人免费资源导航：免费 AI、免费云、免费节点、免费学习与工具，羊毛优惠只是其中一个分支。不用登录，不收钱。" />
<link rel="icon" href="data:," />
<title>免费资源导航 · Hao</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;900&display=swap" rel="stylesheet" />
<style>
:root{
  --bg:#f3f5f3; --surface:#fff; --surface2:#e9efe9; --ink:#14211a; --ink2:#4c5b50; --ink3:#849184;
  --line:#dce3dc; --acc:#0f766e; --acc-d:#0b5e57; --acc-soft:#dff0ee; --amber:#a85e00; --amber-soft:#fcefd8;
  --red:#b3372a; --red-soft:#f9e9e6; --blue:#1d5aa8; --blue-soft:#e4eefa;
  --bar:rgba(243,245,243,.93); --shadow:0 1px 2px rgba(18,38,24,.05),0 10px 28px -20px rgba(18,38,24,.28);
}
@media (prefers-color-scheme: dark){
  :root{ --bg:#0d1310; --surface:#151e18; --surface2:#1e2820; --ink:#e9f0ea; --ink2:#a7b7aa; --ink3:#7c8c7f;
  --line:#29352b; --acc:#4ec9b8; --acc-d:#6ad6c8; --acc-soft:#173527; --amber:#f0b35c; --amber-soft:#382a13;
  --red:#f08a7d; --red-soft:#3a201b; --blue:#7fb0ec; --blue-soft:#1a2b44; --bar:rgba(13,19,16,.93);
  --shadow:0 1px 2px rgba(0,0,0,.4),0 10px 28px -20px rgba(0,0,0,.7); }
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Noto Sans SC",system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.55;-webkit-font-smoothing:antialiased}
button,input,select{font:inherit}
a{color:var(--acc)}
.topbar{position:sticky;top:0;z-index:50;background:var(--bar);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.topbar-in{max-width:1280px;margin:0 auto;padding:10px 16px;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.brand{display:flex;align-items:baseline;gap:9px;white-space:nowrap}
.brand h1{font-size:19px;font-weight:900;margin:0}
.brand h1 em{font-style:normal;color:var(--acc)}
.brand span{font-size:12px;color:var(--ink3);white-space:nowrap}
.search{flex:1 1 220px;display:flex;align-items:center;gap:8px;background:var(--surface);border:1.5px solid var(--line);border-radius:10px;padding:0 6px 0 13px}
.search:focus-within{border-color:var(--acc);box-shadow:0 0 0 3px var(--acc-soft)}
.search svg{flex:none;color:var(--ink3)}
.search input{flex:1;min-width:0;border:0;background:transparent;color:var(--ink);font-size:14.5px;padding:9px 0;outline:none}
.search input::placeholder{color:var(--ink3)}
.search kbd{flex:none;font-size:11px;color:var(--ink3);border:1px solid var(--line);border-bottom-width:2px;border-radius:5px;padding:0 5px;background:var(--surface2)}
.clearbtn{flex:none;border:0;background:var(--surface2);color:var(--ink2);border-radius:7px;padding:5px 11px;font-size:13px;cursor:pointer;display:none;min-height:30px}
.seg{flex:none;display:flex;background:var(--surface2);border-radius:10px;padding:3px;gap:2px}
.seg button{border:0;background:transparent;color:var(--ink2);border-radius:8px;padding:6px 13px;font-size:13.5px;font-weight:700;cursor:pointer;min-height:32px}
.seg button[aria-pressed="true"]{background:var(--surface);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.14)}
.viewseg{display:flex;background:var(--surface2);border-radius:10px;padding:3px;gap:2px}
.viewseg button{border:0;background:transparent;color:var(--ink2);border-radius:8px;padding:6px 10px;font-size:13px;font-weight:700;cursor:pointer;min-height:32px}
.viewseg button[aria-pressed="true"]{background:var(--surface);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.14)}
.hero{max-width:1280px;margin:0 auto;padding:20px 16px 0}
.hero h2{font-size:24px;font-weight:900;margin:0 0 6px}
.hero p{margin:0;font-size:14px;color:var(--ink2);max-width:760px}
.hero .stats{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.hero .stat{font-size:12.5px;font-weight:700;background:var(--surface);border:1px solid var(--line);border-radius:99px;padding:5px 12px;color:var(--ink2)}
.hero .stat b{color:var(--acc)}
.layout{max-width:1280px;margin:0 auto;padding:16px 16px 8px;display:grid;grid-template-columns:216px minmax(0,1fr);gap:26px;align-items:start}
.side{position:sticky;top:76px}
.side h2{font-size:12px;letter-spacing:.08em;color:var(--ink3);margin:2px 0 8px;font-weight:700}
.navlist{display:flex;flex-direction:column;gap:2px}
.navitem{display:flex;align-items:center;gap:8px;width:100%;text-align:left;border:0;background:transparent;color:var(--ink2);border-radius:9px;padding:8px 10px;font-size:14px;cursor:pointer;min-height:38px}
.navitem:hover{background:var(--surface2);color:var(--ink)}
.navitem[aria-pressed="true"]{background:var(--acc-soft);color:var(--acc);font-weight:700}
.navitem .n{flex:1;min-width:0}
.navitem .c{font-size:12px;color:var(--ink3);background:var(--surface2);border-radius:99px;padding:0 7px;line-height:1.7}
.navitem[aria-pressed="true"] .c{background:var(--surface);color:var(--acc)}
.side .tip{margin-top:18px;background:var(--amber-soft);border-radius:10px;padding:11px 12px;font-size:12.5px;color:var(--ink2);line-height:1.6}
.side .tip b{color:var(--ink);display:block;font-size:13px;margin-bottom:2px}
.subcats{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 14px}
.subcats button{border:1px solid var(--line);background:var(--surface);color:var(--ink2);border-radius:99px;padding:6px 13px;font-size:13px;font-weight:700;cursor:pointer;min-height:34px}
.subcats button[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:#fff}
.daily{display:flex;align-items:center;gap:10px;margin:0 0 16px}
.daily .dl{flex:none;font-size:13px;font-weight:900;background:var(--ink);color:var(--bg);border-radius:8px;padding:7px 11px}
.daily .track{display:flex;gap:8px;overflow-x:auto;padding:2px 2px 6px;scrollbar-width:thin;-webkit-overflow-scrolling:touch}
.dchip{flex:none;display:flex;flex-direction:column;gap:0;border:1px solid var(--line);background:var(--surface);border-radius:10px;padding:7px 12px;cursor:pointer;text-align:left;min-height:44px}
.dchip b{font-size:13px;line-height:1.35;color:var(--ink)}
.dchip span{font-size:11.5px;color:var(--ink3);line-height:1.35}
.resultbar{position:sticky;top:57px;z-index:40;background:var(--bar);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);margin:0 -16px 12px;padding:8px 16px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.resultline{font-size:13px;color:var(--ink3);margin:0;flex:1}
.resultline b{color:var(--ink)}
.chip{font-size:12.5px;font-weight:700;background:var(--acc-soft);color:var(--acc);border-radius:99px;padding:4px 10px;border:0;cursor:pointer}
.chip.clear{background:var(--surface2);color:var(--ink2)}
section.grp{margin:0 0 30px;scroll-margin-top:110px}
.grp-head{border-top:3px solid var(--acc);padding-top:12px;margin:0 0 14px}
.grp-head.wool{border-color:var(--amber)}
.grp-head h2{font-size:20px;font-weight:900;margin:0}
.grp-head p{font-size:13px;color:var(--ink2);margin:4px 0 0}
section.cat{margin:0 0 22px;scroll-margin-top:110px}
.sec-head{display:flex;align-items:baseline;gap:10px;margin:0 0 12px}
.sec-head h3{font-size:17px;font-weight:900;margin:0}
.sec-head .cnt{font-size:12.5px;color:var(--ink3)}
.sec-head .desc{font-size:13px;color:var(--ink2);margin:0;flex:1;text-align:right}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}
.list .grid{grid-template-columns:minmax(0,1fr)}
.card{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:15px 16px 13px;display:flex;flex-direction:column;gap:7px;box-shadow:var(--shadow)}
.card:hover{border-color:var(--acc)}
.card .head{display:flex;align-items:flex-start;gap:10px}
.avatar{flex:none;width:36px;height:36px;border-radius:10px;background:var(--acc-soft);color:var(--acc);font-weight:900;font-size:16px;display:flex;align-items:center;justify-content:center}
.card h3{font-size:15.5px;line-height:1.4;margin:1px 0 0;font-weight:900;overflow-wrap:anywhere}
.badges{display:flex;gap:5px;flex-wrap:wrap;margin-left:46px;margin-top:-4px}
.badge{font-size:11px;font-weight:700;border-radius:5px;padding:1px 7px;line-height:1.6;white-space:nowrap}
.b-cn{background:var(--red-soft);color:var(--red)} .b-gl{background:var(--blue-soft);color:var(--blue)}
.b-free{background:var(--acc-soft);color:var(--acc)} .b-cheap{background:var(--amber-soft);color:var(--amber)} .b-quota{background:var(--surface2);color:var(--ink2)}
.card p.get{margin:0;font-size:13.5px;line-height:1.65;color:var(--ink);overflow-wrap:anywhere}
.card p.how{margin:0;font-size:12.5px;line-height:1.6;color:var(--ink2);overflow-wrap:anywhere}
.card p.how b{color:var(--ink)}
.card .foot{margin-top:auto;padding-top:8px;border-top:1px dashed var(--line);display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.golink{display:inline-flex;align-items:center;gap:4px;font-weight:700;font-size:13.5px;text-decoration:none;background:var(--acc);color:#fff;border-radius:8px;padding:7px 14px;min-height:34px}
.golink:hover{background:var(--acc-d)}
@media (prefers-color-scheme: dark){.golink{color:#0b120d}}
.domain{font-size:12px;color:var(--ink3);font-family:ui-monospace,Menlo,Consolas,monospace;overflow-wrap:anywhere}
.appnote{font-size:12.5px;color:var(--ink2);font-weight:700}
.copybtn{border:1px solid var(--line);background:var(--surface);color:var(--ink2);border-radius:8px;padding:6px 10px;font-size:12.5px;cursor:pointer;min-height:32px}
.empty{display:none;text-align:center;padding:56px 16px;color:var(--ink2)}
.empty b{display:block;font-size:17px;color:var(--ink);margin-bottom:6px}
.empty button{margin-top:12px;border:1.5px solid var(--acc);background:transparent;color:var(--acc);border-radius:9px;padding:8px 18px;font-weight:700;cursor:pointer;min-height:38px}
.more{max-width:1280px;margin:6px auto 0;padding:0 16px}
details.fold{background:var(--surface);border:1px solid var(--line);border-radius:12px;margin-bottom:12px;box-shadow:var(--shadow)}
details.fold summary{cursor:pointer;font-weight:900;font-size:15px;padding:14px 18px;list-style:none;display:flex;justify-content:space-between;align-items:center;min-height:48px}
details.fold summary::-webkit-details-marker{display:none}
details.fold summary::after{content:"展开";font-size:12.5px;font-weight:700;color:var(--acc)}
details.fold[open ] summary::after{content:"收起"}
.fold .body{padding:0 18px 16px;font-size:13.5px;color:var(--ink2)}
.fold ul{margin:0;padding-left:19px;display:grid;gap:6px}
.fold ul b{color:var(--ink)}
.fold li a{overflow-wrap:anywhere}
footer{max-width:1280px;margin:0 auto;padding:8px 16px 90px;color:var(--ink3);font-size:12.5px}
#toTop{position:fixed;right:16px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:60;width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:var(--surface);color:var(--ink);box-shadow:var(--shadow);cursor:pointer;font-size:17px;display:none;align-items:center;justify-content:center}
#toTop.show{display:flex}
@media (max-width:820px){
  .layout{grid-template-columns:minmax(0,1fr);gap:0;padding-top:12px}
  .side{position:static;margin-bottom:14px}
  .side h2,.side .tip{display:none}
  .navlist{flex-direction:row;overflow-x:auto;padding:2px 2px 6px;scrollbar-width:thin;-webkit-overflow-scrolling:touch}
  .navitem{flex:none;width:auto;padding:7px 13px;border:1px solid var(--line);background:var(--surface);border-radius:99px;min-height:36px}
  .navitem .c{display:none}
  .navitem[aria-pressed="true"]{border-color:var(--acc)}
  .brand span{display:none}
  .brand h1{font-size:17px}
  .hero h2{font-size:20px}
  .seg button{padding:6px 10px}
  .search kbd{display:none}
  .sec-head .desc{display:none}
  .grid{grid-template-columns:minmax(0,1fr)}
  .daily{flex-direction:column;align-items:stretch;gap:6px}
  .daily .dl{align-self:flex-start}
  .resultbar{top:54px}
}
@media (prefers-reduced-motion: reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-in">
    <div class="brand"><h1>免费资源<em>导航</em></h1><span>Hao · takhao666.ggff.net</span></div>
    <label class="search">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg>
      <input id="q" type="search" placeholder="搜 DeepSeek / 免费 VPS / 外卖券 / 免费课程…" autocomplete="off" />
      <button class="clearbtn" id="clearBtn" type="button">清除</button>
      <kbd>/</kbd>
    </label>
    <div class="seg" role="group" aria-label="按地区筛选">
      <button type="button" id="tabAll" aria-pressed="true">全部</button>
      <button type="button" id="tabCn" aria-pressed="false">国内</button>
      <button type="button" id="tabGl" aria-pressed="false">国外</button>
    </div>
    <div class="viewseg" role="group" aria-label="视图切换">
      <button type="button" id="viewGrid" aria-pressed="true">网格</button>
      <button type="button" id="viewList" aria-pressed="false">列表</button>
    </div>
  </div>
</header>
<div class="hero">
  <h2>公开免费资源，一个站找全</h2>
  <p>免费 AI、免费云服务器、免费节点、免费学习与工具，都在这里。羊毛优惠只是其中一个分支。所有条目只做公开资源的整理导航，不用登录，不收钱，不收集账号信息。</p>
  <div class="stats" id="heroStats"></div>
</div>
<div class="layout">
  <aside class="side">
    <h2>分类</h2>
    <nav class="navlist" id="navList" aria-label="按分类筛选"></nav>
    <div class="tip"><b>先看避坑</b>免费 VPN 只用大厂的；立减金 3–30 天过期，领了尽快用；凡是要交钱、报验证码才能领券的，全是骗局。完整提醒在页面底部展开看。</div>
  </aside>
  <main id="mainEl">
    <div class="daily">
      <span class="dl">今日顺手领</span>
      <div class="track" id="dailyTrack"></div>
    </div>
    <div class="resultbar">
      <p class="resultline" id="resultLine" aria-live="polite"></p>
      <span id="activeChips"></span>
    </div>
    <div class="subcats" id="subCats"></div>
    <div id="sections"></div>
    <div class="empty" id="emptyState">
      <b>没找到匹配的条目</b>
      换个关键词试试，比如「AI」「券」「节点」「免费」。
      <br /><button type="button" id="resetBtn">清除全部筛选</button>
    </div>
  </main>
</div>
<div class="more">
  <details class="fold">
    <summary>避坑提醒（重要）</summary>
    <div class="body"><ul>
      <li><b>免费 VPN 只用大厂的：</b>市面上大量不知名免费 VPN 存在泄漏数据、转卖带宽的问题。只用 Proton、Windscribe、Cloudflare WARP 这类有独立审计、靠付费用户养免费版的；来路不明的「免费节点订阅」不要用来登录银行、支付类账号。</li>
      <li><b>立减金领了就尽快用：</b>微信/支付宝立减金有效期通常只有 3–30 天，过期直接作废；云闪付 62VIP 的每月 6 元券要手动领、当月用。</li>
      <li><b>免费云服务器有回收规则：</b>甲骨文 Always Free 闲置可能被回收，重要数据自己备份；注册都要绑卡验证，选区域时想清楚，主区域选定后不能改。</li>
      <li><b>「免费额度」不等于无限免单：</b>AWS 新账号是 $200 额度、6 个月到期，超额会真实扣费，注册后第一件事是设账单提醒；Vercel Hobby 免费版只许个人非商用。</li>
      <li><b>凡是要你交钱、报密码验证码才能「领券」的，全是骗局。</b>正规优惠只走各 App 内的官方入口。</li>
    </ul></div>
  </details>
  <details class="fold">
    <summary>数据来源与时效</summary>
    <div class="body">
      <p style="margin-top:0">免费额度与活动规则于 2026 年 11 月核验，平台随时可能调整，请以各官方页面 / App 内实际显示为准。</p>
      <ul>
        <li>免费 AI 对比：<a href="https://ai4chat.co/free-ai-models" target="_blank" rel="noopener">ai4chat.co/free-ai-models</a>、<a href="https://universaldigitalassistant.com/guides/free-ai-assistants-compared/" target="_blank" rel="noopener">universaldigitalassistant.com</a></li>
        <li>国内 AI：<a href="https://www.91yun.co/archives/77509" target="_blank" rel="noopener">91yun.co 国内免费 AI 大全</a></li>
        <li>外卖 / 支付羊毛总表：<a href="https://www.acmefree.com/posts/food-delivery-savings-guide-2026/" target="_blank" rel="noopener">AcmeFree 外卖总表</a>、<a href="https://acmefree.com/posts/payment-app-daily-perks-2026/" target="_blank" rel="noopener">AcmeFree 支付总表</a></li>
        <li>免费 VPN：<a href="https://unstore.io/discover/best-free-vpn-alternatives/" target="_blank" rel="noopener">unstore.io 免费 VPN 对比</a></li>
        <li>免费云服务器：<a href="https://klymentiev.com/blog/free-vps" target="_blank" rel="noopener">klymentiev.com Free VPS 对比</a>、<a href="https://www.oracle.com/uk/cloud/free/" target="_blank" rel="noopener">Oracle Cloud Free Tier 官方</a></li>
        <li>开发者免费额度：<a href="https://kurums.com/free-developer-tools-hosting/?v=653f5ac96a69" target="_blank" rel="noopener">kurums.com 免费额度对比</a></li>
      </ul>
    </div>
  </details>
</div>
<footer>本页只做公开免费资源的整理导航，不收集任何账号信息。涉及绑卡、注册的免费服务，请自行判断后使用。内容核验于 2026 年 11 月。</footer>
<button id="toTop" type="button" aria-label="回到顶部">↑</button>
<script>
__CATS__
var ITEMS=[__ITEMS__];
var DAILY=[__DAILY__];
var state={region:'all',group:'all',cat:'all',q:'',view:'grid'};
var sectionsEl=document.getElementById('sections');
var navEl=document.getElementById('navList');
var emptyEl=document.getElementById('emptyState');
var resultLine=document.getElementById('resultLine');
var mainEl=document.getElementById('mainEl');
document.getElementById('heroStats').innerHTML='<span class="stat"><b>'+ITEMS.length+'</b> 条资源</span><span class="stat"><b>'+GROUPS.length+'</b> 大类 · '+CATS.length+' 小类</span><span class="stat">2026-11 核验</span><span class="stat">不用登录</span>';
function catOf(k){for(var i=0;i<CATS.length;i++) if(CATS[i].k===k) return CATS[i]; return null;}
function groupOf(k){for(var i=0;i<GROUPS.length;i++) if(GROUPS[i].k===k) return GROUPS[i]; return null;}
function badge(region,f){
  var rb=region==='cn'?'<span class="badge b-cn">国内</span>':'<span class="badge b-gl">国外</span>';
  var fb=(f==='完全免费'||f==='免费使用'||f==='免费看')?'<span class="badge b-free">'+f+'</span>':(f==='低价回本'||f==='低价')?'<span class="badge b-cheap">'+f+'</span>':'<span class="badge b-quota">'+f+'</span>';
  return rb+fb;
}
function matches(it){
  if(state.q){var hay=(it.n+' '+it.get+' '+(it.tags||'')).toLowerCase(); if(hay.indexOf(state.q.toLowerCase())===-1) return false;}
  if(state.region!=='all'&&it.r!==state.region) return false;
  if(state.cat!=='all'&&it.c!==state.cat) return false;
  if(state.group!=='all'){var c=catOf(it.c); if(!c||c.g!==state.group) return false;}
  return true;
}
function cardHTML(it){
  var foot;
  if(it.url){ foot='<a class="golink" href="'+it.url+'" target="_blank" rel="noopener">'+(it.ul||'去领取')+' →</a>'+(it.dom?'<span class="domain">'+it.dom+'</span>':'')+'<button class="copybtn" type="button" data-url="'+it.url+'">复制链接</button>'; }
  else { foot='<span class="appnote">在对应 App 内领取，无需打开网页</span>'; }
  return '<article class="card"><div class="head"><span class="avatar" aria-hidden="true">'+it.n.charAt(0)+'</span><h3>'+it.n+'</h3></div><div class="badges">'+badge(it.r,it.f)+'</div><p class="get">'+it.get+'</p><p class="how">'+it.how+'</p><div class="foot">'+foot+'</div></article>';
}
function render(){
  var filtering=state.group!=='all'||state.cat!=='all'||state.q!==''||state.region!=='all';
  var html='',totalShown=0;
  if(filtering){
    var list=ITEMS.filter(matches);
    totalShown=list.length;
    if(list.length) html='<div class="grid">'+list.map(cardHTML).join('')+'</div>';
  } else {
    GROUPS.forEach(function(g){
      var cats=CATS.filter(function(c){return c.g===g.k;});
      var ghtml='';
      cats.forEach(function(cat){
        var list=ITEMS.filter(function(it){return it.c===cat.k;});
        if(!list.length) return;
        totalShown+=list.length;
        ghtml+='<section class="cat" id="cat-'+cat.k+'"><div class="sec-head"><h3>'+cat.t+'</h3><span class="cnt">'+list.length+' 条</span><p class="desc">'+cat.d+'</p></div><div class="grid">'+list.map(cardHTML).join('')+'</div></section>';
      });
      if(ghtml) html+='<section class="grp"><div class="grp-head'+(g.k==='wool'?' wool':'')+'"><h2>'+g.t+'</h2><p>'+g.d+'</p></div>'+ghtml+'</section>';
    });
  }
  sectionsEl.innerHTML=html;
  emptyEl.style.display=totalShown?'none':'block';
  resultLine.innerHTML='显示 <b>'+totalShown+'</b> / '+ITEMS.length+' 条'+(state.q?' · 关键词「'+state.q+'」':'')+(state.region==='cn'?' · 只看国内':state.region==='gl'?' · 只看国外':'')+(state.group!=='all'?' · '+(groupOf(state.group)||{}).t:'')+(state.cat!=='all'?' · '+(catOf(state.cat)||{}).t:'');
  var chips='';
  if(state.group!=='all') chips+='<button class="chip" type="button" data-clear="group">'+(groupOf(state.group)||{}).t+' ×</button>';
  if(state.cat!=='all') chips+='<button class="chip" type="button" data-clear="cat">'+(catOf(state.cat)||{}).t+' ×</button>';
  if(state.q) chips+='<button class="chip" type="button" data-clear="q">「'+state.q+'」 ×</button>';
  if(filtering) chips+='<button class="chip clear" type="button" data-clear="all">清除全部</button>';
  document.getElementById('activeChips').innerHTML=chips;
  var cs=document.querySelectorAll('#activeChips .chip');
  for(var i=0;i<cs.length;i++) cs[i].addEventListener('click',function(){var k=this.getAttribute('data-clear'); if(k==='group'){state.group='all';state.cat='all';} if(k==='cat') state.cat='all'; if(k==='q'){state.q='';document.getElementById('q').value='';document.getElementById('clearBtn').style.display='none';} if(k==='all') resetAll(); renderNav(); renderSub(); render();});
  var cps=document.querySelectorAll('.copybtn');
  for(var j=0;j<cps.length;j++) cps[j].addEventListener('click',function(){var u=this.getAttribute('data-url'); var b=this; if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(function(){b.textContent='已复制'; setTimeout(function(){b.textContent='复制链接';},1200);});} else {b.textContent=u;}});
  mainEl.classList.toggle('list', state.view==='list');
}
function renderNav(){
  var html='<button class="navitem" type="button" data-group="all" aria-pressed="'+(state.group==='all')+'"><span class="n">全部</span><span class="c">'+ITEMS.filter(function(it){return state.region==='all'||it.r===state.region;}).length+'</span></button>';
  GROUPS.forEach(function(g){
    var n=ITEMS.filter(function(it){var c=catOf(it.c); return c&&c.g===g.k&&(state.region==='all'||it.r===state.region);}).length;
    html+='<button class="navitem" type="button" data-group="'+g.k+'" aria-pressed="'+(state.group===g.k)+'"><span class="n">'+g.t+'</span><span class="c">'+n+'</span></button>';
  });
  navEl.innerHTML=html;
  var btns=navEl.querySelectorAll('.navitem');
  for(var i=0;i<btns.length;i++) btns[i].addEventListener('click',function(){state.group=this.getAttribute('data-group'); state.cat='all'; renderNav(); renderSub(); render(); window.scrollTo({top:0,behavior:'smooth'});});
}
function renderSub(){
  var el=document.getElementById('subCats');
  if(state.group==='all'){el.innerHTML=''; return;}
  var cats=CATS.filter(function(c){return c.g===state.group;});
  var html='<button type="button" data-cat="all" aria-pressed="'+(state.cat==='all')+'">全部小类</button>';
  cats.forEach(function(c){var n=ITEMS.filter(function(it){return it.c===c.k;}).length; html+='<button type="button" data-cat="'+c.k+'" aria-pressed="'+(state.cat===c.k)+'">'+c.t+' ('+n+')</button>';});
  el.innerHTML=html;
  var bs=el.querySelectorAll('button');
  for(var i=0;i<bs.length;i++) bs[i].addEventListener('click',function(){state.cat=this.getAttribute('data-cat'); renderSub(); render();});
}
function setRegion(r){state.region=r; state.group='all'; state.cat='all'; document.getElementById('tabAll').setAttribute('aria-pressed',r==='all'); document.getElementById('tabCn').setAttribute('aria-pressed',r==='cn'); document.getElementById('tabGl').setAttribute('aria-pressed',r==='gl'); renderNav(); renderSub(); render();}
document.getElementById('tabAll').addEventListener('click',function(){setRegion('all');});
document.getElementById('tabCn').addEventListener('click',function(){setRegion('cn');});
document.getElementById('tabGl').addEventListener('click',function(){setRegion('gl');});
function setView(v){state.view=v; document.getElementById('viewGrid').setAttribute('aria-pressed',v==='grid'); document.getElementById('viewList').setAttribute('aria-pressed',v==='list'); render();}
document.getElementById('viewGrid').addEventListener('click',function(){setView('grid');});
document.getElementById('viewList').addEventListener('click',function(){setView('list');});
var qInput=document.getElementById('q');
var clearBtn=document.getElementById('clearBtn');
qInput.addEventListener('input',function(){state.q=this.value.trim(); clearBtn.style.display=state.q?'block':'none'; render();});
function resetAll(){qInput.value=''; state.q=''; clearBtn.style.display='none'; setRegion('all');}
clearBtn.addEventListener('click',function(){qInput.value=''; state.q=''; clearBtn.style.display='none'; render(); qInput.focus();});
document.getElementById('resetBtn').addEventListener('click',resetAll);
document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==qInput){e.preventDefault(); qInput.focus();}});
var dailyEl=document.getElementById('dailyTrack');
dailyEl.innerHTML=DAILY.map(function(d){return '<button class="dchip" type="button" data-q="'+d.q+'"><b>'+d.t+'</b><span>'+d.s+'</span></button>';}).join('');
var dchips=dailyEl.querySelectorAll('.dchip');
for(var j=0;j<dchips.length;j++) dchips[j].addEventListener('click',function(){qInput.value=this.getAttribute('data-q'); state.q=qInput.value.trim(); clearBtn.style.display='block'; render(); document.getElementById('sections').scrollIntoView({behavior:'smooth',block:'start'});});
var toTop=document.getElementById('toTop');
window.addEventListener('scroll',function(){toTop.classList.toggle('show',window.scrollY>700);},{passive:true});
toTop.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
renderNav(); renderSub(); render();
</script>
</body>
</html>
"""

out = html.replace("__CATS__", CATS_JS).replace("__ITEMS__", items).replace("__DAILY__", daily)
OUT.write_text(out, encoding="utf-8")
print("wrote", OUT, len(out))
print("items", out.count("{n:"))
print("groups wool last?", out.find("羊毛优惠"))
