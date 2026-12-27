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

rows = [("S&amp;P 500", "7,430.93", "+0.71%"), ("Dow 30", "50,539.15", "+0.86%"),
        ("Nasdaq Composite", "25,187.15", "+0.63%"), ("Russell 2000", "2,701.40", "+0.47%"),
        ("VIX (volatility)", "14.86", "−0.82 pts"), ("2-year Treasury yield", "4.86%", "−1 bp"),
        ("10-year Treasury yield", "5.03%", "+1 bp"), ("30-year Treasury yield", "5.44%", "+2 bp"),
        ("US dollar index (late reading)", "106.20", "−0.15%"),
        ("Bitcoin (Sun, Dec 27, 21:17 UTC, 24-hour change)", "$49,800", "+1.0%"),
        ("Ether (Sun, Dec 27, 21:17 UTC, 24-hour change)", "$1,589", "+0.7%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, Mar 2027)", "7,494.25", "+52.75 (+0.71%)"),
                ("E-mini Nasdaq 100 (CME, Mar 2027)", "28,272.50", "+130.00 (+0.46%)"),
                ("E-mini Dow (CBOT, Mar 2027)", "50,880", "+396 (+0.78%)"),
                ("E-mini Russell 2000 (CME, Mar 2027)", "2,719.5", "+10.4 (+0.38%)"),
                ("WTI crude oil (NYMEX, Feb 2027, settlement)", "$80.93", "−$0.36 (−0.44%)"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$90.80", "+$0.15 (+0.17%)"),
                ("Gold (COMEX, front month, late quote)", "$3,646.70", "+0.78%"),
                ("Silver (late quote)", "$42.45", "+0.83%"),
                ("Copper (late quote)", "$5.45/lb", "+0.79%"),
                ("Natural gas (NYMEX, Dec 24)", "$3.437/MMBtu", "−2.99%"),
                ("10-year Treasury note (CBOT)", "not available", "")]
futures_note = ("No new settlements this weekend: US futures exchanges closed on Friday, December 25, for Christmas and the Sunday evening session had not produced new settlements when this page was written, so these are still the figures from Thursday, December 24, a shortened Christmas Eve session. Markets reopen on Monday, December 28. "
                "The E-mini prices are March 2027 contracts quoted at 1:14 p.m. ET by InsiderFinance, just after the 1 p.m. cash close, not settlements. "
                "WTI and Brent are February-contract settlements as reported by Global Oil Shock and The Circuitry; ICE and NYMEX post no settlements on December 25. "
                "Gold is the late-session front-month price given by the Motley Fool. Silver, copper and natural gas are Trading Economics' latest readings; the silver and copper quotes do not name a contract or time. "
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
<div class="dateline"><span class="meta">Sunday, December 27, 2026 · Weekend after Christmas: stock, futures, bond and currency figures are still from Thursday's half-day session · crypto and the week ahead refreshed Sunday</span><span class="badge badge--closed">Markets closed for the weekend and reopen Monday: Thursday's Santa rally left the Dow at 50,539 (+0.86%) and the S&amp;P 500 at 7,431 (+0.71%); bitcoin held just under $50,000 on Sunday, at about $49,800, up 1% on the day</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Thursday's close</h2></div>
<p class="notice">Markets were closed on Friday, December 25, for Christmas and are closed for the weekend, so there are no new stock, futures, bond or currency closes; the figures below are from Thursday. Only crypto, which trades every day, has been refreshed. Figures are Thursday, December 24 closes from the shortened session (stocks closed at 1 p.m. ET) unless a time is given. Stock index closes and points are from the Associated Press table on Yahoo Finance; N Globe and the Motley Fool match the S&amp;P 500, Dow and Nasdaq. The VIX is The Company Chronicle's figure, measured from 15.68 on Wednesday; Kalkine gave 14.83, and our Wednesday reading was 15.77, so treat the change as approximate. Treasury yields and the dollar index are Trading Economics' latest readings; the 30-year change is Trading Economics' and differs slightly from our Wednesday figure. Bitcoin and ether are the Motley Fool's Sunday readings (CoinGecko, 21:17 UTC), with 24-hour changes. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Stocks rose in a quiet half-day session before Christmas. The Dow gained 432.69 points (0.86%) to 50,539.15, the S&amp;P 500 52.49 points (0.71%) to 7,430.93, the Nasdaq Composite 158.19 points (0.63%) to 25,187.15 and the Russell 2000 12.62 points (0.47%) to 2,701.40 (AP via Yahoo Finance). For the week, the S&amp;P 500 is up 1.8%, the Dow 1.9% and the Nasdaq 1.2%; the S&amp;P 500 is up 8.6% for 2026 and about 5% below its October 6 high (AP, The Company Chronicle). China's commerce ministry confirmed the six-month extension of the US-China trade truce to July 10, 2027 (Kalkine). Volume was thin: 10.42 billion shares against a 20-day average of 18.6 billion, and advancers beat decliners almost 4 to 1 on the NYSE (N Globe).</li>
<li>Anthropic rose 2.7% to $157.05, Microsoft 1.4%, Alphabet 1.3% and Nvidia 0.7%, while Advanced Micro Devices fell 1.3%, Marvell 2.4% and the Philadelphia semiconductor index 0.90% (Motley Fool, N Globe, El Balad, StockTitan). Crypto stocks jumped with bitcoin: Strategy rose 7.3% and Coinbase 3.6% (El Balad). XPLR Infrastructure nearly doubled (+95.6%) after an Ares fund agreed to buy it for $11 a unit in cash, and Commerce.com rose 28% on a $4.15-a-share buyout by Haveli Investments; WhiteFiber fell 11.2% after cutting its cloud revenue outlook and filing to sell up to $500 million of securities (StockTitan).</li>
<li>After the close, President Trump said he would sign the bill restricting AI chip sales to China; rare-earth miners USA Rare Earth and MP Materials rose about 5.7% and 3.4% after hours, and Nvidia slipped 0.7% (StockTitan). No major US economic data was scheduled (Benzinga).</li>
<li>Sectors: communication services was the best of the 11 S&amp;P 500 sectors, up 1.2% as Meta and Alphabet rose (N Globe); utilities lagged, down 0.25%, along with consumer discretionary (Motley Fool).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Crypto was quiet again on Sunday. Bitcoin was at $49,800 at 21:17 UTC, up 1.0% over 24 hours and 6.1% over seven days, and ether at $1,589, up 0.7% (up 2.2% for the week); Solana rose 0.9% to $60.46 and XRP slipped 0.5% to $0.801 (Motley Fool). Bitcoin is still about 45% lower for 2026 and far below its record of just over $126,000 (BBN Times).</li>
<li>Coinbase has still not said how much was taken in the December 25 exploit of a bug in its deposit processing; it says the bug is patched and customer funds were not affected. Lookonchain estimates the loss at $85.6 million. Chainalysis counts nearly $9 billion stolen from crypto services in 2026 through December 8, before this incident (CryptoSlate).</li>
<li>Sentiment is still weak: the Fear and Greed Index has been in "extreme fear", reading 15 to 17 over Christmas (CryptoTicker, BBN Times). About one billion XRP unlock from Ripple's escrow on January 1 (CryptoTicker). US spot bitcoin funds report new flows from Monday (FinanceFeeds).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil was nearly flat after Wednesday's 3.5% drop. Brent's February contract settled 15 cents higher at $90.80 and WTI's February contract 36 cents lower at $80.93; attacks on tankers off Oman kept some risk premium in place, but Gulf exports are close to pre-war levels and US crude stocks rose last week (Global Oil Shock, The Circuitry). Brent is on track for a 48% gain in 2026 and WTI for 40% (The Circuitry).</li>
<li>Front-month gold rose 0.78% to $3,646.70 (Motley Fool); silver rose 0.83% to about $42.45 and copper 0.79% to about $5.45 a pound. US natural gas fell 2.99% to about $3.44 per million BTU, its lowest since December 1, on mild weather forecasts and record output (Trading Economics).</li>
<li>Stock index futures tracked the cash market: at 1:14 p.m. ET the March E-mini S&amp;P 500 was up 0.71% at 7,494.25 and the E-mini Dow 0.78% (InsiderFinance).</li>
<li>Agriculture: wheat slipped 0.64% and soybeans 0.49% (Trading Economics); we found no notable crop news today.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX fell to 14.86 from 15.68, about 5%, as the holiday calm set in (The Company Chronicle; Kalkine had 14.83).</li>
<li>CME FedWatch showed about an 85% chance of a Fed rate hike in January (Benzinga). Minutes of the Fed's December meeting are due on December 30 (Kalkine).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe edged higher in a shortened session, helped by the trade-truce news and lower oil (OnInvest). The STOXX 600 rose 0.22% to 658.49, the FTSE 100 0.36% to 10,946.32, its sixth straight gain, and the CAC 40 0.32% to 8,382.20; Germany's Xetra was closed, so the DAX stayed at Wednesday's 26,305.62 (MLQ). Imperial Brands rose 4.87% after its board said it was minded to back a £40-a-share offer from Altria and Japan Tobacco (MLQ). Journal Arta had the FTSE 100 at 10,938.00, up 0.28%.</li>
<li>Asia was mostly higher. Japan's Nikkei rose 0.70% to 60,615.39 and Hong Kong's Hang Seng 0.46% to 22,697.41 in a half-day session (Kalkine). Australia's ASX 200 rose 0.7% to 9,027, led by Fortescue, up 6.5%, as iron ore climbed 1.2% (ABC News). South Korea's Kospi was up about 0.4% and Taiwan's Taiex about 2% (OnInvest). We could not confirm Shanghai or Indian closes; sources disagreed on Shanghai's direction.</li>
<li>Central banks: no policy decisions today. The South African Reserve Bank holds at 7.25%, with its next decision on January 28, and markets still price a January Fed hike (Benzinga).</li>
<li>Africa: rating agencies upgraded several sub-Saharan sovereigns this year, but governments face $6.6 billion of bond principal in 2027 (Reuters via PrimeXBT).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar slipped: the dollar index was at 106.20, down 0.15%; the euro was at 1.0707, the pound at 1.2795 and the dollar at 161.94 yen (Trading Economics).</li>
<li>South Africa's rand firmed slightly to about 17.72 to 17.73 per dollar (Trading Economics). Nigeria's naira firmed before the holiday, closing at ₦1,400.10 per dollar on the official market on Wednesday, with interbank turnover up 46.9% to $436.55 million (Proshare); Vanguard put the last official reading at ₦1,393.41, with bureau de change quotes around ₦1,445 and street rates at ₦1,488 to ₦1,510. Ghana's cedi weakened to GH₵12.00 per dollar in the week to December 21, by Bank of Ghana rates (GNA).</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields barely moved: the 2-year ended at 4.86%, the 10-year at 5.03% and the 30-year at 5.44% (Trading Economics).</li>
<li>The UK 10-year gilt yield fell 2.2 basis points to 5.036% (MLQ). German markets were closed, leaving the Bund near 3.26%, and Japan's 10-year yield was about 2.73% (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>US funds did not trade on Friday or this weekend and reopen on Monday. On Thursday, bitcoin funds led: the iShares Bitcoin Trust (IBIT) rose 5.36%, Fidelity's FBTC 5.15% and the iShares Ethereum Trust (ETHA) 3.34% (Motley Fool).</li>
<li>US spot bitcoin ETFs took in a net $281.7 million on Thursday, December 24, their largest daily inflow since December 8 (Crypto Times), after a $19.8 million inflow on Wednesday that ended several days of withdrawals (FinanceFeeds).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Monday, December 28: US markets reopen, with the goods trade balance at 8:30 a.m. ET and the Dallas Fed manufacturing survey at 10:30 a.m. ET; the Treasury sells $69 billion of 2-year and $70 billion of 5-year notes (Kalkine). London stays closed for the Boxing Day holiday (Thrive in Markets), and Japan publishes industrial production, forecast up 1.3% (Trading Economics).</li>
<li>Tuesday, December 29: $44 billion of 7-year notes, taking the week's auctions to $183 billion (Kalkine), plus S&amp;P/Case-Shiller house prices. Wednesday, December 30: minutes of the Fed's December 8 to 9 meeting, when it raised rates, at 2 p.m. ET, and the Chicago PMI (Kalkine, Trading Economics). Thursday, December 31: the last trading day of 2026, with weekly jobless claims (FXStreet); several European markets close early or shut. Friday, January 1: markets closed for New Year's Day (Kalkine).</li>
<li>Abroad: China's official PMIs, with manufacturing expected at 49.4 and services at 49.7; the Bank of Japan's summary of opinions from its December hike; Spain's December inflation; and South Korea's trade data (Trading Economics). The Fed's next rate decision is on January 27 (MarketAlleys).</li>
<li>Africa: on December 31, Zambia (previous 6.4%), Uganda (7.2%) and Kenya (7.6%) publish December inflation and South Africa its November trade balance (The Rio Times). Fidson Healthcare's ₦20 billion bond offer closes on December 29, Nigeria's 10% free-float rule takes effect on January 4, Santam's last trading day is January 5 and Oando's ₦203.8 billion rights issue closes on January 15 (Proshare, Nairametrics, BusinessTech Africa). The SARB decides on rates on January 28.</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-182648531.html">AP via Yahoo Finance, How major US stock indexes fared Thursday 12/24/2026</a></li>
<li><a href="https://nglobenews.com/en/article/us-wall-street-christmas-eve-close-higher-trade-truce-2026-12-24">N Globe, Wall Street ends higher in shortened Christmas Eve session, Dec. 24, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/24/stock-market-today-dec-24-stocks-keep-climbing-as-easing-trade-tensions-fuel-a-santa-claus-rally/">Motley Fool, Stock market today, Dec. 24, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/24/crypto-market-today-dec-24-bitcoin-ethereum-and-solana-climb-as-wall-street-s-holiday-optimism-spills-into-crypto/">Motley Fool, Crypto market today, Dec. 24, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/stocks-close-early-trade-truce-december-24-2026">The Company Chronicle, Stocks end the Christmas Eve half-day higher, Dec. 24, 2026</a></li>
<li><a href="https://el-balad.com/17079010">El Balad, Dow Jones closes at 50,539 on Christmas Eve, Dec. 24, 2026</a></li>
<li><a href="https://www.stocktitan.net/articles/stock-market-today-live-december-24-2026">StockTitan, Stock market today, Dec. 24, 2026</a></li>
<li><a href="https://www.benzinga.com/markets/equities/26/12/64426722/stock-market-today-dow-sp-500-nasdaq-futures-rise-on-trade-truce-extension-with-china-blin-spcx-ctrx-in-focus">Benzinga, Dow, S&amp;P 500, Nasdaq futures rise on trade truce extension, Dec. 24, 2026</a></li>
<li><a href="https://kalkine.com/news/general-news/how-did-asia-and-europe-close-christmas-eve-as-the-nikkei-rose-070">Kalkine, How did Asia and Europe close Christmas Eve, Dec. 24, 2026</a></li>
<li><a href="https://www.insiderfinance.io/stock-futures">InsiderFinance, Stock futures (1:14 p.m. ET, Dec. 24, 2026)</a></li>
<li><a href="https://globaloilshock.com/en/news/brent-crude-price-tanker-hit-oman-kuwait-drones-24-december-2026/">Global Oil Shock, Brent crude price: $90.80 close as tanker is hit off Oman, Dec. 24, 2026</a></li>
<li><a href="https://thecircuitry.to/article/brent-settles-at-9080-and-wti-at-8093-as-iran-fears-ease-my22vttz">The Circuitry, Brent settles at $90.80 and WTI at $80.93, Dec. 24, 2026</a></li>
<li><a href="https://tradingeconomics.com/commodity/natural-gas">Trading Economics, Natural gas and commodities, Dec. 24, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-states/2-year-note-yield">Trading Economics, US Treasury yields and currencies, Dec. 24, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-states/30-year-bond-yield">Trading Economics, US 30-year yield and global yields, Dec. 24, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/26/crypto-market-today-dec-26-crypto-markets-show-signs-of-life-as-bitcoin-holds-near-usd50-000-heading-into-2027/">Motley Fool, Crypto market today, Dec. 26, 2026</a></li>
<li><a href="https://cryptoticker.io/en/crypto-market-december-26-2026/">CryptoTicker, Crypto market December 26, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/27/crypto-market-today-dec-27-bitcoin-holds-near-usd50-000-as-crypto-markets-search-for-direction-ahead-of-2027/">Motley Fool, Crypto market today, Dec. 27, 2026</a></li>
<li><a href="https://cryptoslate.com/coinbase-suffers-85-million-christmas-day-exploit-as-crypto-thefts-approach-9-billion-in-2026/">CryptoSlate, Coinbase suffers $85 million Christmas Day exploit, Dec. 25, 2026 (updated Dec. 26)</a></li>
<li><a href="https://www.bbntimes.com/financial/financial-bitcoin-price-today-btc-50000-christmas-day">BBN Times, Bitcoin reclaims $50,000 on Christmas Day, Dec. 25, 2026</a></li>
<li><a href="https://kalkine.com/news/general-news/what-does-the-week-ahead-hold-after-christmas-with-usd-183-billion-of-treasury-auctions-and-fed-minutes">Kalkine, The week ahead after Christmas: $183 billion of Treasury auctions and Fed minutes, Dec. 24, 2026</a></li>
<li><a href="https://tradingeconomics.com/articles/12242026175241.htm">Trading Economics, Week ahead, Dec. 28, 2026</a></li>
<li><a href="https://www.marketalleys.com/post/marketalleys-daily-brief-2026-12-26">MarketAlleys, Daily brief, Dec. 26, 2026 (Fed calendar)</a></li>
<li><a href="https://www.cryptotimes.io/2026/12/25/bitcoin-price-today-btc-retakes-50k-on-christmas-day-wiping-out-343m-in-bearish-bets/">Crypto Times, BTC retakes $50K on Christmas Day, wiping out $343M in bearish bets, Dec. 25, 2026</a></li>
<li><a href="https://www.fxstreet.com/analysis/forecasting-the-upcoming-week-nothing-but-the-fomc-minutes-202612241458">FXStreet, Forecasting the upcoming week: nothing but the FOMC minutes, Dec. 24, 2026</a></li>
<li><a href="https://nairametrics.com/2026/12/23/dangote-refinery-to-raise-free-float-to-meet-new-ngx-rules/">Nairametrics, Dangote Refinery to raise free float to meet new NGX rules, Dec. 23, 2026</a></li>
<li><a href="https://financefeeds.com/bitcoin-price-today-near-49000-on-christmas-eve-with-19-8-million-back-into-etfs/">FinanceFeeds, Bitcoin price near $49,000 as ETFs take back $19.8M, Dec. 24, 2026</a></li>
<li><a href="https://mlq.ai/news/ftse-100-and-stoxx-600-edge-higher-in-christmas-eve-half-day-as-xetra-shuts/">MLQ, FTSE 100 and STOXX 600 edge higher in Christmas Eve half day, Dec. 24, 2026</a></li>
<li><a href="https://en.oninvest.com/article/european-stocks-rose-on-christmas-eve-following-the-extension-of-the-u-s-china-truce">OnInvest, European stocks rose on Christmas Eve, Dec. 24, 2026</a></li>
<li><a href="https://journalarta.com/en/2026/12/24/ftse-100-rises-a-sixth-day-as-us-china-trade-truce-extension-lifts-holiday-trade/">Journal Arta, FTSE 100 rises a sixth day, Dec. 24, 2026</a></li>
<li><a href="https://www.abc.net.au/news/2026-12-24/asx-markets-business-news-live-updates-thursday-24-december/107534058">ABC News, ASX markets live, Dec. 24, 2026</a></li>
<li><a href="https://tradingeconomics.com/south-africa/currency">Trading Economics, South African rand, Dec. 24, 2026</a></li>
<li><a href="https://proshare.co/articles/nigeria-in-1min-economic-business-and-financial-market-headlines-251226">Proshare, Nigeria in 1min, Dec. 25, 2026</a></li>
<li><a href="https://www.vanguardngr.com/2026/12/dollar-to-naira-exchange-rate-today-december-25-2026/">Vanguard, Dollar to naira exchange rate today, Dec. 25, 2026</a></li>
<li><a href="https://gna.org.gh/2026/12/cedi-weakens-against-dollar-steady-against-pound-euro/">Ghana News Agency, Cedi weakens against dollar, Dec. 21, 2026</a></li>
<li><a href="https://primexbt.com/news/africas-ratings-upgrades-face-a-2027-test-as-debt-repayments-mount/">Reuters via PrimeXBT, Africa's ratings upgrades face a 2027 test, Dec. 23, 2026</a></li>
<li><a href="https://proshare.co/articles/nigeria-s-financial-market-offerings-this-week-from-december-23-2026">Proshare, Nigeria's financial market offerings this week, Dec. 23, 2026</a></li>
<li><a href="https://thriveinmarkets.com/calendar/2026-12-28/">Thrive in Markets, Economic calendar, week of Dec. 28, 2026</a></li>
<li><a href="https://www.riotimesonline.com/africa-intelligence-brief-saturday-december-26-2026-2">The Rio Times, Africa intelligence brief, Dec. 26, 2026 (Africa calendar)</a></li>
<li><a href="https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026">BusinessTech Africa, Breaking news today, Dec. 22, 2026 (Santam timetable)</a></li>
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
 ('Dec 26, 2026', 'Kenya', 'Dangote\'s planned $16 billion Kenyan refinery could create 60,000 jobs, government says', "Kenyan government spokesperson Charles Owino said Aliko Dangote's planned refinery at Lamu, on the LAPSSET corridor, could create up to 60,000 direct and indirect jobs, AFREEQUE reported on December 26, citing The Star and La Nouvelle Tribune. The project is put at about $16 billion, with capacity of 700,000 barrels of crude a day and a 1,000 MW power plant. Owino said foreign direct investment could rise from $3.2 billion in 2025 to $7.2 billion a year over the next four years. Dangote has reportedly proposed that East African governments together own 30% of the refinery; Engineers India holds a $450 million engineering contract and Honeywell is also involved. No construction dates have been given.", 'Why it matters: Kenya has had no refinery since 2013 and imports all its fuel; a local plant would save foreign exchange, but the jobs figure is a government estimate and the project has not reached a final investment decision.', 'AFREEQUE', 'https://afreeque.com/en/news/dangote-refinery-in-kenya-expected-to-create-60-000-jobs'),
 ('Dec 26, 2026', 'Tanzania', 'Nyanzaga gold mine, a $523 million project, to start production in January', "The Nyanzaga gold project in Sengerema District, Mwanza Region, operated by Sotta Mining Corporation, represents an investment of $523 million (about TSh1.4 trillion) and is due to start production in January 2027, its resident director told Finance Minister Khamis Mussa Omar on a site visit, AFREEQUE reported, citing the Daily News. Estimated reserves have risen to four million ounces from 2.3 million, the plant can treat 5 to 7 million tonnes of ore a year, and mine life is put at 16 years. Construction created 4,400 jobs, with 1,600 more expected in operation. Foreign investors own 80% and the Tanzanian state 20%; the minister questioned the mine life and raised a VAT exemption dispute over equipment held at the port.", 'Why it matters: a new gold mine adds export earnings and tax revenue for Tanzania; with the state holding 20%, its returns also depend on the gold price, which averaged $3,822 an ounce in November by IMF data.', 'AFREEQUE', 'https://afreeque.com/en/news/nyanzaga-gold-mine-invests-523-million-in-tanzania'),
 ('Dec 26, 2026', 'Lesotho', 'African Development Bank sets out a $209 million programme for Lesotho', "The African Development Bank has approved a $209 million investment programme for Lesotho under its 2025 to 2030 country strategy, AFREEQUE reported on December 26, citing The Reporter. The money is aimed at sustainable energy, telecommunications and water infrastructure, alongside support for industrialisation, private-sector competitiveness and public institutions. Foreign Affairs Minister Lejone Mpotjoana said Lesotho wants to use its diamonds, water and renewable energy potential for growth. The report does not give loan terms or name specific projects.", 'Why it matters: development-bank finance is a main source of long-term money for small economies such as Lesotho; contractors and suppliers in energy, water and telecoms should watch for tenders as projects are named.', 'AFREEQUE', 'https://afreeque.com/en/news/african-development-bank-approves-209-million-for-lesotho'),
 ('Dec 26, 2026', 'West Africa (WAEMU)', 'BCEAO sees inflation picking up to 2.9% in December', "The Central Bank of West African States (BCEAO) expects inflation in the eight-country WAEMU zone to reach 2.9% year on year in December, up from 2.4% in October and 1.9% in September, AFREEQUE reported, citing Bénin Web TV. It puts average inflation at 1.1% for 2026 and 2.7% for 2027. The bank blames food supply problems, including rains that hurt some harvests, and higher fuel prices that raised transport costs, and says cereals from the 2026 to 2027 harvest could ease food prices.", 'Why it matters: inflation across the CFA franc zone is still low but rising; a faster pace in 2027 would reduce real returns on savings and on regional government bonds.', 'AFREEQUE', 'https://afreeque.com/en/news/bceao-forecasts-2-9-inflation-in-december-and-1-1-for-2026'),
 ('Dec 26, 2026', 'Kenya', 'Kenya markets a Sh7.2 trillion project pipeline after record FDI', "Invest Kenya's December newsletter lists 350 projects worth $55.4 billion (Sh7.2 trillion) open to investors in 40 counties, The Star reported on December 26. Kenya drew $3.2 billion of foreign direct investment in 2025, up 38% from $2.32 billion in 2024 and 21.9% of East Africa's inflows, while FDI into Africa as a whole fell 26%, according to UNCTAD figures cited in the report. The agency says it attracted $1.7 billion in the year to June 2026 against a $1 billion target, and the pipeline includes about $15.5 billion of public-private partnership projects and a $43 billion National Infrastructure Fund. Chairperson Sally Mahihu said that in 2027 Invest Kenya will focus on conversion.", 'Why it matters: Kenya is drawing more foreign money while the rest of the continent sees less; the test in 2027 is how many listed projects reach financial close.', 'The Star', 'https://www.the-star.co.ke/business/2026-12-26-kenya-courts-investors-with-sh72-trillion-project-pipeline-into-2027-as-fdi-hits-record-high'),
 ('Dec 25, 2026', 'Nigeria', 'Nigeria\'s central bank sells ₦6.61 trillion of Treasury bills in December', "The Central Bank of Nigeria allotted about ₦6.61 trillion of Treasury bills in four auctions from December 2 to December 23, more than three times November's ₦1.94 trillion and about 181% of the ₦3.65 trillion it offered, Nairametrics reported. Investors bid ₦11.68 trillion. The 364-day stop rate ended at 17.72% on December 23, after peaking at 17.85% on December 16 and up from 16.60% on November 25. The figure is gross issuance: at the December 2 auction, net new borrowing was about ₦598.53 billion after ₦795.72 billion of maturities.", 'Why it matters: heavy bill sales soak up spare naira, which supports the currency but keeps short-term rates near 18%; savers get high yields, while borrowers face costly credit.', 'Nairametrics', 'https://nairametrics.com/2026/12/25/cbn-raises-n6-61-trillion-from-treasury-bills-in-december-more-than-triple-novembers-allotment/'),
 ('Dec 24, 2026', 'Nigeria', 'Nigerian stocks top 50% for the year as business confidence improves', "The NGX All-Share Index jumped 3.12% on Christmas Eve to 233,915.52, adding about ₦6.88 trillion in market value and taking its 2026 gain to 50.32%, Proshare reported; 36 stocks rose and 8 fell, and FirstHoldco accounted for 40.74% of the ₦50.30 billion traded. Separately, the Central Bank of Nigeria's business confidence index rose to 11.6 points in December from 8.5 in November, with 80% of firms planning to expand in January; insecurity, taxes and high interest rates were the main complaints, The Rio Times reported. Inflation eased to 13.92% in November from 14.06%.", 'Why it matters: Lagos stocks have gained half their value this year, so prices are higher than they were in January; firms still name high rates as a top constraint.', 'Proshare', 'https://proshare.co/articles/nigeria-in-1min-economic-business-and-financial-market-headlines-251226'),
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
<div class="dateline"><span class="meta">Updated Sunday, December 27, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Ratings are improving across the region, but sub-Saharan governments must repay $6.6 billion of bond principal in 2027, including $2.5 billion from Nigeria and South Africa. Nigeria's central bank sold ₦6.61 trillion of Treasury bills in December, with the one-year rate at 17.72%. South Africa's Reserve Bank holds at 7.25%, with its next decision on January 28. In the CFA franc zone, the BCEAO expects inflation to rise to 2.9% in December, and Kenya, Uganda and Zambia report December inflation on December 31.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Lagos stocks are up 50.32% this year after a 3.12% Christmas Eve jump. Nigeria's 10% free-float rule for companies worth ₦1 trillion or more takes effect on January 4; Dangote Refinery is at 9.89% and says it is reviewing how to sell more shares. Oando's ₦203.8 billion rights issue closes on January 15. In Johannesburg, Santam's last trading day is January 5 as Sanlam completes its buyout.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>Kenya is marketing 350 projects worth $55.4 billion after foreign investment rose 38% to $3.2 billion in 2025, and its government says Dangote's planned $16 billion Lamu refinery could create 60,000 jobs. In Tanzania, the $523 million Nyanzaga gold mine is due to start production in January, and the African Development Bank has set out a $209 million programme for energy, water and telecoms in Lesotho.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Ghana's cedi has lost about 13% against the dollar this year despite heavy central-bank support, and inflation is edging up in West Africa's CFA franc zone. Big projects such as the Lamu refinery are still at the announcement stage. Brent settled at $90.80 on Christmas Eve as tanker attacks off Oman offset easing Iran fears, a reminder that oil-linked budgets swing with headlines. Markets still price a January US rate hike, with US 10-year yields near 5%, which raises refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
