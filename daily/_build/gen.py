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

rows = [("S&amp;P 500", "7,046.57", "−2.91%"), ("Dow 30", "49,148.59", "−3.13%"),
        ("Nasdaq Composite", "23,334.34", "−3.03%"), ("Russell 2000", "2,653.03", "−2.99%"),
        ("VIX (volatility)", "26.23", "+5.50 pts"), ("2-year Treasury yield (New York close)", "4.752%", "−3.8 bp"),
        ("10-year Treasury yield (New York close)", "4.911%", "−4.0 bp"), ("30-year Treasury yield", "5.29%", "−4 bp"),
        ("US dollar index (2:35 p.m. ET level; change at 5 p.m. ET)", "105.66", "+0.99%"),
        ("Bitcoin (about 4:15 p.m. ET)", "$47,337", "−6.1% (24h)"),
        ("Ether (about 4:15 p.m. ET)", "$1,462.52", "−3.1% (24h)")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, 5 p.m. ET)", "Level not given", "−3.09%"),
                ("E-mini Nasdaq 100 (CME, 5 p.m. ET)", "Level not given", "−3.25%"),
                ("E-mini Dow (CBOT, 4:45 p.m. ET)", "Level not given", "−3.30%"),
                ("E-mini Russell 2000 (CME, 5 p.m. ET)", "Level not given", "−3.27%"),
                ("WTI crude oil (NYMEX, Jan 2027, settlement)", "$81.91", "−0.12%"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$90.18", "+0.54%"),
                ("Natural gas (NYMEX, Jan 2027, 10:44 a.m. ET)", "$3.95", "+8% (about)"),
                ("Gold (COMEX, at the 4 p.m. ET stock close)", "$3,713.10", "−2.33%"),
                ("Silver (11:52 a.m. ET)", "Level not given", "−5.3%")]
futures_note = ("All figures are from Thursday, December 10. "
                "WTI and Brent are settlements (Rigzone; The Circuitry, citing Xinhua). "
                "The four stock index futures are late-session percentage moves reported by SquawkNews at 22:00 GMT (5 p.m. ET), and for the E-mini Dow at 21:45 GMT; we could not source their levels or settlements. "
                "Natural gas is an intraday price from The Company Chronicle at 10:44 a.m. ET (Reuters had it up about 6% at $3.872 earlier); we could not source its settlement. "
                "Gold is the price in Vista Partners' closing summary, which did not name the contract month; SquawkNews had gold down 2.55% at 5 p.m. ET and Reuters said it fell about 4%, so treat the size of the drop as approximate. "
                "Silver is an FXEmpire reading at 16:52 GMT quoted by The Library, without a level. "
                "We could not source copper, 10-year Treasury note futures, gasoline, heating oil or any agricultural settlements today. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Thursday, December 10, 2026</span><span class="badge badge--closed">Today's edition: Thursday close, CPI day selloff</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Thursday's close</h2></div>
<p class="notice">Figures are Thursday, December 10 closes unless a time is given. Stock index closes are from AP; Reuters' preliminary figures differed by a few points. The VIX is from Vista Partners' closing summary. The 2-year and 10-year yields are New York closing readings reported by Longbridge, and the 30-year is from Trading Economics; AP said the 10-year eased to 4.92% and SquawkNews had it at 4.925% at 3:13 p.m. ET. The dollar index level is a SquawkNews reading at 2:35 p.m. ET and its change a SquawkNews reading at 5 p.m. ET; Reuters described a gain of about 1% to a 21-month high. Bitcoin and ether are CoinGecko prices reported by The Motley Fool at about 4:15 p.m. ET; Vista had bitcoin at $47,357 (−5.28%). Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Stocks had their worst day in weeks as in-line but still-high inflation, the Fed's signal of more hikes and fresh doubts about paying for the AI build-out hit at once. The S&amp;P 500 fell 2.91% to 7,046.57, the Dow 3.13% (1,586.58 points) to 49,148.59, the Nasdaq Composite 3.03% to 23,334.34 and the Russell 2000 2.99% (AP). The S&amp;P 500 is now 9.9% below its record, and nearly 95% of its stocks fell (AP).</li>
<li>AI financing worries drove the selloff: Nvidia-backed Nscale paused work on its West Virginia data center while it seeks financing, and Nvidia warned that data-center partners are struggling to secure financing, land and power (Reuters). Nvidia fell 5.5%, and Apple, Alphabet and Nvidia each lost more than $100 billion in market value (AP, Vista Partners). Caterpillar, a supplier to data-center builders, and the neocloud firms CoreWeave and Nebius also slid.</li>
<li>Broadcom was the rare tech gainer, up about 2%, after AI chip revenue jumped 245% from a year earlier to $22.3 billion and it forecast $26 billion for this quarter; it also raised its fiscal 2027 AI chip revenue forecast to $125 billion from $115 billion (AP, Reuters). Ciena fell 11.6% on a profit miss, United Rentals 10.2%, Principal Financial 8.7% and SanDisk 8.6%, while Skydance rose 7.4% and Copart 4.5% (Reuters). Birkenstock lost 23% after forecasting slower growth (StockTitan). Costco reported after the close; its results were not available when this edition was prepared.</li>
<li>Sectors: all 11 S&amp;P 500 sectors fell, with technology and materials down about 3% each; only 29 S&amp;P 500 stocks rose against 474 that fell (Reuters). We could not source which sector fell least.</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin gave back Wednesday's jump: it was about $47,340 late Thursday, down 6.1% over 24 hours, and ether fell 3.1% to about $1,463. Solana lost 5.7% to about $58.80 and XRP 3.1% to about $0.79 (The Motley Fool, CoinGecko data at 4:17 p.m. ET).</li>
<li>Sticky inflation and the Fed's hawkish outlook weighed, along with lingering worry about quantum computing risks to blockchain encryption; developers are working on quantum-resistant upgrades and no immediate threat has been shown (The Motley Fool). Bitcoin nearly hit $41,000 last weekend and was around $97,000 early this year (AP).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Stock index futures fell with the cash market: at 5 p.m. ET, E-mini S&amp;P 500 futures were down 3.09%, E-mini Nasdaq 100 3.25% and E-mini Russell 2000 3.27%, and the E-mini Dow was down 3.30% at 4:45 p.m. ET (SquawkNews). S&amp;P 500 futures had been flat shortly after the inflation report.</li>
<li>Oil was mixed in thin trading. January WTI settled 10 cents lower at $81.91, as a robust supply outlook and a stronger dollar offset worries about Middle East attacks, while February Brent rose 48 cents to $90.18 (Rigzone). Barclays raised its 2027 Brent forecast to $88 a barrel (SquawkNews).</li>
<li>Natural gas jumped about 8% to $3.95 in the morning, toward a 10-month high, on near-record LNG export flows, colder forecasts and short covering, even though storage remains 4.6% above the five-year average after a 23 Bcf weekly draw (The Company Chronicle, Reuters via BOE Report).</li>
<li>Precious metals fell as the dollar surged: gold was at $3,713.10 (−2.33%) at the stock close (Vista Partners), retreating from Wednesday's three-week high, and silver was down about 5.3% by late morning in New York (FXEmpire via The Library). We could not source grain or soft-commodity settlements today.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>November consumer prices fell 0.1% from October as gasoline dropped 8.6%, but were 3.7% higher than a year earlier, in line with forecasts; core prices rose 0.2% on the month and 2.9% on the year (Vista Partners, StockTitan). Shelter rose 0.4% on the month.</li>
<li>Traders put about an 80% chance on another Fed hike in January, up from about 76% before the report (CME FedWatch via Reuters), and Morgan Stanley and Barclays now expect at least two hikes next year. Weekly jobless claims rose to 193,000, against 191,000 expected (Reuters).</li>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, jumped 5.50 points (26.5%) to 26.23 (Vista Partners).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe fell as the US selloff deepened: the STOXX 600 lost 1.24% to 647.87, Germany's DAX 1.45% to 25,598.44, France's CAC 40 1.37% to 8,260.81 and the FTSE 100 0.92% to 10,877.32. Software and AI-linked names led losses, with SAP down 3.4% and Aker 7.5% after Nscale's pause; NCC Group sank 25%, while defence stocks such as Rheinmetall (+3.1%) rose (MLQ).</li>
<li>Asia closed before the US selloff and was mostly higher on a chip rebound: Japan's Nikkei 225 rose 0.77% to 59,814.04 and South Korea's Kospi 1.71% to 5,351.01 (TokenPost), and the Shanghai Composite rose 0.49% to about 3,653, while Hong Kong's Hang Seng slipped 0.08% to 22,424.43 (The Library). India fell: the Nifty 50 lost 0.94% to 25,719.45 and the Sensex 0.80% to 83,839.77, with every sector index lower (The Library). We could not source an ASX 200 close.</li>
<li>Central banks: the Swiss National Bank held its rate at 0% but said it is ready to raise it to curb inflation (SquawkNews), and the Hong Kong Monetary Authority raised its base rate to 4.50% after the Fed. Money markets price more than a 90% chance of a Bank of England hike next week, though a Reuters poll shows a slim majority of economists expect a hold (Trading Economics). The ECB is expected to raise rates next week and the Bank of Japan to lift its rate to 1.5% (Trading Economics, Rio Times citing Jiji).</li>
<li>Africa: Ghana's inflation eased to 5.4% in November, below the Bank of Ghana's 6% to 10% target band, after the central bank cut its rate to 11% in November (CNBC Africa).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar had its biggest one-day gain since mid-2025, about 1%, to a 21-month high (Reuters); the dollar index was at 105.66 in the afternoon (SquawkNews). At 17:45 GMT the euro was down 0.92% at $1.0791, the pound 0.90% at $1.2932, and the dollar up 0.30% at 161.57 yen; the Australian and New Zealand dollars fell more than 1.2% each and the Swiss franc weakened after the SNB held (The Library, citing exchangerates.org.uk).</li>
<li>South Africa's rand weakened 1.3% to 17.58 per dollar by 17:45 GMT (The Library). Nigeria's naira weakened by ₦3 on Wednesday to close at ₦1,393 per dollar on the official NFEM window, as the dollar firmed after the Fed and interbank turnover fell 64% (Nairametrics). See the African currencies tab on the live board for the Kenyan shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasuries rallied as investors sought safety. The 10-year yield spiked as high as 4.99% after the inflation report, then fell to 4.911% at the New York close, down 4 basis points; the 2-year fell 3.8 bp to 4.752% (Longbridge) and the 30-year 4 bp to 5.29% (Trading Economics). The gap between 2-year and 10-year yields was the narrowest since December 2024 (Reuters).</li>
<li>Thursday's $22 billion 30-year bond auction drew strong demand at 5.30%, with a bid-to-cover ratio of 2.57 against a recent average of about 2.45 and dealers left with just 8.1% (The Company Chronicle).</li>
<li>Elsewhere, Germany's 10-year Bund yield fell to 3.14% and the UK 10-year gilt yield to 5.11%, both their lowest since August, and Japan's 10-year was about 2.64% (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>Spot bitcoin funds fell with bitcoin: the iShares Bitcoin Trust (IBIT) dropped 5.7%, Fidelity's FBTC 5.6% and the iShares Ethereum Trust 2.7% (The Motley Fool). The latest daily flow total we could verify is Tuesday's $418.1 million net inflow into US spot bitcoin ETFs, the strongest of the month, with $298.2 million into FBTC and $135.9 million into IBIT (TFTC).</li>
<li>The SPDR S&amp;P 500 ETF (SPY) was down 2.94% just before the close (StockTitan), and the Invesco KBW Bank ETF (KBWB) fell toward bear-market territory (Vista Partners).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Friday, Dec. 11: UK October GDP (expected +0.1% on the month), industrial production and trade (Action Forex); Brazil's November inflation; speeches by Fed Governors Waller and Cook and Chicago Fed President Goolsbee (Reuters). Fidelity Bank Ghana's IPO closes at 4 p.m. Investors will also digest Costco's results, released after Thursday's close.</li>
<li>Next week: about 303 million Anthropic shares become eligible for sale on December 15 (Vista Partners); the ECB and Bank of England decide on December 17 and the Bank of Japan on December 18 (The Library). The next Fed meeting is in January.</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://spectrumlocalnews.com/us/snplus/business/2026/12/10/the-s-p-500-sinks-2-9--as-inflation-stays-high">AP via Spectrum News, The S&amp;P 500 sinks 2.9%, and the Dow drops 1,500 as inflation stays high, Dec. 10, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-214633896.html">AP via Yahoo Finance, How major US stock indexes fared Thursday 12/10/2026</a></li>
<li><a href="https://vistapglobal.com/stock-market-today-december-10-2026-dow-falls-1587-points-as-sticky-cpi-a-hawkish-fed-and-ai-funding-worries-rattle-wall-street-aapl-ant-avgo-bmy-cat-cost-eprx-googl-modd-nvda-psky/">Vista Partners, Stock market today, Dec. 10, 2026</a></li>
<li><a href="https://www.marketscreener.com/news/wall-st-tumbles-as-ai-fears-jolt-tech-more-rate-hikes-seen-ce7850d8da88ff23">MarketScreener (Reuters), Wall St tumbles as AI fears jolt tech, more rate hikes seen, Dec. 10, 2026</a></li>
<li><a href="https://www.marketscreener.com/news/s-p-500-dow-fall-as-rate-hike-bets-build-broadcom-led-chip-gains-cap-losses-ce7850d8d88afe22">MarketScreener (Reuters), S&amp;P 500, Dow fall as rate-hike bets build, Dec. 10, 2026</a></li>
<li><a href="https://wtbx.com/2026/12/10/trading-day-stocks-sink-dollar-in-the-pink/">Reuters via WTBX, Trading Day: Stocks sink, dollar in the pink, Dec. 10, 2026</a></li>
<li><a href="https://www.stocktitan.net/articles/stock-market-today-live-december-10-2026">StockTitan, Stock market today live, Dec. 10, 2026</a></li>
<li><a href="https://squawknews.com/brief/livecast/2026-12-10">SquawkNews, Market LiveCast Brief, Dec. 10, 2026</a></li>
<li><a href="https://www.rigzone.com/news/wire/oil_drifts_in_thin_trading-10-dec-2026-185288-article/">Rigzone, Oil drifts in thin trading, Dec. 10, 2026</a></li>
<li><a href="https://thecircuitry.to/article/wti-settles-at-8191-as-brent-climbs-to-9018-mxi2yn1o">The Circuitry, WTI settles at $81.91 as Brent climbs to $90.18, Dec. 10, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/natural-gas-jumps-storage-above-five-year-range-december-10-2026">The Company Chronicle, Natural gas jumps 8% to nearly $4, Dec. 10, 2026</a></li>
<li><a href="https://boereport.com/2026/12/10/us-natgas-prices-hit-10-month-high-as-lng-flows-demand-rise/">Reuters via BOE Report, US natgas prices hit 10-month high, Dec. 10, 2026</a></li>
<li><a href="https://thelibraryestate.com/precious-metals-daily-briefing-gold-falls-below-3800-as-hawkish-fed-dots-sink-in-dec-10-2026/">The Library, Precious metals daily briefing, Dec. 10, 2026</a></li>
<li><a href="https://thelibraryestate.com/forex-new-york-afternoon-update-dollar-extends-rally-as-technology-selloff-renews-demand-dec-10-2026/">The Library, Forex New York afternoon update, Dec. 10, 2026</a></li>
<li><a href="https://longbridge.com/en/news/308399915">Longbridge, 10-year Treasury yield falls 4 basis points on US CPI, Dec. 10, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-states/30-year-bond-yield">Trading Economics, US 30-year, 10-year and 2-year yields, Dec. 10, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/treasury-30-year-auction-5-30-percent-demand-december-10-2026">The Company Chronicle, Treasury's 30-year bond sale draws strong demand at 5.30%, Dec. 10, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 10, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 10, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 10, 2026</a></li>
<li><a href="https://mlq.ai/news/european-stocks-fall-12-at-the-close-as-sap-drops-and-ncc-sinks-25/">MLQ, European stocks fall 1.2% at the close, Dec. 10, 2026</a></li>
<li><a href="https://www.tokenpost.com/news/investing/72100">TokenPost, Japan, South Korea stock indexes close higher on Dec. 10</a></li>
<li><a href="https://thelibraryestate.com/hong-kong-markets-closing-report-hang-seng-edges-lower-as-aia-drags-dec-10-2026/">The Library, Hong Kong markets closing report, Dec. 10, 2026</a></li>
<li><a href="https://thelibraryestate.com/china-shanghai-markets-closing-report-broad-advance-narrows-as-consumer-shares-lead-dec-10-2026/">The Library, China (Shanghai) markets closing report, Dec. 10, 2026</a></li>
<li><a href="https://thelibraryestate.com/india-markets-closing-report-sensex-and-nifty-snap-four-day-gain-as-it-and-reliance-drag-after-hawkish-fed-hike-dec-10-2026/">The Library, India markets closing report, Dec. 10, 2026</a></li>
<li><a href="https://www.riotimesonline.com/asia-intelligence-brief-thursday-december-10-2026/">Rio Times, Asia Intelligence Brief, Dec. 10, 2026</a></li>
<li><a href="https://www.cnbcafrica.com/2026/ghana-inflation-slows-slightly-in-november-staying-below-central-bank-target">CNBC Africa, Ghana inflation slows slightly in November, Dec. 2, 2026</a></li>
<li><a href="https://nairametrics.com/2026/12/10/naira-weakens-to-n1393-as-dollar-firms-after-fed-rate-decision/">Nairametrics, Naira weakens to ₦1,393/$ as dollar firms after Fed rate decision, Dec. 10, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/10/crypto-market-today-dec-10-bitcoin-falls-back-below-usd50-000-as-sticky-inflation-and-quantum-computing-fears-rattle-crypto/">The Motley Fool, Crypto Market Today, Dec. 10, 2026</a></li>
<li><a href="https://www.tftc.io/bitcoin-etf-flows/december-2026">TFTC, Bitcoin ETF flows, December 2026</a></li>
<li><a href="https://www.actionforex.com/economic-calendar/663156-summary-12-7-12-11-2/">Action Forex, Economic calendar, Dec. 7 to 11, 2026</a></li>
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
 ("Dec 10, 2026", "South Africa", "South African mining output falls 7.3% in October, a sixth straight annual decline",
  "Mining production fell 7.3% from a year earlier in October, Statistics South Africa said on Thursday, though it rose 4.2% from September. Coal (−9.8%) and gold (−13%) were the biggest drags, while platinum group metals fell 4.8%, iron ore 8.3% and diamonds 74.5%. Output in the three months to October was 2.9% lower than in the previous three months. Business Day pointed to sharply higher fuel prices since April, high electricity tariffs and persistent rail and port problems.",
  "Why it matters: mining is about 6% of the economy and a major source of export earnings; a weak sector adds pressure on the rand, which fell 1.3% against a surging dollar on Thursday.",
  "Business Day", "https://www.businessday.co.za/economy/2026-12-10-coal-leads-decline-as-mining-output-slumps-73-in-october/"),
 ("Dec 10, 2026", "Pan-African", "Afreximbank presses to bring home $500 billion of African money invested abroad",
  "At its second Portfolio Managers Forum in Victoria Falls, Zimbabwe, Afreximbank urged central banks, pension funds, sovereign wealth funds and insurers to invest more on the continent. It says about $500 billion of African assets under management is held abroad, while it puts the development financing gap at $100 billion. Its deposit programme for central banks now supplies almost 35% of the bank's funding, said Reserve Bank of Zimbabwe Governor John Mushayavanhu.",
  "Why it matters: even a small share of offshore reserves and pension money placed in African markets would deepen local bond and stock markets, though the bank itself stressed the need for better governance and risk controls.",
  "Wisevoter", "https://wisevoter.com/world/2026/12/10/afreximbank-victoria-falls-forum-african-capital"),
 ("Dec 9, 2026", "Nigeria", "IFC lends $40 million to FCMB for small-business lending",
  "The IFC signed a $40 million financing agreement with First City Monument Bank, funded through the IDA private sector window's blended-finance facility. FCMB aims to lend $500 million to micro and small businesses by 2029, including $154 million to farmers and agricultural firms, which the partners expect to support more than 90,000 jobs over five years. Fewer than 5% of Nigerian small businesses have formal credit, though they account for 84% of jobs.",
  "Why it matters: cheaper, longer-term dollar funding lets a Nigerian bank lend to small firms it might otherwise avoid, at a time when local interest rates remain high.",
  "Tribune Online", "https://tribuneonlineng.com/ifc-fcmb-sign-40m-deal-to-boost-lending-to-nigerian-msmes/"),
 ("Dec 9, 2026", "Kenya", "Kenya's central bank holds at 8.75% even as inflation tops its range",
  "The Central Bank of Kenya kept its benchmark rate at 8.75% for a fifth straight meeting on December 9, though November inflation rose to 7.6%, just above the top of its 2.5% to 7.5% target range. It blamed temporary supply factors such as milk, maize and transport costs, and expects inflation to fall back with better weather, lower oil prices and a cut in VAT on fuel. It forecasts growth of 5.0% in 2026 and 5.3% in 2027. Private-sector credit grew 10.6% in the year to November, bad loans fell to 13.8% of the total, and reserves stood at $13.6 billion, about 5.3 months of imports. Cytonn had expected a hike to defend the shilling.",
  "Why it matters: steady rates keep credit flowing to Kenyan firms, but falling reserves and above-target inflation leave the door open to a hike in February.",
  "Rio Times", "https://www.riotimesonline.com/kenya-central-bank-holds-rate-8-75-december-2026"),
 ("Dec 9, 2026", "Ghana", "Fidelity Bank Ghana's IPO closes on Friday, December 11",
  "Fidelity Bank Ghana has extended its initial public offering by two working days, to 4 p.m. on Friday, December 11, with the approval of the Securities and Exchange Commission, after disruptions to banking apps and digital payments in Ghana. The Bank of Ghana reported cyberattacks on financial firms on November 29. Shares are now due to be allotted on December 14 to 15 and to list on the Ghana Stock Exchange on December 21. The report did not give the offer size or price.",
  "Why it matters: a sizeable bank listing would add depth to the Ghana Stock Exchange, where new listings are rare.",
  "Citi Newsroom", "https://www.citinewsroom.com/2026/12/fidelity-bank-ghana-extends-ipo-offer-period-to-december-11/"),
 ("Dec 9, 2026", "Ghana and Uganda", "IFC puts up to $14 million into JUMO's mobile-loan securitisations",
  "The IFC will provide up to $14 million to asset-backed programmes run by the fintech JUMO: up to $10 million in Ghana, split between senior and mezzanine loans, and a $4 million mezzanine facility in Uganda alongside an existing Standard Bank structure. The money funds mobile-money loans, mainly to small businesses, for an initial 12 months, extendable to three years. JUMO says it has 36 million customers and has made more than 280 million loans.",
  "Why it matters: packaging small digital loans into securities could open Africa's more than $700 billion of pension and insurance money to small-business lending.",
  "Launch Base Africa", "https://launchbaseafrica.com/2026/12/09/ifc-backs-14m-jumo-deal-as-african-fintech-securitisation-gains-ground/"),
 ("Dec 9, 2026", "Pan-African", "African Development Bank and US DFC agree to co-invest in big projects",
  "The African Development Bank Group and the US International Development Finance Corporation signed a two-year, non-binding partnership at the US–Africa Business Summit in Mauritius to pool project preparation, guarantees, risk-sharing and loan syndication. It targets energy, transport, critical minerals, agriculture, health and industry, and could support Mission 300, the drive to connect 300 million Africans to electricity by 2030. Any financing still needs each lender's approval; progress will be reviewed at the 2027 summit in Abidjan.",
  "Why it matters: pairing a US lender with Africa's main development bank could bring more private money into large projects, but no amounts were committed.",
  "African Development Bank", "https://www.afdb.org/en/news-and-events/press-releases/african-development-bank-group-us-dfc-open-new-99287"),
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
<div class="dateline"><span class="meta">Updated Thursday, December 10, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>The Fed's signal of more hikes and Thursday's 1% jump in the dollar raise the cost of dollar borrowing for African governments and companies, and pushed the rand and naira weaker. Kenya held its rate at 8.75% with inflation just above its ceiling, while Ghana, with inflation down to 5.4%, has room after cutting to 11% in November.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Fidelity Bank Ghana's IPO closes on Friday ahead of a December 21 listing. Afreximbank's push to bring home some of the $500 billion of African money managed abroad, and IFC's backing for JUMO's loan securitisations, both aim at deeper local capital markets.</p></div>
<div class="block"><h3>Development finance</h3><p>IFC's $40 million to FCMB targets $500 million of small-business and farm lending in Nigeria by 2029. The African Development Bank and US DFC partnership aims to share risk on large energy, transport and minerals projects, but it is a framework so far, so the test is which projects it actually funds.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>South Africa's mining output has now fallen for six straight months on a yearly basis, Kenya's inflation is above target, Ghana's financial firms faced cyberattacks, and a stronger dollar is pressing African currencies. Check currency, operational and interest-rate risk before investing.</p></div>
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
