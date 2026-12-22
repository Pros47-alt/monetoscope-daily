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

rows = [("S&amp;P 500", "7,318.07", "−0.42%"), ("Dow 30", "49,781.23", "−0.04%"),
        ("Nasdaq Composite", "24,745.98", "−1.08%"), ("Russell 2000", "2,677.70", "−0.67%"),
        ("VIX (volatility)", "17.18", "+0.18 pts"), ("2-year Treasury yield (approx.)", "about 4.85%", "n/a"),
        ("10-year Treasury yield", "5.01%", "+2 bp"), ("30-year Treasury yield (approx.)", "about 5.39%", "n/a"),
        ("US dollar index (late)", "106.11", "−0.04%"),
        ("Bitcoin (4:05 p.m. ET, 24-hour change)", "$47,288", "+5.38%"),
        ("Ether (4:05 p.m. ET, 24-hour change)", "$1,530", "+3.44%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, Mar 2027)", "7,390.75", "−24.00 (−0.32%)"),
                ("E-mini Nasdaq 100 (CME, Mar 2027)", "27,879.00", "−298.50 (−1.06%)"),
                ("E-mini Dow (CBOT, Mar 2027)", "50,192", "−15 (−0.03%)"),
                ("E-mini Russell 2000 (CME, Mar 2027)", "2,699.7", "−17.4 (−0.64%)"),
                ("WTI crude oil (NYMEX, Feb 2027, settlement)", "$84.34", "+$2.67 (+3.3%)"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$93.90", "+$3.29 (+3.6%)"),
                ("Brent crude oil (ICE, Mar 2027, settlement)", "$91.34", "+$2.75"),
                ("Heating oil (NYMEX, Jan 2027)", "$3.4213/gal", "+2.9%"),
                ("RBOB gasoline (NYMEX, Jan 2027)", "$2.5033/gal", "+1.3%"),
                ("Gold (COMEX, front month, late quote)", "$3,615.40", "−$20.50 (−0.56%)"),
                ("Silver (late quote)", "$41.35", "−1.48%"),
                ("Copper (COMEX, late quote)", "$5.40/lb", "−0.21%"),
                ("Natural gas (NYMEX)", "not available", ""),
                ("10-year Treasury note (CBOT)", "not available", "")]
futures_note = ("Figures are for Tuesday, December 22. The E-mini prices are March 2027 contracts quoted at 4:51 p.m. ET (4:50 p.m. for the Dow) by InsiderFinance, after the cash close, not settlements. "
                "WTI and Brent are settlements as reported by Global Oil Shock, citing CNBC/ICE and Dow Jones; it also gives the January heating oil and gasoline moves. Vistap had WTI at $84.53 (+3.5%) in late trading, and Eurasia Business News had a $2.86 gain, so we use the settlement-based figure. "
                "Gold is the Yahoo Finance front-month quote (GC=F) reported by Vistap. Silver is Eurasia Business News' late quote, which does not name the contract. Copper is Trading Economics' late reading. "
                "We could not source Tuesday prices for natural gas or the 10-year T-note future. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Tuesday, December 22, 2026 · after the US close</span><span class="badge badge--closed">Chip stocks end the four-day rally: the S&amp;P 500 slips 0.42% to 7,318 and the Nasdaq 1.08% as Congress sends chip export curbs to the president and Nvidia loses its AA rating; Brent jumps 3.6% to $93.90 on tanker attacks, and bitcoin rebounds 5%</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Tuesday's close</h2></div>
<p class="notice">Figures are Tuesday, December 22 closes unless a time is given. Stock index closes, the VIX and the 2-year and 30-year yields are from Vistap; Eurasia Business News and Invezz match the S&amp;P 500, Dow and Nasdaq within a few points, though Eurasia Business News had the Russell 2000 at 2,676.87 and the 30-year yield at about 5.41%. The 2-year and 30-year yields are rounded readings, not settlements, and their daily changes were not given. The dollar index is BabyPips' late reading. Bitcoin and ether are TokenPost's readings at 4:05 p.m. ET with their 24-hour changes; bitcoin kept rising after that, to about $48,365 by 5:43 p.m. ET (Bitcoin Foundation news). Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Chip stocks ended a four-day rally. The S&amp;P 500 fell 31.09 points (0.42%) to 7,318.07, the Nasdaq Composite 271.30 points (1.08%) to 24,745.98, the Dow 18.60 points (0.04%) to 49,781.23 and the Russell 2000 0.67% to 2,677.70 (Vistap, Eurasia Business News, Invezz). The House passed the Senate's chip export-control package 331-0 on Monday, sending it to President Trump; it tightens sales of AI chips and chipmaking tools to China, which has threatened to retaliate (TheStreet).</li>
<li>Semiconductors took the hit: the Philadelphia semiconductor index fell 4.6% and the VanEck Semiconductor ETF (SMH) 4.71% (Eurasia Business News, Vistap). Nvidia fell 4.6% to $134.91 after S&amp;P Global Ratings cut its long-term credit rating one notch to AA- from AA, with a negative outlook, citing possible export-control violations, ongoing investigations and weak executive oversight. AMD lost 5.8%, Intel about 5%, and Broadcom and Micron about 3% each (Vistap). Chip software and optical-component makers also fell at midday: Coherent was down 14.2%, Cadence Design 12.3% and Lumentum 10.2% (TheStreet).</li>
<li>Anthropic fell 7.2% to $137.85 on its second day in the Nasdaq 100 (Vistap). Meta and Amazon rose (Invezz). Gilead was the S&amp;P 500's best performer at midday, up 4.2%, and Paychex rose 2.9% after its quarterly results; Amrize jumped before the open after Elliott disclosed a 3.26% stake (TheStreet, Vistap).</li>
<li>Confidence slumped: the Conference Board's consumer confidence index fell to 92.2 in December from 102.4, far below forecasts of about 103 and the biggest monthly drop since April 2020; the expectations index was 73.8 (BabyPips, Vistap). The Richmond Fed manufacturing index rose to 4.0 (BabyPips).</li>
<li>Sectors: technology was the main laggard, down 2.1% at the close, while most other sectors finished higher (Eurasia Business News). At midday energy led (+1.4%) with consumer staples (+0.7%), and eight of 11 sectors were up (TheStreet).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin rebounded while stocks fell. It was at $47,288 at 4:05 p.m. ET, up 5.38% over 24 hours, and ether at $1,530, up 3.44%; total crypto market value was $1.75 trillion (TokenPost). Bitcoin peaked at $48,336.82 at 5:05 p.m. ET, its highest since December 13, after a low of $44,586.90 overnight (Bitcoin Foundation news).</li>
<li>Forced buying drove much of the move: about $110 million of bets on falling prices were liquidated in an hour (Global Eye 24), and $256.1 million of positions in all across Binance, Bybit and OKX (TokenPost). Traders also pointed to cryptography research notes that Anthropic published on GitHub, including a review of a proposed post-quantum Bitcoin upgrade; Anthropic called them rough notes and working ideas, and Zcash jumped about 25% (Bitcoin Foundation news).</li>
<li>Bitcoin is still down about 48.6% this year (TheStreet). Strategy bought 1,500 bitcoin for $68.3 million, taking its holdings to 855,000 (Newstodayworld).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil jumped as attacks on shipping spread: a tanker was hit at Iraq's Basra port and another by a drone in Iraqi waters, projectiles hit an LNG tanker and a cargo ship off Khor Fakkan in the UAE, and the Houthis claimed strikes on Saudi energy sites (Global Oil Shock). Brent's February contract settled $3.29 higher at $93.90 and WTI's February contract $2.67 higher at $84.34; heating oil rose 2.9% (Global Oil Shock).</li>
<li>Metals eased with the 10-year yield near 5%: front-month gold fell 0.56% to $3,615.40 (Vistap), silver slipped 1.48% to $41.35 late in the day (Eurasia Business News) and copper edged down 0.21% to about $5.40 a pound, still supported by the suspension of Anglo American's Los Bronces mine in Chile (Trading Economics).</li>
<li>Stock index futures followed the cash market lower after the close: the March E-mini Nasdaq 100 was down 1.06% and the E-mini S&amp;P 500 0.32% at 4:51 p.m. ET, while the E-mini Dow was flat (InsiderFinance).</li>
<li>Agriculture: an early Tuesday snapshot put cocoa at about $5,756 a tonne and coffee at $2.88 a pound (BusinessTech Africa); we found no notable crop news.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, rose 0.18 points to 17.18, ending a four-day decline (Vistap).</li>
<li>Markets widely expect a quarter-point Fed hike in January, to a 4.25% to 4.50% range (Invezz); Fed officials have signalled two more hikes in 2027 (Vistap). Higher oil and rising yields add to inflation worries (AP via BNN Bloomberg).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe rose for a fourth day as banks, carmakers and energy offset the chip sell-off: the STOXX 600 gained 0.53% to 650.54, Germany's DAX 0.59% to 25,939.93, France's CAC 40 0.55% to 8,267.09 and the FTSE 100 0.45% to 10,802.32 (MLQ.ai, Yahoo Finance data; ad-hoc-news had the DAX at 25,951.22, +0.64%). Reckitt fell 7.7% after cutting its sales outlook on weak China trading, Swiss utility BKW 11.1% on a profit warning, and ASML 3.2% on the US export bill; Shell rose 2.4% after agreeing to sell its Silicon Ranch stake to Apollo for $1.46 billion (MLQ.ai).</li>
<li>Asia fell on the chip curbs: South Korea's Kospi lost 2.2% to 5,173.41 as SK Hynix fell 5.2% and Samsung 3.6%, Taiwan's Taiex 2.2%, Japan's Nikkei 0.7% to 61,013.60 and the Shanghai Composite 0.6% to 3,603.06. Hong Kong's Hang Seng edged up 0.1% to 22,230.68 and Australia's ASX 200 0.2% to 8,890.60; India's Sensex was down 0.7% (AP via BNN Bloomberg). We could not source a Nifty 50 close.</li>
<li>Central banks: Reserve Bank of Australia minutes showed a unanimous hold at 4.85%, an 18-year high, and New Zealand's central bank governor said the weak kiwi complicates the inflation fight (BabyPips). The ECB, after its third hike this year, warned inflation may not return to 2% until 2029, and the Bank of England, holding at 4%, has said a February hike is possible (Trading Economics). Bank of Japan Governor Ueda speaks on December 24 (BabyPips).</li>
<li>Africa: the South African Reserve Bank holds at 7.25% (Trading Economics); the JSE All Share rose 1.11% to 109,436.22 and Nigeria's NGX All Share 0.21% to 226,299.47 on Monday (BusinessTech Africa).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar was flat: the dollar index slipped 0.04% to 106.11, the euro held at 1.0704, the pound rose 0.17% to 1.2795 and the yen was little changed at 161.67 per dollar (BabyPips). UK third-quarter growth was confirmed at 0.6%, a touch below forecasts (BabyPips).</li>
<li>South Africa's rand weakened 0.6% to about 17.81 per dollar, its weakest since August 2025, on dollar strength and softer precious metals (Trading Economics). Nigeria's naira closed Friday at ₦1,399 per dollar on the official market, with parallel-market dealers selling at ₦1,530 (WithinNigeria); we could not source a Tuesday rate. See the African currencies tab on the live board for the shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields edged up: the 10-year was at 5.01%, up 2 basis points, the 2-year at about 4.85% and the 30-year at about 5.39% (Vistap; Eurasia Business News had the 30-year at about 5.41%). The Treasury sold $13 billion of 20-year bonds during the day (TheStreet).</li>
<li>Abroad, Germany's 10-year Bund yield rose 4 basis points to 3.24%, a near two-week high (Trading Economics; World Today News had 3.18%), the UK 10-year gilt was flat at 5.03%, and Japan's 10-year yield rose for a fourth day to 2.72% (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>The VanEck Semiconductor ETF (SMH) fell 4.71%, while cybersecurity ETFs BUG, HACK and CIBR are each up at least 15% in December (Vistap).</li>
<li>US spot bitcoin ETFs lost a net $216.6 million on Monday, led by outflows from BlackRock's IBIT ($102 million) and Fidelity's FBTC ($100.8 million), taking December outflows to about $1.92 billion; spot ether ETFs took in $26.6 million, a third straight day of inflows (Newstodayworld).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Wednesday, December 23 at 8:30 a.m. ET: the final third-quarter GDP estimate (forecast 4.3%), November PCE inflation (core expected up 0.3% on the month and 3.4% on the year), personal income and spending, durable goods orders and weekly jobless claims (forecast 188,000); new home sales at 10:00 a.m. and EIA oil inventories at 10:30 a.m. (BabyPips). The Treasury also sells 2-year floating-rate notes and 5-year TIPS (Newsquawk).</li>
<li>Thursday, December 24: US stocks close early at 1:00 p.m. ET, and Bank of Japan Governor Ueda speaks. Friday, December 25: US markets are closed for Christmas (The Company Chronicle, Vistap, BabyPips). We found no major earnings scheduled.</li>
<li>Africa: Zambia's December inflation is due on December 24; the SARB decides on rates on January 28 (The Rio Times). Sanlam's buyout of Santam completes in January, with Santam's last trading day on January 5 (BusinessTech Africa).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://vistapglobal.com/wall-street-slips-as-chip-curbs-nvidia-downgrade-higher-oil-and-weak-confidence-end-four-day-rally-tuesday-december-22-2026-amrz-ant-cibr-eprx-hstxf-modd-nvda-ser-spcx-tenb-well/">Vistap Global, Wall Street slips as chip curbs, Nvidia downgrade, higher oil and weak confidence end four-day rally, Dec. 22, 2026</a></li>
<li><a href="https://eurasiabusinessnews.com/2026/12/23/stock-market-today-december-22-2026-chip-export-curbs-and-nvidia-downgrade-end-wall-streets-winning-streak/">Eurasia Business News, Stock market today, Dec. 22, 2026</a></li>
<li><a href="https://invezz.com/news/2026/12/22/nasdaq-closes-lower-as-us-chip-export-controls-hit-nvidia-and-ai-stocks/">Invezz, Nasdaq closes lower as US chip export controls hit Nvidia and AI stocks, Dec. 22, 2026</a></li>
<li><a href="https://pro.thestreet.com/stock-market-today/2026-12-22">TheStreet Pro, Stock market today (midday), Dec. 22, 2026</a></li>
<li><a href="https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-22">BabyPips, Financial and forex market recap, Dec. 22, 2026</a></li>
<li><a href="https://www.insiderfinance.io/stock-futures">InsiderFinance, Stock futures (4:51 p.m. ET, Dec. 22, 2026)</a></li>
<li><a href="https://globaloilshock.com/en/news/brent-crude-price-tankers-hit-iraq-uae-22-december-2026/">Global Oil Shock, Brent crude: $93.90 close as tanker attacks spread, Dec. 22, 2026</a></li>
<li><a href="https://tradingeconomics.com/commodity/copper">Trading Economics, Copper, Dec. 22, 2026</a></li>
<li><a href="https://www.tokenpost.com/news/investing/80766">TokenPost, Bitcoin climbs 5.38% to $47,288, Dec. 22, 2026</a></li>
<li><a href="https://globaleye24.com/news/bitcoin-tops-47-000-as-110m-of-shorts-are-liquidated-6612">Global Eye 24, Bitcoin tops $47,000 as $110M of shorts are liquidated, Dec. 22, 2026</a></li>
<li><a href="https://bitcoinfoundation.org/news/bitcoin/bitcoin-jumps-to-50k-as-anthropics-claude-notes-fuel-rally-narrative/">Bitcoin Foundation news, Bitcoin jumps as Anthropic's notes fuel rally narrative, Dec. 22, 2026</a></li>
<li><a href="https://newstodayworld.org/entertainment-news/2026/12/22/daily-crypto-news-december-22-2026/">Newstodayworld, Daily crypto news, Dec. 22, 2026 (ETF flows)</a></li>
<li><a href="https://mlq.ai/news/reckitt-sinks-77-and-bkw-11-as-european-stocks-rise-for-a-fourth-day">MLQ.ai, Reckitt sinks 7.7% and BKW 11% as European stocks rise for a fourth day, Dec. 22, 2026</a></li>
<li><a href="https://www.ad-hoc-news.de/boerse/news/marktberichte/dax-closes-0-64-prozent-higher-at-25-951-22-amid-sector-rotation/70695873">ad-hoc-news, DAX closes 0.64% higher at 25,951.22, Dec. 22, 2026</a></li>
<li><a href="https://www.world-today-news.com/european-stocks-rise-banks-offset-chip-selloff-surges-red/">World Today News, European stocks rise as banks offset chip sell-off, Dec. 22, 2026</a></li>
<li><a href="https://www.bnnbloomberg.ca/business/international/2026/12/22/global-shares-are-mixed-after-us-approves-chip-exports-controls-on-china/">AP via BNN Bloomberg, Global shares are mixed after US approves chip export controls on China, Dec. 22, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 22, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 22, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 22, 2026</a></li>
<li><a href="https://tradingeconomics.com/south-africa/currency">Trading Economics, South African rand, Dec. 22, 2026</a></li>
<li><a href="https://www.withinnigeria.com/2026/12/20/dollar-to-naira-today-december-20-2026-official-nfem-rate-at-%E2%82%A61399-black-market-sells-at-%E2%82%A61530/">WithinNigeria, Dollar to naira today, Dec. 20, 2026</a></li>
<li><a href="https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026">BusinessTech Africa, Breaking news today, Dec. 22, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/treasury-wrap-t-note-futures-h7-settle-1-tick-lower-106-06">Newsquawk, Treasury wrap (auction calendar), Dec. 18, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/stocks-close-sp500-fourth-gain-10-year-back-above-5-percent-december-21-2026">The Company Chronicle, Dec. 21, 2026 (holiday trading hours)</a></li>
<li><a href="https://www.riotimesonline.com/africa-intelligence-brief-monday-december-21-2026">The Rio Times, Africa intelligence brief, Dec. 21, 2026 (Africa calendar)</a></li>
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
      (e.audio&&e.audio.src?'<figure class="song" style="margin:20px 0 24px;max-width:68ch"><figcaption class="meta" style="margin-bottom:8px">Song for today: <strong>'+esc(e.audio.title||'')+'</strong>'+(e.audio.note?' &middot; '+esc(e.audio.note):'')+'</figcaption><audio controls preload="none" style="width:100%" src="'+esc(e.audio.src)+'">Your browser cannot play this audio.</audio></figure>':'')+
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
 ('Dec 21, 2026', 'Senegal', 'IMF approves a $2 billion programme for Senegal as a joint analysis finds its debt in distress', "The IMF board approved a 36-month lending arrangement worth about $2 billion for Senegal on Monday, December 21, giving immediate access to about $365.6 million, according to Reuters as summarised by the Africa Growth Brief. The deal follows a staff-level agreement on September 1 for about $2.2 billion. A joint IMF and World Bank debt analysis found Senegal in external and overall debt distress, with public debt near 112.4% of GDP at the end of 2025, and said the debt is unsustainable without relief. The programme targets external debt at 55% of GDP in present-value terms by the end of 2031.", "Why it matters: the money ends a long gap in IMF support after Senegal's hidden-debt revelations, but the distress finding points toward some form of debt relief; holders of Senegal's Eurobonds should watch for any restructuring terms.", 'Africa Growth Brief (citing Reuters and the IMF)', 'https://africagrowthintelligence.substack.com/p/africa-growth-brief-senegal-gets'),
 ('Dec 21, 2026', 'Ghana', 'Fidelity Bank Ghana lists on the Ghana Stock Exchange after a GH¢1.65 billion IPO', "Fidelity Bank Ghana began trading on the Ghana Stock Exchange on December 21 under the ticker FBG. Its initial public offering raised GH¢1.65 billion by selling 160 million shares at GH¢10 each, and applications reached 103.1% of the target, according to BusinessTech Africa's daily round-up.", "Why it matters: it is one of the larger bank listings in West Africa this year and adds depth to a small exchange; an offer that was only just covered also shows local investors are still cautious after Ghana's debt restructuring.", 'BusinessTech Africa', 'https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026'),
 ('Dec 22, 2026', 'Nigeria', 'Oando and NNPC sign power deals worth about $2.1 billion for the Okpai plant', "Oando and the state oil company NNPC signed bilateral power purchase agreements for 430 megawatts from the Okpai power plant in Delta State. The deals are projected to bring in about $210 million a year over 10 years, about $2.1 billion in total, and still need regulatory approval, BusinessTech Africa reported. Separately, Nigeria's Critical Minerals Financing Corporation and Greta Minerals signed a preliminary agreement to study a lithium carbonate refinery with capacity of 18,270 tonnes a year.", "Why it matters: bilateral contracts with paying offtakers are how Nigerian generators try to get around a grid where bills often go unpaid; if approved, they give Oando, which is listed in Lagos, a steadier stream of dollar-linked revenue.", 'BusinessTech Africa', 'https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026'),
 ('Dec 22, 2026', 'South Africa', "Sanlam's R58 billion buyout of Santam sets its January timetable", "Sanlam is buying out the minority shareholders of insurer Santam at R505 a share in cash, a deal that values Santam at about R58 billion. Santam's last day of trading is January 5, 2027, its shares are suspended on January 6, shareholders are paid on January 11, and the listings end at the start of trade on January 12, according to BusinessTech Africa.", "Why it matters: one of the JSE's best-known insurers leaves the market, so investors who hold Santam for its dividend need to plan where to put the cash; it also continues the trend of large South African companies delisting.", 'BusinessTech Africa', 'https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026'),
 ('Dec 22, 2026', 'Botswana', "Botswana's economy shrinks 1.3% as diamond output falls", "Botswana's GDP fell 1.3% from a year earlier in the third quarter of 2026, after an upwardly revised 8.8% expansion in the second quarter. Mining output fell 16.9%, with diamond production down 18.6% because of maintenance at the Orapa mine, BusinessTech Africa reported.", "Why it matters: Botswana depends on diamonds for most of its exports and much of its revenue, so a weak quarter strains the budget and the pula; it is a reminder of the risk of single-commodity economies while natural-diamond demand stays soft.", 'BusinessTech Africa', 'https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026'),
 ('Dec 16, 2026', 'Nigeria', 'African Development Bank approves $400 million to bring solar power to 7.5 million Nigerians', "The African Development Bank's board approved a $400 million loan on December 15, announced on December 16, for the first Nigerian phase of its Desert to Power solar programme. It aims to reach about 7.5 million people, including more than 1.5 million households and 250,000 small businesses, through solar mini-grids linked to the national network, standalone systems for remote communities and solar hybrid systems at hospitals and universities. Performance-linked subsidies are meant to attract private developers, and the bank expects to mobilise about $450 million of private and local-currency capital, an expectation rather than a commitment.", "Why it matters: nearly 86 million Nigerians lack electricity, so subsidised mini-grid tenders create a pipeline of projects for solar developers and their lenders; the targets are for an approved loan, not delivered connections.", 'The Rio Times', 'https://www.riotimesonline.com/afdb-400-million-nigeria-electricity-desert-to-power-2026'),
 ('Dec 18, 2026', 'Zimbabwe and South Africa', "Implats to take full control of Zimbabwe's Mimosa platinum mine for $220 million", "Impala Platinum (Implats) agreed on December 18 to buy Sibanye-Stillwater's 50% of Mimosa, a platinum mine on Zimbabwe's Great Dyke, for $220 million in cash, according to notices on the JSE. The deal lifts Implats' managed output by about 123,000 ounces to about 245,000 ounces a year of 6E concentrate. It needs regulatory approvals and is expected to close in the second quarter of 2027. Sibanye called Mimosa a mature, non-operated asset and said the sale supports lower debt; it noted the mine needs investment in its North Hill project.", 'Why it matters: it is one of the larger mining deals in Zimbabwe this year and concentrates the mine under one owner that must fund the next phase; investors in Implats get more Zimbabwean exposure, with the country risk that comes with it.', 'The Rio Times', 'https://www.riotimesonline.com/implats-buys-rest-of-mimosa-zimbabwe-platinum-mine/'),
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
<div class="dateline"><span class="meta">Updated Tuesday, December 22, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>The IMF approved a $2 billion programme for Senegal, but a joint IMF and World Bank analysis says its debt, near 112% of GDP, is unsustainable without relief. South Africa's Reserve Bank holds at 7.25%, with its next decision on January 28, and Zambia's December inflation is due on December 24.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Fidelity Bank Ghana listed in Accra after a GH¢1.65 billion IPO that was just covered. In Johannesburg, Santam's last trading day is January 5 as Sanlam completes its R58 billion buyout. The JSE All Share rose 1.11% to 109,436.22 and Nigeria's NGX All Share 0.21% to 226,299.47 on Monday.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>Power leads: the African Development Bank's $400 million Desert to Power loan for Nigerian solar mini-grids, and Oando's 430-megawatt supply deals with NNPC worth about $2.1 billion over 10 years, subject to approval. In mining, Implats is buying the other half of Zimbabwe's Mimosa platinum mine for $220 million.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Brent jumped to $93.90 on attacks on tankers around the Gulf, which helps exporters such as Nigeria but raises import bills elsewhere. The rand weakened to about 17.81 per dollar, its weakest since August 2025, and the naira trades at about ₦1,399 officially and ₦1,530 on the parallel market. Botswana's 1.3% contraction shows how exposed diamond economies are. US 10-year yields near 5% and rising European and Japanese rates push up refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
