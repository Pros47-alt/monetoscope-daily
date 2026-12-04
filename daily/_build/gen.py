import os, sys, json

OUT = sys.argv[1]          # output dir
PREVIEW = len(sys.argv) > 2 and sys.argv[2] == "preview"
BASE_CSS = open(os.path.join(os.path.dirname(__file__), "base.css")).read()

NAV = [("/", "Current issue"), ("/issues", "Archive"), ("/daily/markets/", "Markets"),
       ("/daily/wisdom/", "Daily wisdom"), ("/daily/africa/", "Africa"), ("/#method", "Sources")]

PAGE_CSS = """
.page{padding-top:clamp(32px,6vw,72px);padding-bottom:64px}
.dek{color:var(--ink-soft);font-size:1.15rem}
.dateline{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;margin:8px 0 28px}
.grid{display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.block{border-top:1.5px solid var(--ink);padding-top:16px}
.block h3{margin-bottom:.4em}
.block ul{margin:0;padding-left:1.1em}.block li{margin-bottom:.55em;max-width:68ch}
table.board{width:100%;border-collapse:collapse;font-size:.92rem}
.board th,.board td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:right}
.board th:first-child,.board td:first-child{text-align:left}
.board thead th{border-bottom:1.5px solid var(--ink);font-weight:500;color:var(--ink-soft);font-size:.78rem;text-transform:uppercase;letter-spacing:.06em}
.up{color:var(--ledger-green)}.down{color:var(--rust)}
.sources{font-size:.85rem}.sources li{margin-bottom:.35em}
.disclaimer{margin-top:40px}
.tv{margin:12px 0 0;min-height:80px}
.jump{display:flex;flex-wrap:wrap;gap:8px 18px;margin:4px 0 16px;font-family:var(--font-mono);font-size:.82rem}.jump a{text-decoration:none;color:var(--ink);border-bottom:1px solid var(--line)}.jump a:hover{color:var(--rust)}
.news{list-style:none;margin:0;padding:0;border-top:1.5px solid var(--ink)}
.news li{display:grid;grid-template-columns:150px 1fr;gap:6px 24px;padding:22px 0;border-bottom:1px solid var(--line)}
.news h3{margin:0 0 .35em}.news p{margin:0 0 .5em}
@media (width<=640px){.news li{grid-template-columns:1fr}}
.verse{font-family:var(--font-display);font-size:clamp(1.4rem,3vw,2rem);line-height:1.3;margin:0 0 .3em;max-width:34ch}
.ref{font-family:var(--font-mono);color:var(--brass-ink);font-size:.9rem;margin-bottom:24px}
.reflection p,.reflection li{font-size:1.1rem}.reflection ul{padding-left:1.4em;margin:0 0 1em}.reflection li{margin-bottom:.5em;max-width:66ch}.reflection h3{margin-top:1.4em}
.byline{font-family:var(--font-mono);font-size:.85rem;color:var(--ink-soft);margin-top:20px}
.placeholder{border:1.5px dashed var(--rust);padding:12px 14px;color:var(--rust);font-family:var(--font-mono);font-size:.88rem}
.past{list-style:none;margin:0;padding:0;border-top:1.5px solid var(--ink)}
.past li{border-bottom:1px solid var(--line);padding:14px 0;display:grid;grid-template-columns:140px 1fr;gap:4px 20px}
.past button{all:unset;cursor:pointer;font-family:var(--font-display);font-weight:600;font-size:1.15rem;color:var(--ink)}
.past button:hover{color:var(--rust)}
"""

def head(title, desc):
    css = (f"<style>{BASE_CSS}</style>" if PREVIEW
           else '<link rel="stylesheet" href="/_astro/BaseLayout.DZcN5ekL.css">')
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Monetoscope · {title}</title><meta name="description" content="{desc}">'
            f'<link rel="icon" href="/favicon.svg" type="image/svg+xml">{css}<style>{PAGE_CSS}</style></head>')

def masthead(current):
    items = "".join(
        f'<li data-astro-cid-v3lsk6py><a href="{h}"{" aria-current=\"page\"" if h == current else ""} data-astro-cid-v3lsk6py>{l}</a></li>'
        for h, l in NAV)
    return ('<body><a class="skip" href="#main">Skip to content</a>'
            '<header class="masthead" data-astro-cid-v3lsk6py><div class="wrap bar" data-astro-cid-v3lsk6py>'
            '<a class="wordmark" href="/" data-astro-cid-v3lsk6py>Monetoscope</a>'
            f'<nav aria-label="Main" data-astro-cid-v3lsk6py><ul data-astro-cid-v3lsk6py>{items}</ul></nav>'
            '</div></header>')

FOOT = ('<footer class="site-footer" data-astro-cid-z4jru4n3><div class="wrap" data-astro-cid-z4jru4n3>'
        '<p class="mono" data-astro-cid-z4jru4n3>Monetoscope · What your money actually meant.</p>'
        '<p class="meta" data-astro-cid-z4jru4n3>Nothing on this site is investment advice. '
        '<a href="/#method" data-astro-cid-z4jru4n3>Method and sources</a></p></div></footer></body></html>')

def write(path, html):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html)

def tv(widget, cfg):
    return (f'<div class="tradingview-widget-container tv"><div class="tradingview-widget-container__widget"></div>'
            f'<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-{widget}.js" async>'
            f'{json.dumps(cfg)}</script></div>')

# ---------------- Markets ----------------
tape = tv("ticker-tape", {"symbols": [
    {"proName": "FOREXCOM:SPXUSD", "title": "S&P 500"},
    {"proName": "FOREXCOM:NSXUSD", "title": "Nasdaq 100"},
    {"proName": "FOREXCOM:DJI", "title": "Dow 30"},
    {"proName": "CME_MINI:ES1!", "title": "S&P futures"},
    {"proName": "CME_MINI:NQ1!", "title": "Nasdaq futures"},
    {"proName": "AMEX:SPY", "title": "SPY"},
    {"proName": "NASDAQ:QQQ", "title": "QQQ"},
    {"proName": "BITSTAMP:BTCUSD", "title": "Bitcoin"},
    {"proName": "BITSTAMP:ETHUSD", "title": "Ether"},
    {"proName": "TVC:GOLD", "title": "Gold"},
    {"proName": "TVC:USOIL", "title": "WTI crude"},
    {"proName": "FX_IDC:EURUSD", "title": "EUR/USD"}],
    "showSymbolLogo": False, "colorTheme": "light", "isTransparent": True,
    "displayMode": "adaptive", "locale": "en"})

def S(s, d): return {"s": s, "d": d}
OV = {"colorTheme": "light", "dateRange": "1D", "showChart": True, "locale": "en",
      "isTransparent": True, "width": "100%", "height": 560, "plotLineColorGrowing": "#1b3a2b",
      "plotLineColorFalling": "#8c3b2e", "showSymbolLogo": False, "showFloatingTooltip": True}
def overview_widget(tabs): return tv("market-overview", dict(OV, tabs=[{"title": t, "symbols": [S(*x) for x in sy]} for t, sy in tabs]))

overview_stocks = overview_widget([
    ("US", [("FOREXCOM:SPXUSD","S&P 500"),("FOREXCOM:NSXUSD","Nasdaq 100"),("FOREXCOM:DJI","Dow 30"),("CAPITALCOM:US2000","Russell 2000"),("TVC:VIX","VIX volatility")]),
    ("Europe", [("INDEX:SX5E","Euro Stoxx 50"),("INDEX:DEU40","Germany DAX"),("FOREXCOM:UKXGBP","UK FTSE 100"),("INDEX:CAC40","France CAC 40"),("INDEX:IBEX35","Spain IBEX 35"),("INDEX:SMI","Swiss SMI")]),
    ("Asia-Pacific", [("INDEX:NKY","Japan Nikkei 225"),("INDEX:HSI","Hong Kong Hang Seng"),("SSE:000001","Shanghai Composite"),("NSE:NIFTY","India Nifty 50"),("ASX:XJO","Australia ASX 200"),("KRX:KOSPI","Korea KOSPI")]),
    ("Africa & EM", [("JSE:J200","South Africa Top 40"),("EGX:EGX30","Egypt EGX 30"),("BMFBOVESPA:IBOV","Brazil Bovespa"),("BMV:ME","Mexico IPC"),("AMEX:EEM","Emerging markets ETF"),("AMEX:AFK","Africa ETF")]),
    ("Sectors", [("AMEX:XLK","Technology"),("AMEX:XLF","Financials"),("AMEX:XLE","Energy"),("AMEX:XLV","Health care"),("AMEX:XLI","Industrials"),("AMEX:XLY","Consumer discretionary"),("AMEX:XLP","Consumer staples"),("AMEX:XLU","Utilities")]),
])
overview_assets = overview_widget([
    ("Futures", [("CME_MINI:ES1!","E-mini S&P 500"),("CME_MINI:NQ1!","E-mini Nasdaq 100"),("CBOT_MINI:YM1!","E-mini Dow"),("CME_MINI:RTY1!","E-mini Russell 2000"),("CBOT:ZN1!","10-year T-note"),("CBOT:ZB1!","30-year T-bond"),("CME:6E1!","Euro FX")]),
    ("Energy", [("NYMEX:CL1!","WTI crude oil"),("TVC:UKOIL","Brent crude"),("NYMEX:NG1!","Natural gas"),("NYMEX:RB1!","Gasoline"),("NYMEX:HO1!","Heating oil")]),
    ("Metals", [("COMEX:GC1!","Gold"),("COMEX:SI1!","Silver"),("COMEX:HG1!","Copper"),("NYMEX:PL1!","Platinum"),("NYMEX:PA1!","Palladium")]),
    ("Agriculture", [("CBOT:ZC1!","Corn"),("CBOT:ZW1!","Wheat"),("CBOT:ZS1!","Soybeans"),("ICEUS:KC1!","Coffee"),("ICEUS:CC1!","Cocoa"),("ICEUS:SB1!","Sugar"),("ICEUS:CT1!","Cotton")]),
    ("Bonds", [("TVC:US02Y","US 2-year yield"),("TVC:US10Y","US 10-year yield"),("TVC:US30Y","US 30-year yield"),("TVC:DE10Y","Germany 10-year"),("TVC:GB10Y","UK 10-year"),("TVC:JP10Y","Japan 10-year")]),
    ("ETFs", [("AMEX:SPY","SPDR S&P 500"),("NASDAQ:QQQ","Invesco QQQ"),("AMEX:IWM","iShares Russell 2000"),("AMEX:DIA","SPDR Dow"),("AMEX:GLD","SPDR Gold"),("NASDAQ:TLT","iShares 20+ Yr Treasury"),("AMEX:HYG","High-yield bonds"),("AMEX:VNQ","Real estate")]),
])
overview_fx = overview_widget([
    ("Crypto", [("BITSTAMP:BTCUSD","Bitcoin"),("BITSTAMP:ETHUSD","Ether"),("COINBASE:SOLUSD","Solana"),("BITSTAMP:XRPUSD","XRP"),("BINANCE:BNBUSDT","BNB"),("COINBASE:ADAUSD","Cardano"),("COINBASE:DOGEUSD","Dogecoin"),("CRYPTOCAP:TOTAL","Total crypto market cap")]),
    ("Forex majors", [("FX_IDC:EURUSD","EUR/USD"),("FX_IDC:GBPUSD","GBP/USD"),("FX_IDC:USDJPY","USD/JPY"),("FX_IDC:USDCHF","USD/CHF"),("FX_IDC:AUDUSD","AUD/USD"),("FX_IDC:USDCAD","USD/CAD"),("TVC:DXY","US dollar index")]),
    ("African currencies", [("FX_IDC:USDZAR","US dollar / SA rand"),("FX_IDC:USDNGN","US dollar / Nigerian naira"),("FX_IDC:USDKES","US dollar / Kenyan shilling"),("FX_IDC:USDGHS","US dollar / Ghanaian cedi"),("FX_IDC:USDEGP","US dollar / Egyptian pound"),("FX_IDC:EURXAF","Euro / CFA franc (XAF)"),("FX_IDC:USDXOF","US dollar / CFA franc (XOF)")]),
    ("Emerging FX", [("FX_IDC:USDCNY","USD/CNY"),("FX_IDC:USDINR","USD/INR"),("FX_IDC:USDBRL","USD/BRL"),("FX_IDC:USDMXN","USD/MXN"),("FX_IDC:USDTRY","USD/TRY")]),
])
heat_stocks = tv("stock-heatmap", {"exchanges": [], "dataSource": "SPX500", "grouping": "sector", "blockSize": "market_cap_basic",
    "blockColor": "change", "locale": "en", "symbolUrl": "", "colorTheme": "light", "hasTopBar": True, "isDataSetEnabled": True,
    "isZoomEnabled": True, "hasSymbolTooltip": True, "isMonoSize": False, "width": "100%", "height": 520})
heat_crypto = tv("crypto-coins-heatmap", {"dataSource": "Crypto", "blockSize": "market_cap_calc", "blockColor": "change",
    "locale": "en", "symbolUrl": "", "colorTheme": "light", "hasTopBar": True, "isDataSetEnabled": True, "isZoomEnabled": True,
    "hasSymbolTooltip": True, "isMonoSize": False, "width": "100%", "height": 460})
fx_cross = tv("forex-cross-rates", {"width": "100%", "height": 400, "currencies": ["EUR","USD","JPY","GBP","CHF","AUD","CAD","ZAR"],
    "isTransparent": True, "colorTheme": "light", "locale": "en"})
screener = tv("screener", {"width": "100%", "height": 560, "defaultColumn": "overview", "defaultScreen": "most_capitalized",
    "market": "america", "showToolbar": True, "colorTheme": "light", "locale": "en", "isTransparent": True})
calendar = tv("events", {"colorTheme": "light", "isTransparent": True, "width": "100%", "height": 520, "locale": "en",
    "importanceFilter": "0,1", "countryFilter": "us,eu,gb,jp,cn,za,ng,ke,eg"})
newsfeed = tv("timeline", {"feedMode": "all_symbols", "isTransparent": True, "displayMode": "regular", "width": "100%",
    "height": 520, "colorTheme": "light", "locale": "en"})
chart = tv("advanced-chart", {"width": "100%", "height": 600, "symbol": "FOREXCOM:SPXUSD", "interval": "1", "timezone": "America/New_York",
    "theme": "light", "style": "1", "locale": "en", "allow_symbol_change": True, "calendar": False, "hide_volume": False,
    "support_host": "https://www.tradingview.com"})

LIVE = f"""
<p class="section-num">Live board</p>
<nav class="jump" aria-label="Markets sections"><a href="#stocks">Stocks</a><a href="#assets">Futures, commodities, bonds, ETFs</a><a href="#fx">Crypto and forex</a><a href="#heatmaps">Heatmaps</a><a href="#chart">Live chart</a><a href="#screener">Screener</a><a href="#calendar">Calendar</a><a href="#news">Headlines</a><a href="#briefing">Today's briefing</a></nav>
<p class="notice">Prices update on their own. Crypto and forex move close to real time. Exchange-traded stocks, ETFs and futures are typically delayed 10 to 20 minutes, because second-by-second exchange data needs a paid licence. Data courtesy of TradingView.</p>
{tape}
</section>
<section class="section" id="stocks"><div class="wrap"><div class="section-head"><p class="section-num">Stocks</p><h2>Global indices and sectors</h2></div>{overview_stocks}</div></section>
<section class="section" id="assets"><div class="wrap"><div class="section-head"><p class="section-num">Futures, commodities, bonds, ETFs</p><h2>Everything that isn't a single stock</h2></div>{overview_assets}</div></section>
<section class="section" id="fx"><div class="wrap"><div class="section-head"><p class="section-num">Crypto and forex</p><h2>Coins, majors and African currencies</h2></div>{overview_fx}<h3 style="margin-top:32px">Cross rates</h3>{fx_cross}</div></section>
<section class="section" id="heatmaps"><div class="wrap"><div class="section-head"><p class="section-num">Heatmaps</p><h2>Where the money moved</h2></div><h3>S&amp;P 500 by sector</h3>{heat_stocks}<h3 style="margin-top:32px">Crypto</h3>{heat_crypto}</div></section>
<section class="section" id="chart"><div class="wrap"><div class="section-head"><p class="section-num">Live chart</p><h2>Any market, minute by minute</h2><p class="meta">Type any symbol in the box at the top left of the chart to switch markets.</p></div>{chart}</div></section>
<section class="section" id="screener"><div class="wrap"><div class="section-head"><p class="section-num">Screener</p><h2>Find movers</h2></div>{screener}</div></section>
<section class="section" id="calendar"><div class="wrap"><div class="section-head"><p class="section-num">Economic calendar</p><h2>What's coming</h2></div>{calendar}</div></section>
<section class="section" id="news"><div class="wrap"><div class="section-head"><p class="section-num">Headlines</p><h2>Market news as it breaks</h2></div>{newsfeed}</div></section>
<section class="wrap" style="padding:0">"""

rows = [("S&P 500", "7,297.07", "−1.47%"), ("Dow 30", "50,760.79", "−0.77%"),
        ("Nasdaq Composite", "24,186.78", "−2.37%"), ("Russell 2000", "2,772.90", "−0.20%"),
        ("VIX (volatility)", "19.99", "+8.29%"), ("2-year Treasury yield", "4.788%", "−7.5 bp"),
        ("10-year Treasury yield", "5.004%", "−7.2 bp"), ("30-year Treasury yield (9:23 a.m. ET)", "5.386%", "−3 bp"),
        ("US dollar index", "104.86", "−0.22%"),
        ("Bitcoin (24-hour change)", "$49,247", "−5.2%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("WTI crude oil (NYMEX, Jan 2027)", "$83.15", "−1.43%"),
                ("Brent crude oil (ICE, Feb 2027)", "$91.63", "−1.41%"),
                ("RBOB gasoline (NYMEX, Jan 2027)", "$2.4644/gal", "−1.93%"),
                ("Ultra-low sulfur diesel (NYMEX, Jan 2027)", "$3.4600/gal", "−3.62%"),
                ("Gold (COMEX, about 2:10 p.m. ET)", "$3,791.70", "+0.55%"),
                ("Natural gas (NYMEX, Jan 2027, 9:41 a.m. ET)", "$3.606", "−1.5%"),
                ("Corn (CBOT, Mar 2027)", "$4.60¼", "−4¾¢"),
                ("Soybeans (CBOT, Jan 2027)", "$12.58", "−4¢"),
                ("Hard red winter wheat (KC, Mar 2027)", "$6.27", "−6¼¢")]
futures_note = ("WTI, Brent, gasoline and diesel are Friday settlements (DTN, 3:18 p.m. CT). Corn, soybeans and wheat are Friday closes (DTN, 1:59 p.m. CT). "
                "Gold is a late-session quote from Yahoo Finance at about 2:10 p.m. ET, not a settlement, and sources disagreed on Thursday's gold settlement. "
                "Natural gas is an intraday quote from 9:41 a.m. ET; no settlement was available. "
                "We could not source Friday prices for the E-mini S&amp;P 500, Nasdaq 100, Dow and Russell 2000 contracts, 10-year Treasury note futures, or COMEX silver and copper; "
                "see the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Friday, December 4, 2026</span><span class="badge badge--closed">Today's edition</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Friday's close</h2></div>
<p class="notice">Stock indexes are Friday closing levels (AP, via a closing report); the Russell 2000 and VIX are closes reported by ad-hoc-news. The 2-year and 10-year yields are from the European close (investingLive) and the 30-year from 9:23 a.m. ET (StoneX). The dollar index is the Reuters New York close. Bitcoin trades around the clock; its figure is CoinMarketCap's Friday reading, while other sources put it between about $45,900 and $48,400 at different times of day.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Stocks fell after a weak jobs report and fresh doubts about AI spending. The S&amp;P 500 lost 1.5%, its biggest drop since November 20, the Nasdaq Composite 2.4% and the Dow 0.8%. Small caps held up better: the Russell 2000 slipped 0.2%. For the week, the S&amp;P 500 was flat and the Russell 2000 gained 0.8%.</li>
<li>US employers cut 6,000 jobs in November, against forecasts of a 90,000 gain. Unemployment held at 4.0% and hourly pay rose 0.2%. October was revised down to 144,000 and September to 3,000.</li>
<li>The Wall Street Journal reported that OpenAI ended November with about $50 billion in annualized revenue, roughly 20% below its internal fourth-quarter target. Chip and AI stocks sold off: the Philadelphia semiconductor index fell 6.4%, Oracle 9.4% to its lowest since May 2023, AMD 8.0%, and Nvidia and Broadcom 7.8% each. Semafor reported Nvidia would again delay its quarterly filing.</li>
<li>Sectors: five of eleven rose. Health care led (+1.6%), followed by real estate (+1.0%) and consumer staples (+0.8%). Technology lagged badly (−3.8%), then communication services (−1.3%) and consumer discretionary (−1.1%). Fortinet was the top S&amp;P 500 gainer (+8.3%) and Coherent the worst (−9.5%).</li>
<li>Anthropic will join the Nasdaq-100 before the open on December 21.</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin fell below $50,000 for the first time since 2024 and briefly traded near $45,900, down about 13% in 24 hours, before recovering to about $49,200 (CoinMarketCap). It has lost all its gains since US spot bitcoin ETFs launched in January 2024.</li>
<li>Ether traded near $1,540, down 2.4% over 24 hours. The total crypto market was worth about $1.79 trillion, and CoinMarketCap's fear and greed index fell to 4 out of 100, its lowest in over three years.</li>
<li>Worries about quantum computers breaking crypto's encryption remain the main driver. Ethereum developers shelved a planned feature to focus on quantum-resistant signatures. Holders booked a record $4 billion in realized losses on Thursday (Glassnode).</li>
<li>Expected bitcoin volatility, measured by Deribit's DVOL index, jumped to 95.6 from 45.6 two days earlier, its highest since the FTX collapse in 2022.</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil settled lower for a second day on swelling US supply and the payrolls miss: January WTI at $83.15 (−1.4%) and February Brent at $91.63 (−1.4%).</li>
<li>Gold swung widely: it fell as low as about $3,630 before the jobs data, then rebounded as Treasury yields dropped, with COMEX futures near $3,792 in the afternoon.</li>
<li>Grains eased: March corn closed at $4.60¼ (−4¾¢) and January soybeans at $12.58 (−4¢). Copper fell 1.6% on the London Metal Exchange to $12,229 a tonne.</li>
<li>We could not source Friday settlements for the E-mini stock index futures or Treasury note futures; see the Futures tab on the live board for current quotes.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, rose 8.3% to 19.99.</li>
<li>Despite the weak jobs data, traders still fully expect a quarter-point Federal Reserve hike on Wednesday, December 9, which would lift the fed funds range to 4.00% to 4.25%. Reuters said the report dampened bets on further hikes next year.</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe: the STOXX 600 closed flat after a solid week. Germany's DAX rose 0.4%, the FTSE 100 0.5%, and France's CAC 40 fell 0.2%. Chip stocks such as ASML, ASM International and Soitec fell on the OpenAI report, while defensive names like Unilever, AstraZeneca and Nestlé gained.</li>
<li>Eurozone flash inflation eased to 3.7% in November from 4%. ECB chief economist Philip Lane called a quarter-point hike to 2.75% at the December 17 meeting "prudent."</li>
<li>Asia: selling was heavy in Friday trading. South Korea's Kospi fell about 5%, Japan's Nikkei 225 about 2.7%, and Hong Kong's Hang Seng and the Shanghai Composite about 1.2% each, while Australia's ASX 200 rose 0.4% (AP, during the session).</li>
<li>India bucked the trend: the Reserve Bank of India raised its repo rate by a larger-than-expected half point to 6.00%, and the Sensex closed up 429.57 points at 83,796.94, led by banks. The Nifty 50 ended at 25,698.90.</li>
<li>Africa: the South African Reserve Bank held its rate at 7.25% on November 19, with three of seven members wanting a hike; its next decision is January 28.</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar index slipped 0.22% to 104.86 at the New York close after the payrolls miss, but still notched its sixth straight weekly gain, up about 1%.</li>
<li>The euro rose to $1.0834 and the pound to $1.2988. The yen ended near 160.64 per dollar after touching 161.13; Japan and the US agreed to keep in close contact, but no intervention was confirmed.</li>
<li>South Africa's rand weakened about 1% to 17.55 per dollar in early trade on caution before the US data. We could not source a verified naira rate today; see the African currencies tab on the live board for the naira, shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields fell after the jobs report. At the European close the 2-year yield was 4.788% (−7.5 basis points) and the 10-year 5.004% (−7.2 bp). The 30-year was 5.386% (−3 bp) at 9:23 a.m. ET.</li>
<li>South Africa's 2035 government bond yield rose 2 basis points to 8.63% in early trade. We could not source Friday closes for German, UK and Japanese 10-year yields.</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>Spot bitcoin funds tracked the crash: iShares Bitcoin Trust fell about 7.2% and Fidelity's bitcoin fund 7.0%; iShares Ethereum Trust lost 4.8%. US spot bitcoin ETFs saw $715.6 million of net outflows on Thursday (SoSoValue).</li>
<li>Sector funds split: buyers favoured health care (XLV), real estate (XLRE), consumer staples (XLP) and materials (XLB) while tech funds fell with chip stocks.</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Monday, Dec. 7: eurozone and Japan third-quarter GDP revisions. Toll Brothers reports.</li>
<li>Tuesday, Dec. 8: Reserve Bank of Australia (hold at 4.85% expected), China trade data. AutoZone and lululemon report.</li>
<li>Wednesday, Dec. 9: Federal Reserve decision at 2 p.m. ET, with a quarter-point hike expected; Bank of Canada expected to hike to 2.75%. Broadcom and Adobe report after the close.</li>
<li>Thursday, Dec. 10: US November CPI (expected 3.7% year on year, core 2.9%); Swiss National Bank. Costco reports.</li>
<li>Friday, Dec. 11: UK October GDP and the US government funding deadline. Then the ECB and Bank of England on December 17 and the Bank of Japan on December 18.</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://thelibraryestate.com/united-states-markets-closing-report-tech-selloff-deepens-at-the-close-as-ai-shares-slide-dec-4-2026/">US markets closing report (citing AP and Reuters), Dec. 4, 2026</a></li>
<li><a href="https://pro.thestreet.com/market-commentary/openais-revenue-stall-sinks-the-ai-trade-wiping-out-the-sp-500s-weekly-gain">TheStreet Pro, OpenAI's revenue stall sinks the AI trade, Dec. 4, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-november-jobs-report-140951828.html">Yahoo Finance, live coverage, Dec. 4, 2026</a></li>
<li><a href="https://features.financialjuice.com/2026/12/04/stocks-slide-as-technology-concerns-and-weak-us-payrolls-data-weigh-on-sentiment-us-market-wrap/">FinancialJuice, US market wrap, Dec. 4, 2026</a></li>
<li><a href="https://www.ad-hoc-news.de/boerse/news/marktberichte/russell-2000-closes-lower-at-2-772-90-as-ai-selloff-hits/70647263">ad-hoc-news, Russell 2000 close, Dec. 4, 2026</a></li>
<li><a href="https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-at-19-99-up-8-29-prozent-on-tech-sell-off/70647764">ad-hoc-news, VIX close, Dec. 4, 2026</a></li>
<li><a href="https://thelibraryestate.com/futures-options-market-report-oil-settles-lower-for-a-second-day-as-swelling-u-s-supply-and-a-payrolls-miss-weigh-dec-4-2026/">Futures and options market report (citing DTN), Dec. 4, 2026</a></li>
<li><a href="https://finscans.com/news/2026/12/04/gold-rallies-to-3753-as-us-payrolls-shrink-by-6k-in-november">FinScans, gold after payrolls, Dec. 4, 2026</a></li>
<li><a href="https://thelibraryestate.com/forex-day-close-report-dollars-sixth-weekly-gain-survives-a-payrolls-shock-as-yen-closes-past-160-dec-4-2026/">Forex day close report (citing Reuters, investingLive, StoneX), Dec. 4, 2026</a></li>
<li><a href="https://www.brecorder.com/news/40452085/south-african-rand-slides-1-on-caution-ahead-of-us-jobs-data">Business Recorder (Reuters), South African rand slides 1%, Dec. 4, 2026</a></li>
<li><a href="https://finwire.io/news/stock-markets-news/european-shares-close-a-solid-week-flat-amid-ai-doubts">Finwire, European shares close a solid week flat, Dec. 4, 2026</a></li>
<li><a href="https://www.news4jax.com/business/2026/12/04/asian-shares-fall-after-us-stocks-zigzag-while-bitcoin-tumbles-past-a-2-year-low/">AP via News4JAX, Asian shares fall, Dec. 4, 2026</a></li>
<li><a href="https://www.etvbharat.com/en/business/stock-market-on-december-4-2026-bse-sensex-nifty-rbi-repo-rate-fii-buying-enn26120401032">ETV Bharat, Sensex and Nifty after the RBI hike, Dec. 4, 2026</a></li>
<li><a href="https://www.riotimesonline.com/south-africa-gdp-q3-2026-growth-mining-drag">Rio Times, South Africa GDP and SARB, Dec. 2026</a></li>
<li><a href="https://coinmarketcap.com/academy/article/crypto-news-today-dec-4-2026">CoinMarketCap, crypto news today, Dec. 4, 2026</a></li>
<li><a href="https://www.coindesk.com/markets/2026/12/04/bitcoin-adds-to-plunge-falling-under-usd50-000-for-first-time-in-nearly-three-years">CoinDesk, bitcoin falls under $50,000, Dec. 4, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/04/crypto-market-today-dec-4-bitcoin-crashes-below-usd50-000-for-the-first-time-since-2024-as-quantum-fears-deepen-crypto-winter/">The Motley Fool, Crypto Market Today, Dec. 4, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/week-in-focus-december-7-11th-2026---highlights-include-fomc-us-cpi-rba-rbnz-snb-boc-and-uk-gdp">Newsquawk, Week in Focus, Dec. 7 to 11, 2026</a></li>
<li><a href="https://www.earningswhispers.com/calweek/20261207">Earnings Whispers, earnings calendar, week of Dec. 7, 2026</a></li>
</ul>
<p class="notice">This briefing is information, not investment advice. Prices move quickly; check the live board or your broker before acting.</p></div>
</div></section></main>""" + FOOT
write("markets/index.html", markets)

# ---------------- Daily wisdom ----------------
entries = [{
    "date": "2026-12-03",
    "title": "PLACEHOLDER: title of today's wisdom",
    "scripture": "The rich ruleth over the poor, and the borrower is servant to the lender.",
    "reference": "Proverbs 22:7 (KJV)",
    "reflection": [
        "PLACEHOLDER: Dr. Ateba Bouli's reflection goes here. Replace this paragraph with your own text.",
        "Add as many paragraphs as you like, each one in its own pair of quotation marks."
    ],
    "principle": "PLACEHOLDER: one-sentence principle to remember today.",
    "placeholder": True
}]
entries_json = json.dumps(entries, indent=2, ensure_ascii=False)
if PREVIEW or not os.path.exists(os.path.join(OUT, "wisdom/entries.json")):
    write("wisdom/entries.json", entries_json + "\n")

wisdom_js = r"""
(function(){
  var esc=function(s){var d=document.createElement('div');d.textContent=s==null?'':String(s);return d.innerHTML;};
  var fmt=function(iso){var p=iso.split('-');var d=new Date(Date.UTC(+p[0],+p[1]-1,+p[2]));
    return d.toLocaleDateString('en-US',{weekday:'long',year:'numeric',month:'long',day:'numeric',timeZone:'UTC'});};
  var today=document.getElementById('today'), past=document.getElementById('past');
  function show(e){
    var fmtx=function(t){return esc(t).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/(^|[^*])\*([^*]+?)\*/g,'$1<em>$2</em>');};
    var paras='',inList=false;
    (e.reflection||[]).forEach(function(p){
      var isItem=/^- /.test(p);
      if(isItem&&!inList){paras+='<ul>';inList=true;}
      if(!isItem&&inList){paras+='</ul>';inList=false;}
      if(isItem) paras+='<li>'+fmtx(p.slice(2))+'</li>';
      else if(/^## /.test(p)) paras+='<h3>'+fmtx(p.slice(3))+'</h3>';
      else paras+='<p>'+fmtx(p)+'</p>';
    });
    if(inList) paras+='</ul>';
    today.innerHTML=
      (e.placeholder?'<p class="placeholder">Sample entry. Replace it with your own wisdom in wisdom/entries.json.</p>':'')+
      '<p class="meta">'+esc(fmt(e.date))+'</p>'+
      (e.series?'<p class="section-num">'+esc(e.series)+'</p>':'')+
      '<h2>'+esc(e.title)+'</h2>'+
      '<p class="verse">&ldquo;'+esc(e.scripture)+'&rdquo;</p>'+
      '<p class="ref">'+esc(e.reference)+'</p>'+
      '<div class="reflection">'+paras+'</div>'+
      (e.principle?'<p class="notice"><strong>Principle:</strong> '+esc(e.principle)+'</p>':'')+
      '<p class="byline">Dr. Prosper Stephane Ateba Bouli</p>';
    if(location.hash!=='#'+e.date && history.replaceState) history.replaceState(null,'','#'+e.date);
  }
  fetch('entries.json',{cache:'no-cache'}).then(function(r){return r.json();}).then(function(list){
    var n=new Date(),todayIso=n.getFullYear()+'-'+String(n.getMonth()+1).padStart(2,'0')+'-'+String(n.getDate()).padStart(2,'0');
    list=list.filter(function(e){return e.date<=todayIso;}).sort(function(a,b){return a.date<b.date?1:-1;});
    if(!list.length){today.innerHTML='<p>The first entry is coming soon.</p>';return;}
    var want=location.hash.slice(1), pick=list.filter(function(e){return e.date===want;})[0]||list[0];
    show(pick);
    past.innerHTML=list.map(function(e,i){return '<li><span class="meta">'+esc(fmt(e.date))+'</span>'+
      '<span><button type="button" data-i="'+i+'">'+esc(e.title)+'</button><br><span class="meta">'+esc(e.reference)+'</span></span></li>';}).join('');
    past.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;
      show(list[+b.getAttribute('data-i')]);today.scrollIntoView({behavior:'smooth'});});
  }).catch(function(){today.innerHTML='<p>Today\'s wisdom could not be loaded. Please refresh the page.</p>';});
})();
"""
if PREVIEW:
    # Inline the data so the preview works without a server.
    wisdom_js = wisdom_js.replace(
        "fetch('entries.json',{cache:'no-cache'}).then(function(r){return r.json();})",
        "Promise.resolve(" + entries_json + ")")

wisdom = head("Daily wisdom", "Daily biblical wisdom on money, by Dr. Prosper Stephane Ateba Bouli.") + masthead("/daily/wisdom/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily wisdom</p>
<h1>Biblical wisdom for your finances</h1>
<p class="dek">Each day, one passage of Scripture and what it teaches about earning, saving, giving, borrowing and contentment.</p>
<p class="byline" style="margin-top:0">By Dr. Prosper Stephane Ateba Bouli</p>
<article class="ledger-card" id="today" style="margin-top:32px" aria-live="polite"><p class="meta">Loading today's wisdom…</p></article>
</section>
<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Archive</p><h2>Earlier entries</h2></div>
<ol class="past" id="past"></ol>
</div></section></main>
<script>{wisdom_js}</script>""" + FOOT
write("wisdom/index.html", wisdom)

# ---------------- Africa ----------------
news = [
 ("Dec 1, 2026", "South Africa", "South Africa's economy returns to growth",
  "GDP grew 0.4% in the third quarter after a 0.1% contraction in the second, and was 1.1% higher than a year earlier, Statistics South Africa said. Household spending, finance and trade drove the rebound, while mining shrank 5.9%, led by platinum group metals, iron ore and coal.",
  "Watch: the Reserve Bank held its rate at 7.25% in November but said it will not hesitate to raise rates if needed, with inflation above 5% against a 3% target. Its next decision is January 28.",
  "Rio Times", "https://www.riotimesonline.com/south-africa-gdp-q3-2026-growth-mining-drag"),
 ("Dec 3, 2026", "Kenya · Nigeria · Rwanda · Senegal · South Africa", "African Development Bank sets aside up to $250 million for green transport",
  "The AfDB approved up to $250 million of its own resources for a Green Mobility Financing Facility, aiming to mobilise nearly $600 million for electric buses, electric two- and three-wheelers, charging and battery-swapping networks, and local assembly. Pilots are planned in Kenya, Nigeria, Rwanda, Senegal and South Africa, plus Morocco.",
  "Why it matters: financing for electric motorbike and bus fleets is a growing opportunity for local assemblers, operators and lenders.",
  "fundsforNGOs News", "https://news.fundsforngos.org/2026/12/03/afdb-earmarks-up-to-250-million-green-mobility-financing-facility-for-africa/"),
 ("Dec 2, 2026", "Ethiopia", "AfDB approves $135.6 million to support Ethiopia's reforms",
  "The package combines an $83.2 million concessional loan with $52.4 million in grants. It is budget support for Ethiopia's Homegrown Economic Reform Agenda 2.0, covering tax collection, spending and debt transparency, with a goal of cutting urban youth unemployment from 26.5% to 24% by 2027.",
  "Why it matters: Ethiopia's reforms, including its currency liberalisation, are opening one of Africa's largest economies to more private investment.",
  "allAfrica (AfDB)", "https://allafrica.com/stories/202612020399.html"),
 ("Dec 1, 2026", "Ethiopia · South Africa · Mozambique · Tanzania", "EIB backs Vodacom network expansion with €433 million",
  "The European Investment Bank package for Vodafone and Vodacom combines a €350 million loan with an €83 million European Commission grant to expand networks in Ethiopia, South Africa, Mozambique and Tanzania, among other markets. In the same review, South Africa's Transnet port authority put about R17 billion of Richards Bay liquid bulk terminal concessions on the table.",
  "Why it matters: mobile networks carry Africa's mobile money and digital services, and port concessions invite private operators into South African logistics.",
  "Infrastructure Consortium for Africa", "https://www.icafrica.org/en/news-events/infrastructure-news/article/02-december-2026-daily-review-of-infrastructure-financing-and-investment-in-africa-672806/"),
 ("Dec 2, 2026", "South Africa · Nigeria · Pan-African", "African startups raised $327 million in November",
  "Launch Base Africa counted $326.84 million across 29 deals. South African payments firm Yoco's $100 million credit facility from Victory Park Capital made up nearly a third. South Africa and Nigeria had six deals each, and in at least six deals the backer was a company in a related business.",
  "Why it matters: debt and strategic investors are filling the gap left by slower venture capital, which favours startups with steady revenue.",
  "Launch Base Africa", "https://launchbaseafrica.com/2026/12/02/strategic-investors-claim-a-growing-share-of-african-tech-deals-november-recap/"),
 ("Dec 3, 2026", "Pan-African", "EBRD puts up to $75 million into a $1 billion private equity fund",
  "The European Bank for Reconstruction and Development committed up to $75 million to African Development Partners IV, managed by Development Partners International. The fund targets about $1 billion and invests in Kenya, Côte d'Ivoire and Nigeria as well as Egypt and Morocco.",
  "Sectors in focus: consumer and retail, healthcare and education, financial services and fintech, industry and agriculture, and digital infrastructure.",
  "Techweez", "https://techweez.com/2026/12/03/ebrd-75-million-african-private-equity-kenya/"),
 ("Dec 1, 2026", "Kenya", "Kenyan inflation breaks the central bank's target",
  "Annual inflation rose to 7.6% in November from 7.3% in October, above the Central Bank of Kenya's 2.5% to 7.5% range for the first time in more than three years. Food and housing costs drove the rise.",
  "Watch: a possible rate response from the central bank, and pressure on household budgets.",
  "BusinessDay", "https://businessday.ng/africa/article/africa-finance-in-brief-dangotes-cross-border-ipo-inflation-pressures-and-banking-consolidation/"),
]
news_html = "".join(
    f'<li><div><p class="meta">{d}</p><span class="badge badge--building">{c}</span></div>'
    f'<div><h3>{t}</h3><p>{b}</p><p class="meta">{w}</p><p class="meta">Source: <a href="{u}">{s}</a></p></div></li>'
    for d, c, t, b, w, s, u in news)

africa = head("Africa", "Business and investment opportunities and news across sub-Saharan Africa.") + masthead("/daily/africa/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Africa desk</p>
<h1>Business and investment in Africa</h1>
<p class="dek">News, deals and opportunities across the continent, with a focus on sub-Saharan Africa.</p>
<div class="dateline"><span class="meta">Updated Friday, December 4, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Development finance</h3><p>The African Development Bank and the European Investment Bank committed fresh money this week to green transport, telecoms and Ethiopia's reforms. These programmes often create contracts and co-financing openings for local firms.</p></div>
<div class="block"><h3>Private equity and venture</h3><p>Development lenders are backing funds that invest in consumer goods, healthcare, fintech and agriculture, while startups are leaning more on credit facilities and strategic investors, as Yoco's $100 million deal shows.</p></div>
<div class="block"><h3>Infrastructure</h3><p>Electric mobility, mobile networks and South Africa's port concessions are areas where public money is drawing in private operators.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>A weaker rand, inflation above target in Kenya and South Africa, and possible rate hikes are reminders to check currency and interest-rate risk before investing. Global markets were also volatile this week.</p></div>
</div>
<p class="notice disclaimer">This page is information, not investment advice. Do your own research and consult a licensed adviser before investing.</p>
</div></section></main>""" + FOOT
write("africa/index.html", africa)

if PREVIEW:
    links = "".join(f'<li><a href="{p}/index.html">{l}</a></li>' for p, l in
                    [("markets", "Markets today"), ("wisdom", "Daily wisdom"), ("africa", "Africa")])
    write("index.html", head("Preview", "Preview of new pages") +
          f'<body><main class="wrap page" style="padding:48px 0"><p class="section-num">Preview</p><h1>New Monetoscope pages</h1><ul>{links}</ul></main></body></html>')
print("done")
