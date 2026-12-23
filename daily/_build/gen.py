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

rows = [("S&amp;P 500", "7,378.44", "+0.82%"), ("Dow 30", "50,106.46", "+0.65%"),
        ("Nasdaq Composite", "25,028.96", "+1.14%"), ("Russell 2000", "2,686.51", "+0.36%"),
        ("VIX (volatility)", "15.77", "−1.58 pts"), ("2-year Treasury yield", "4.87%", "+1 bp"),
        ("10-year Treasury yield", "5.02%", "−1 bp"), ("30-year Treasury yield", "5.41%", "−1 bp"),
        ("US dollar index (10:24 a.m. ET)", "106.38", "+0.27%"),
        ("Bitcoin (about 4 p.m. ET, 24-hour change)", "$46,973", "−2.10%"),
        ("Ether (3:45 a.m. ET, change since midnight UTC)", "$1,519", "−1.66%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, Mar 2027)", "7,453.50", "+70.00 (+0.95%)"),
                ("E-mini Nasdaq 100 (CME, Mar 2027)", "28,198.50", "+384.00 (+1.38%)"),
                ("E-mini Dow (CBOT, Mar 2027)", "50,564", "+390 (+0.78%)"),
                ("E-mini Russell 2000 (CME, Mar 2027)", "2,714.7", "+17.9 (+0.66%)"),
                ("WTI crude oil (NYMEX, Feb 2027, settlement)", "$81.29", "−$3.05 (−3.6%)"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$90.65", "−$3.25 (−3.5%)"),
                ("Gold (COMEX, front month, late quote)", "$3,635.80", "+$28.50 (+0.79%)"),
                ("Silver (late quote)", "$42.20", "+1.48%"),
                ("Copper (COMEX, late quote)", "$5.44/lb", "+0.96%"),
                ("Natural gas (NYMEX, late quote)", "$3.554/MMBtu", "−0.71%"),
                ("10-year Treasury note (CBOT)", "not available", "")]
futures_note = ("Figures are for Wednesday, December 23. The E-mini prices are March 2027 contracts quoted at 4:59 p.m. ET by InsiderFinance, after the cash close, not settlements. "
                "WTI and Brent are February-contract settlements as reported by Rigzone (Bloomberg); the Seoul Economic Daily gives the same prices, and our dollar changes are measured from Tuesday's settlements. "
                "Gold is the Yahoo Finance front-month quote (GC=F) on its live markets page late in the session; it implies a Tuesday reference price of $3,607.30, a little below the late quote we used yesterday. "
                "Silver, copper and natural gas are Trading Economics' latest readings, which do not name the contract or give a time; spot silver had fallen about 2.4% in Asian trading before recovering (CNBC TV18). "
                "We could not source a price for the 10-year T-note future. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Wednesday, December 23, 2026 · after the US close</span><span class="badge badge--closed">Tech bounces back: the S&amp;P 500 gains 0.82% to 7,378 and the Nasdaq 1.14% as Anthropic jumps 11% and Nvidia 4%, despite core PCE inflation at 3.4%; oil drops about 3.5% after Trump rules out immediate action on Iran, and the US and China extend their tariff truce</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Wednesday's close</h2></div>
<p class="notice">Figures are Wednesday, December 23 closes unless a time is given. Stock index closes, the VIX and bitcoin are from Yahoo Finance's live markets page; the Seoul Economic Daily matches the S&amp;P 500, Dow and Nasdaq. Treasury yields are Trading Economics' end-of-day readings; Yahoo Finance had the 10-year at 5.03%, up 2 basis points, and Quartz reported 5.024% after the inflation data, so the day's change is within a couple of basis points either way. The dollar index is the Daily Letter's 10:24 a.m. ET reading, after the inflation report, not a close. Bitcoin is Yahoo Finance's reading at about 4 p.m. ET; GNcrypto had it near $46,941 at 12:23 p.m. ET. Ether is Ukrmedia's early-morning reading, the latest we could source. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Tech bounced back after Tuesday's chip sell-off. The S&amp;P 500 rose 60.37 points (0.82%) to 7,378.44, the Nasdaq Composite 282.98 points (1.14%) to 25,028.96, the Dow 325.23 points (0.65%) to 50,106.46 and the Russell 2000 0.36% to 2,686.51 (Yahoo Finance, Seoul Economic Daily). The US and China agreed to extend their tariff truce, due to expire on January 10, by six months to July 10; President Trump warned that the chip export-control bill could set off a large trade war with China and said only Nvidia's Blackwell and the most advanced chips should be protected (Seoul Economic Daily).</li>
<li>Anthropic jumped 10.92% to $152.91, the Nasdaq 100's best performer, recovering from an 11% drop over Monday and Tuesday, and Nvidia rose 4.36% to $140.81 (Yahoo Finance). The Philadelphia semiconductor index gained 1.75% and Broadcom 2.75%; the New York Times reported that SpaceX plans to buy $250 billion of Nvidia chips (Seoul Economic Daily). CoreWeave rose 6.6% and Super Micro Computer 5.5%, while IonQ fell 4.6% and eBay 2.8% (Unusual Whales). Rare-earth miners MP Materials and USA Rare Earth rose about 6% and 7% on reports that Beijing is weighing new export curbs, and Trump Media fell 7% (Yahoo Finance).</li>
<li>Inflation stayed hot. November PCE prices rose 0.1% on the month and 3.8% on the year, against forecasts of flat and 3.7%; core PCE rose 0.2% and 3.4%, against 3.3% expected, the highest since November 2023. Third-quarter growth was confirmed at a 4.3% annual rate, and new home sales fell to a 562,000 annual pace, the lowest since September 2022 (Yahoo Finance). The Atlanta Fed's GDPNow estimate for the fourth quarter fell to 0.78% from 1.47% (Unusual Whales).</li>
<li>Sectors: every sector fund closed higher. Industrials (XLI) and technology (XLK) led, each up 1.3%, followed by real estate and materials at 0.9%; energy (XLE) lagged, up just 0.1% as oil fell (Unusual Whales).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin gave back part of Tuesday's jump: it was at $46,973 at about 4 p.m. ET, down 2.10% over 24 hours (Yahoo Finance). It dipped toward $46,000 after the inflation report, and traders put the odds of a January Fed hike at about 85% (GNcrypto). Ether was at $1,519 early on Wednesday, down 1.66% since midnight UTC (Ukrmedia).</li>
<li>More than $611 million of leveraged crypto positions were liquidated over 24 hours, about 64% of them bets on falling prices, and more than $9 billion of bitcoin options expire on Deribit on December 25 (GNcrypto). Bitcoin has lost nearly half its value this year (GNcrypto).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil fell for the first time in six sessions after President Trump said there were no immediate plans for further attacks on Iran. Brent's February contract settled 3.5% lower at $90.65 and WTI's February contract 3.6% lower at $81.29 (Rigzone). US crude inventories rose 828,000 barrels in the week to December 18, against expectations of a 764,000-barrel draw (Seoul Economic Daily); gasoline stocks rose 877,000 barrels and distillates 1.7 million (Rigzone).</li>
<li>Metals firmed late in the day: front-month gold was up 0.79% at $3,635.80 (Yahoo Finance), silver up 1.48% at about $42.20 and copper up 0.96% at about $5.44 a pound (Trading Economics). Natural gas slipped 0.71% to about $3.55 per million BTU, with output near a record and mild weather forecasts (Trading Economics).</li>
<li>Stock index futures kept rising after the close: at 4:59 p.m. ET the March E-mini Nasdaq 100 was up 1.38% and the E-mini S&amp;P 500 0.95% (InsiderFinance).</li>
<li>Agriculture: we found no notable crop news today.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, fell 1.58 points (9.09%) to 15.77 (Yahoo Finance).</li>
<li>CME FedWatch showed an 82.7% chance of a Fed rate hike in January (Yahoo Finance); GNcrypto put the odds at about 85% after the inflation data.</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe rallied before Christmas, led by banks, builders and carmakers as oil fell (ad-hoc-news). Germany's DAX rose 1.41% to 26,305.62 (ad-hoc-news), France's CAC 40 1.07% to 8,355.68, with Stellantis up 2.91% (ad-hoc-news), and the FTSE 100 105.10 points (1.0%) to 10,907.42, a two-week high, as Imperial Brands jumped 6.7% after Altria and Japan Tobacco raised their cash offer (Share Talk). The STOXX 600 reached a two-week high (Reuters via ad-hoc-news); it was up 0.71% at 655.14 in the morning, with Alstom up 5% on a Brazilian rail contract (Devdiscourse). We could not fetch its closing level.</li>
<li>Asia split on the chip bill: Taiwan's Taiex fell 3.61% to 37,271.13 as TSMC lost 3.73%, and Japan's Nikkei 1.34% to 60,196.63 as Advantest and Tokyo Electron fell. South Korea's Kospi rose 0.97% to 5,223.44 after Trump said "we'll see" on the bill, Hong Kong's Hang Seng gained 2.15% as Tencent and Alibaba rose, Australia's ASX 200 rose 0.88% and the Shanghai Composite slipped 0.3% (Nero Signal). We could not source Indian closes.</li>
<li>Central banks: the Bank of Japan, which raised its rate to 1.5% this month, faces core inflation at a one-year high of 2.6% (Trading Economics), and Governor Ueda speaks on December 24 (Vanderbilt Report). Markets expect another quarter-point ECB hike (Trading Economics). The South African Reserve Bank holds at 7.25%, and traders have scaled back bets on a January hike (Trading Economics). Nigeria's central bank has asked a court to dismiss the ₦700 billion foreign-exchange forwards suit brought by Dangote, BUA and the Manufacturers Association of Nigeria, and its composite PMI rose to 54.6 in December (Proshare).</li>
<li>Africa: Nigeria's NGX All Share rose 0.10% to 226,831.47 on Wednesday (Investdata); South Africa's JSE All Share rose 0.34% to 109,810.70 on Tuesday (Proshare).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar rose after the inflation data: at 10:24 a.m. ET the dollar index was at 106.38, up from 106.09, the euro had fallen to 1.0666, the pound to 1.2744 and the dollar had risen to 161.86 yen (Daily Letter).</li>
<li>South Africa's rand was little changed at about 17.79 per dollar (Trading Economics). Nigeria's naira weakened on Tuesday to a weighted average of ₦1,398.59 per dollar on the official market, closing at ₦1,403, while parallel-market dealers sold at about ₦1,500 to ₦1,530 (WithinNigeria, Proshare). See the African currencies tab on the live board for the shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields barely moved despite the hot inflation data: the 2-year ended at 4.87%, the 10-year at 5.02% and the 30-year at 5.41% (Trading Economics; Yahoo Finance had the 10-year at 5.03%).</li>
<li>Abroad, Germany's 10-year Bund yield rose about 2 basis points to 3.25%, its highest since December 3, the UK 10-year gilt about 2 basis points to 5.05%, and Japan's 10-year yield about 1 basis point to 2.73% (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>The SPDR S&amp;P 500 ETF (SPY) rose 0.8% to $734.44, the Invesco QQQ 1.2% to $677.26 and the iShares Russell 2000 (IWM) 0.4% (Unusual Whales).</li>
<li>US spot bitcoin ETFs lost a net $77.3 million on Tuesday, led by Bitwise's BITB ($45 million), and spot ether ETFs lost $32.5 million, all from BlackRock's ETHA, ending a three-day run of inflows (TheCryptoBasic, citing Farside Investors).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Thursday, December 24: US stocks close early at 1:00 p.m. ET and bond markets at 2:00 p.m.; it is the last trading day for CME's December bitcoin futures, and Bank of Japan Governor Ueda speaks (Vanderbilt Report).</li>
<li>Friday, December 25: US, UK and most European markets are closed for Christmas; Deribit's quarterly bitcoin options expire at 08:00 UTC (Vanderbilt Report). Next week, December 28 to January 1, has no major US data or earnings listed; bond markets close early on December 31 and markets are closed on January 1 (Vanderbilt Report).</li>
<li>Africa: Zambia's December inflation is due on December 24 (The Rio Times). Nigeria's markets are closed on December 25 and 28 and January 1, and Oyo State's ₦200 billion bond offer closes on December 24 (Proshare). Santam's last trading day is January 5 (BusinessTech Africa), and the SARB decides on rates on January 28 (The Rio Times).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://finance.yahoo.com/markets/live/stock-market-today-wednesday-december-23-dow-sp-500-nasdaq-090642629.html">Yahoo Finance, Stock market today: Dow, S&amp;P 500, Nasdaq gain as tech rebounds, Anthropic stock surges, Dec. 23, 2026</a></li>
<li><a href="https://en.sedaily.com/world/2026/12/24/wall-street-rebounds-on-tech-gains-us-china-extend-tariff">Seoul Economic Daily, Wall Street rebounds on tech gains; U.S., China extend tariff truce six months, Dec. 24, 2026</a></li>
<li><a href="https://unusualwhales.com/news/stock-market-close-anthropic-tech-rally-2026-12-23">Unusual Whales, Stocks rise as Anthropic jumps 10.9% and tech leads, Dec. 23, 2026</a></li>
<li><a href="https://www.insiderfinance.io/stock-futures">InsiderFinance, Stock futures (4:59 p.m. ET, Dec. 23, 2026)</a></li>
<li><a href="https://www.rigzone.com/news/oil_falls_as_trump_eases_iran_strike_fears-23-dec-2026-185394-article">Rigzone, Oil falls as Trump eases Iran strike fears, Dec. 23, 2026</a></li>
<li><a href="https://tradingeconomics.com/commodity/natural-gas">Trading Economics, Natural gas and commodities, Dec. 23, 2026</a></li>
<li><a href="https://www.tradingview.com/news/cnbctv:10e2aa4dc094b:0/">CNBC TV18 via TradingView, Gold and silver, Dec. 23, 2026</a></li>
<li><a href="https://www.gncrypto.news/news/bitcoin-nears-47000-as-us-inflation-boosts-rate-hike-bets/">GNcrypto, Bitcoin nears $47,000 as US inflation boosts rate-hike bets, Dec. 23, 2026</a></li>
<li><a href="https://ukrmedia.news/en/economics/crypto-prices-december-23-2026/">Ukrmedia, Bitcoin dips to $47,223 as altcoins fall ahead of US data, Dec. 23, 2026</a></li>
<li><a href="https://thecryptobasic.com/2026/12/23/bitcoin-and-ethereum-etfs-lose-109-8-million-as-ethereums-three-day-inflow-streak-ends/">TheCryptoBasic, Bitcoin and Ethereum ETFs lose $109.8 million, Dec. 23, 2026</a></li>
<li><a href="https://dailyletter.us/story/dollar-climbs-106-38-after-core-inflation-rises-3-4-percent-pound-falls-1-2744-dollars">Daily Letter, Dollar climbs to 106.38 after core inflation rises to 3.4%, Dec. 23, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-states/30-year-bond-yield">Trading Economics, US Treasury yields, Dec. 23, 2026</a></li>
<li><a href="https://qz.com/treasury-yields-pce-inflation-hotter-expected-122326">Quartz, Treasury yields edge up as PCE inflation runs hotter than expected, Dec. 23, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield (with US, UK and German yields), Dec. 23, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield/news/605945">Trading Economics, Germany 10-year Bund yield, Dec. 23, 2026</a></li>
<li><a href="https://www.ad-hoc-news.de/boerse/news/marktberichte/dax-closes-1-41-prozent-higher-at-26-305-62-on-christmas-rally/70697751">ad-hoc-news, DAX closes 1.41% higher at 26,305.62, Dec. 23, 2026</a></li>
<li><a href="https://www.ad-hoc-news.de/boerse/news/marktberichte/cac-40-closes-1-07-prozent-higher-at-8-355-68-on-wednesday/70698259">ad-hoc-news, CAC 40 closes 1.07% higher at 8,355.68, Dec. 23, 2026</a></li>
<li><a href="https://www.share-talk.com/ftse-100-climbs-to-two-week-high-as-santa-rally-gathers-pace/">Share Talk, FTSE 100 climbs to two-week high, Dec. 23, 2026</a></li>
<li><a href="https://www.devdiscourse.com/article/international/4025035-european-shares-hit-two-week-high-lifted-by-banks-industrials-oil-slips">Devdiscourse, European shares hit two-week high, Dec. 23, 2026</a></li>
<li><a href="https://nerosignal.substack.com/p/stop-reading-asia-as-one-ai-trade">Nero Signal, Inside the session that split chip exporters from software buyers, Dec. 23, 2026</a></li>
<li><a href="https://tradingeconomics.com/south-africa/currency">Trading Economics, South African rand, Dec. 23, 2026</a></li>
<li><a href="https://www.withinnigeria.com/2026/12/23/dollar-to-naira-today-december-23-2026-black-market-cbn-and-nfem-exchange-rates/">WithinNigeria, Dollar to naira today, Dec. 23, 2026</a></li>
<li><a href="https://proshare.co/articles/nigeria-in-1min-economic-business-and-financial-market-headlines-231226">Proshare, Nigeria in 1min, Dec. 23, 2026</a></li>
<li><a href="https://investdata.com.ng/ngx-indices-performance-for-december-23-2026/">Investdata, NGX indices performance, Dec. 23, 2026</a></li>
<li><a href="https://vanderbiltreport.com/week-ahead-december-21-27-2026/">Vanderbilt Report, The week ahead: Dec. 21–27, 2026</a></li>
<li><a href="https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026">BusinessTech Africa, Breaking news today, Dec. 22, 2026 (Santam timetable)</a></li>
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
 ('Dec 23, 2026', 'Nigeria', 'NNPC and UTM take a $2.5 billion investment decision on Nigeria\'s first floating LNG plant', "NNPC and UTM FLNG Limited took the final investment decision on a $2.5 billion floating liquefied natural gas project at a ceremony at NNPC Towers that included the Delta State government, Nairametrics reported. The facility is designed to produce 1.8 million tonnes a year, 1.5 million tonnes of LNG and 300,000 tonnes of natural gas liquids, from about 200 million standard cubic feet a day of gas from the Yoho field in OML 104, operated by Seplat's subsidiary SEPNU. It will sit about 60 km off Akwa Ibom State, is expected to sail to Nigeria in the fourth quarter of 2030 and targets first gas in the second quarter of 2031. All its LPG output is earmarked for Nigeria, and it is expected to create about 7,000 direct and indirect jobs. The report did not describe how the project is financed.", 'Why it matters: it is a large new gas export project led by a Nigerian company and a step in cutting gas flaring; first gas is more than four years away, so contractors and lenders should watch how the financing is put together.', 'Nairametrics', 'https://nairametrics.com/2026/12/23/nnpc-utm-flng-take-fid-on-2-5-billion-floating-lng-project/'),
 ('Dec 22, 2026', 'Ghana, Côte d\'Ivoire and Nigeria', 'ECOWAS development bank approves refinery, cashew and bank financing', "The ECOWAS Bank for Investment and Development (EBID) approved three financings at its 102nd board session, according to a release datelined Lomé, December 22. They are a $50 million facility for the expansion of the Sentuo Oil Refinery in Tema, Ghana, from 40,000 to 100,000 barrels a day; 9.731 billion CFA francs for a POMACI SA plant in Sinématiali, Côte d'Ivoire, that will process cashew apples and is expected to create about 3,000 direct and indirect jobs; and a $30 million credit line to Nigeria's Optimus Bank for medium-term business loans.", 'Why it matters: regional lenders are funding refining capacity that could cut West Africa\'s fuel imports and adding value to cashew crops that are mostly exported raw; the credit line gives smaller Nigerian businesses longer-term loans.', 'Financial Afrik', 'https://www.financialafrik.com/en/2026/12/23/the-ecowas-bank-for-investment-and-development-boosts-economic-transformation-in-west-africa-through-new-financing-in-energy-agro-industry-and-the-private-sector/'),
 ('Dec 23, 2026', 'Nigeria', 'Nigerian business activity expands for a seventh month as bank credit grows 16%', "The Central Bank of Nigeria's composite PMI rose to 54.6 in December from 54.3, a seventh straight month of expansion, with 28 of 32 subsectors growing, Proshare reported. Credit to the private sector rose 16% from a year earlier to ₦86.61 trillion in November. Thirty-three banks have raised a combined ₦4.65 trillion in their recapitalisation, and Access Bank said it will not redeem its $500 million perpetual notes on their January 2027 call date. The naira closed Tuesday at ₦1,403 per dollar on the official market, and the NGX All Share rose 0.10% to 226,831.47 on Wednesday (Investdata).", 'Why it matters: steady expansion and credit growth support bank and consumer stocks, but a weakening naira and Access Bank\'s decision not to call its notes are reminders that dollar funding is still costly.', 'Proshare', 'https://proshare.co/articles/nigeria-in-1min-economic-business-and-financial-market-headlines-231226'),
 ('Dec 22, 2026', 'Nigeria', 'Oando and NNPC sign power deals worth about $2.1 billion for the Okpai plant', "Oando and the state oil company NNPC signed bilateral power purchase agreements for 430 megawatts from the Okpai power plant in Delta State. The deals are projected to bring in about $210 million a year over 10 years, about $2.1 billion in total, and still need regulatory approval, BusinessTech Africa reported. Separately, Nigeria's Critical Minerals Financing Corporation and Greta Minerals signed a preliminary agreement to study a lithium carbonate refinery with capacity of 18,270 tonnes a year.", "Why it matters: bilateral contracts with paying offtakers are how Nigerian generators try to get around a grid where bills often go unpaid; if approved, they give Oando, which is listed in Lagos, a steadier stream of dollar-linked revenue.", 'BusinessTech Africa', 'https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026'),
 ('Dec 22, 2026', 'South Africa', "Sanlam's R58 billion buyout of Santam sets its January timetable", "Sanlam is buying out the minority shareholders of insurer Santam at R505 a share in cash, a deal that values Santam at about R58 billion. Santam's last day of trading is January 5, 2027, its shares are suspended on January 6, shareholders are paid on January 11, and the listings end at the start of trade on January 12, according to BusinessTech Africa.", "Why it matters: one of the JSE's best-known insurers leaves the market, so investors who hold Santam for its dividend need to plan where to put the cash; it also continues the trend of large South African companies delisting.", 'BusinessTech Africa', 'https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026'),
 ('Dec 22, 2026', 'Botswana', "Botswana's economy shrinks 1.3% as diamond output falls", "Botswana's GDP fell 1.3% from a year earlier in the third quarter of 2026, after an upwardly revised 8.8% expansion in the second quarter. Mining output fell 16.9%, with diamond production down 18.6% because of maintenance at the Orapa mine, BusinessTech Africa reported.", "Why it matters: Botswana depends on diamonds for most of its exports and much of its revenue, so a weak quarter strains the budget and the pula; it is a reminder of the risk of single-commodity economies while natural-diamond demand stays soft.", 'BusinessTech Africa', 'https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026'),
 ('Dec 21, 2026', 'Senegal', 'IMF approves a $2 billion programme for Senegal as a joint analysis finds its debt in distress', "The IMF board approved a 36-month lending arrangement worth about $2 billion for Senegal on Monday, December 21, giving immediate access to about $365.6 million, according to Reuters as summarised by the Africa Growth Brief. The deal follows a staff-level agreement on September 1 for about $2.2 billion. A joint IMF and World Bank debt analysis found Senegal in external and overall debt distress, with public debt near 112.4% of GDP at the end of 2025, and said the debt is unsustainable without relief. The programme targets external debt at 55% of GDP in present-value terms by the end of 2031.", "Why it matters: the money ends a long gap in IMF support after Senegal's hidden-debt revelations, but the distress finding points toward some form of debt relief; holders of Senegal's Eurobonds should watch for any restructuring terms.", 'Africa Growth Brief (citing Reuters and the IMF)', 'https://africagrowthintelligence.substack.com/p/africa-growth-brief-senegal-gets'),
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
<div class="dateline"><span class="meta">Updated Wednesday, December 23, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Senegal's new $2 billion IMF programme comes with a finding that its debt, near 112% of GDP, is unsustainable without relief. In Nigeria, banks have raised ₦4.65 trillion in new capital, but Access Bank will not call its $500 million perpetual notes in January. South Africa's Reserve Bank holds at 7.25%, with its next decision on January 28, and Zambia's December inflation is due on December 24.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Nigeria's NGX All Share edged up 0.10% to 226,831.47 on Wednesday, and Oyo State's ₦200 billion bond offer closes on December 24. In Johannesburg, the JSE All Share rose 0.34% to 109,810.70 on Tuesday, and Santam's last trading day is January 5 as Sanlam completes its R58 billion buyout.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>Gas and power lead: the $2.5 billion UTM floating LNG project off Akwa Ibom reached its investment decision, and Oando signed 430-megawatt supply deals with NNPC worth about $2.1 billion over 10 years, subject to approval. The ECOWAS development bank approved $50 million to expand Ghana's Sentuo refinery, a cashew-processing plant in Côte d'Ivoire and a $30 million credit line for Nigeria's Optimus Bank.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Brent fell back to $90.65 after President Trump ruled out immediate action on Iran, a reminder that oil-linked budgets swing with headlines. The naira closed Tuesday at ₦1,403 officially and about ₦1,500 to ₦1,530 on the parallel market, and the rand traded near 17.79 per dollar. Botswana's 1.3% contraction shows how exposed diamond economies are. US core inflation at 3.4% keeps a January Fed hike likely and US 10-year yields near 5%, which raises refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
