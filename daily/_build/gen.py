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

rows = [("S&amp;P 500", "6,984.58", "−1.15%"), ("Dow 30", "48,499.55", "−1.01%"),
        ("Nasdaq Composite", "23,308.75", "−1.18%"), ("Russell 2000", "2,620.58", "−0.97%"),
        ("VIX (volatility)", "24.61", "+1.36 pts"), ("2-year Treasury yield (Newsquawk, settlement)", "4.738%", "−2.3 bp"),
        ("10-year Treasury yield (Newsquawk, settlement)", "4.863%", "−3.4 bp"), ("30-year Treasury yield (Newsquawk, settlement)", "5.242%", "−3.8 bp"),
        ("US dollar index (session high)", "105.90", "New 2026 high"),
        ("Bitcoin (Monday afternoon ET, FMP)", "$46,422.57", "−2.44%"),
        ("Ether (Monday afternoon ET, FMP)", "$1,424.80", "−3.03%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, front month, late Monday)", "about 7,000", "about −1.1%"),
                ("E-mini Nasdaq 100 (CME, front month, late Monday)", "about 26,040", "about −1.2%"),
                ("WTI crude oil (NYMEX, front month, settlement)", "$77.52", "+0.41%"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$84.78", "+0.01%"),
                ("Gold (COMEX, front month, late quote)", "$3,682.50", "−1.63%"),
                ("Silver (COMEX, front month, 12 p.m. ET)", "$42.12", "−2.72%"),
                ("Copper (COMEX, Mar 2027, 08:30 GMT)", "$5.3985/lb", "−1.20%"),
                ("Natural gas (NYMEX, Jan 2027, 08:30 GMT)", "$3.93", "−1.03%"),
                ("Sugar No. 11 (ICE, Mar 2027, 08:30 GMT)", "18.21¢/lb", "+3.64%")]
futures_note = ("Figures are for Monday, December 14. WTI and Brent are settlements (Newsquawk, The Circuitry). Newsquawk labels the WTI contract February, but its 32-cent rise matches Friday's January settlement of $77.20, so we show it as the front month. "
                "The E-mini S&amp;P 500 and Nasdaq 100 levels are rounded late-session quotes from investingLive, published after Oracle's results; the cash S&amp;P 500 traded about 0.2% higher after hours (TipRanks). "
                "Gold is a late quote from Vista Partners (−$61.20); spot gold was down about 1.2% at $3,684.62 (Economic Times, via Around Prague). Silver is a midday quote against Friday's $43.29 settlement (Around Prague). Copper, natural gas and sugar are early-European quotes at 08:30 GMT against Friday's settlements (Edge Consultancy), not closes. "
                "We could not source Monday settlements for the stock index futures, the E-mini Dow, the E-mini Russell 2000, 10-year Treasury note futures, copper, natural gas, grains, coffee or cocoa. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Monday, December 14, 2026</span><span class="badge badge--closed">Today's edition: Monday close, early gains fade as tech and banks slide; Oracle beats after the bell</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Monday's close</h2></div>
<p class="notice">Figures are Monday, December 14 closes unless a time is given. Stock index closes are from AP; the Russell 2000 and VIX are from Yahoo Finance (Newsquawk also had the Russell 2000 at 2,621, −0.97%; Vista Partners had 2,624.57 and a VIX of 24.50, so we use Yahoo). Treasury yields are Newsquawk's settlement readings, compared with Friday; AP had the 10-year at 4.85%, and a mid-session report had yields higher (2-year 4.782%, 10-year 4.897%) before Treasuries rallied. The dollar index reached a fresh 2026 high of 105.90 (Newsquawk); we could not source its exact close. Bitcoin and ether are FMP prices on Monday afternoon reported by The Motley Fool, with 24-hour changes; Yahoo Finance's later snapshot had bitcoin at $45,584 (−4.17%), so crypto kept falling into the evening. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>An early rally faded into a broad selloff led by tech and banks. The S&amp;P 500 fell 1.2% (81.59 points) to 6,984.58 after being up nearly 1% in the morning, the Dow lost 494.33 points (1.0%) to 48,499.55 and the Nasdaq Composite 1.2% to 23,308.75 (AP). The Russell 2000 slipped 0.97% to 2,620.58 (Yahoo Finance). Worries about AI spending and financing, Microsoft and Meta outages (later resolved) and hawkish Fed talk weighed (Newsquawk).</li>
<li>Chips reversed: Nvidia fell 3.2% after erasing an early gain of more than 2%, amid scrutiny of chips diverted to China (Yahoo Finance), Micron went from up 6.6% to down 2.3% ahead of Thursday's results and Broadcom from up 4.4% to down 0.8% (AP). Meta lost 4.0% and Microsoft 2.7% (The Motley Fool). Anthropic rose 1.3% a day before a lock-up ends that lets some longtime investors sell up to 303 million shares; it joins the Nasdaq 100 on Monday with General Motors, Hilton, Kimberly-Clark and Medline (AP).</li>
<li>Banks were among the heaviest drags, with JPMorgan down 2.9%, 18.7% below its summer record (AP). Bristol Myers Squibb sank 8.4% after disappointing stroke-trial results for milvexian, and Stellantis's US shares fell 8.1% as it idles plants in Michigan, Ohio, Canada and Mexico (AP). Boeing fell 5.4% after a proposed engine fix for the 777X failed validation testing (The Motley Fool), and Take-Two lost 9.4% (Unusual Whales). Tesla gained 3.8% on reports of expanded self-driving features in China (The Motley Fool), and Skydance (+9.6%), Datadog (+6.4%) and PG&amp;E (+6.2%) were among the best performers (Unusual Whales).</li>
<li>Oracle closed 1.5% higher at $98.60 (Yahoo Finance) and rose about 4% to around $103 after hours (investingLive) after beating forecasts: adjusted earnings of $2.04 a share against $1.89 expected and revenue of $22.1 billion against $21.32 billion, with cloud revenue up 80% to $14.3 billion (Unusual Whales). Its order backlog fell about $26 billion to $638 billion, and capital spending was about $31 billion in the quarter, partly funded with debt (investingLive).</li>
<li>Sectors: utilities (+0.82%), consumer discretionary (+0.37%) and real estate (+0.02%) were the only S&amp;P 500 sectors to rise, while technology (−1.97%), materials (−1.77%), communication services (−1.77%) and financials (−1.16%) lagged (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Crypto slid with stocks: bitcoin was $46,422.57 (−2.44% over 24 hours), ether $1,424.80 (−3.03%) and solana $56.52 (−1.67%) on Monday afternoon (FMP via The Motley Fool), and XRP was $0.7583 (−4.3%) per CoinGecko at 21:17 UTC. Bitcoin fell back below $47,000 and liquidations topped $320 million in 24 hours as traders reacted to rate uncertainty; sentiment is "extremely fearful" (The Motley Fool).</li>
<li>Ethereum's Glamsterdam upgrade is due at the end of January (The Motley Fool). Bitcoin is pressured by expectations of further Fed rate hikes (Yahoo Finance).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Stock index futures followed the cash market lower: E-mini S&amp;P 500 futures were around 7,000 late Monday, down about 1.1% and more than 10% below their early-October peak near 7,890, and E-mini Nasdaq 100 futures were around 26,040, down about 1.2% and nearly 18% below their October high (investingLive). Early on Monday, S&amp;P 500 futures had been up 0.7% (AP).</li>
<li>Oil steadied near four-month lows: WTI settled 32 cents higher at $77.52 and Brent 1 cent higher at $84.78. Iran's navy said five tankers caught fire near the Strait of Hormuz, OPEC data showed Saudi Arabia cut output by more than 10% in November, and the IEA cut its 2027 surplus forecast to 2.5 million barrels a day from 3.8 million (The Circuitry). OPEC also trimmed its 2026 demand growth forecast, and the US Strategic Petroleum Reserve fell to a record low of 263.1 million barrels (Newsquawk).</li>
<li>Metals fell as the dollar hit a fresh 2026 high: gold futures declined for a third session (TokenPost), with a late quote of $3,682.50 (−1.63%) (Vista Partners), and silver was down 2.7% at $42.12 at midday (Around Prague). Early in Europe, copper was down 1.2% and natural gas 1.0%, while sugar jumped 3.6% (Edge Consultancy).</li>
<li>Grains: we could not source Monday closes. A morning report saw Chicago wheat in a downtrend after the USDA raised its ending-stocks estimate, and soybeans supported by expected Chinese buying and rain in Brazil (Price Futures Group). We could not verify coffee or cocoa prices today.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, rose 1.36 points (5.85%) to 24.61 (Yahoo Finance).</li>
<li>Fed speakers stayed hawkish five days after the Fed raised its rate to 4.00% to 4.25%: St. Louis Fed President Alberto Musalem said a few more hikes are needed through the spring, with core inflation near 3.5%, and Governor Christopher Waller reportedly signalled possible back-to-back hikes. Markets price about an 83% chance of a quarter-point hike in January (Newsquawk). Investors expect at least a couple more hikes in 2027 (AP).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe was mixed ahead of Thursday's ECB and Bank of England decisions: Germany's DAX rose 0.36% to 25,408, while the FTSE 100 fell 0.31% to 10,758 and France's CAC 40 0.17% to 8,216; the Euro Stoxx 50 was flat at 6,075 (Newsquawk). Squawk News had the DAX up 0.17%. The STOXX 600 was down 0.2% at 642.16 in early-afternoon trade, with basic resources down 2.7% on lower metal prices and telecoms up 1.6%; Puma plunged 14.5% after a profit warning and Stellantis fell 6% after announcing production cuts (Reuters via Investing.com).</li>
<li>Asia rebounded after Friday's steadier Wall Street session: Japan's Nikkei 225 rose 1.9% to 58,683.56, helped by a better-than-expected Bank of Japan tankan survey, South Korea's Kospi 1.3% to 5,131.24, Hong Kong's Hang Seng 0.5% to 22,329.54 and the Shanghai Composite 0.1% to 3,632.13, while Australia's S&amp;P/ASX 200 slipped 0.1% to 8,865.70 (AP). India was flat: the Sensex closed at 84,602.55 and the Nifty 50 at 25,931.50 as banks, autos and foreign selling offset early gains (Kotak Neo).</li>
<li>Central banks: the ECB and the Bank of England decide on Thursday and the Bank of Japan on Friday, and each is expected to raise rates by a quarter point, though the UK decision is seen as a closer call (Euronews); money markets price nearly an 80% chance of a BoE hike (Trading Economics).</li>
<li>Africa: South Africa publishes November consumer inflation on Tuesday, with economists polled by Reuters expecting 5.4%, and producer inflation on Thursday, expected to hold at 8.1% (IUX24). The Central Bank of Kenya projects inflation at 7.6% in December and January, easing to 6% by mid-2027 (The Star).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar index climbed to a fresh 2026 high of 105.90 as investors priced more Fed hikes; the euro and pound drifted lower ahead of Thursday's central bank decisions, and the yen held up best among major currencies (Newsquawk). Before the European open the euro was at $1.0766 (−0.13%) and the pound at $1.2891 (−0.16%) (Euronews), and the dollar was at 161.59 yen in Asian trade (AP).</li>
<li>South Africa's rand traded at 17.575 per dollar on Monday morning ahead of Tuesday's inflation data (IUX24). Nigeria's naira closed Friday at ₦1,397.50 per dollar on the official window, ₦2 weaker than Thursday, with the parallel market at ₦1,494; external reserves dipped to $52.435 billion on December 10 (Arbiterz, citing CBN and Nairametrics). See the African currencies tab on the live board for the Kenyan shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasuries gained despite the hawkish Fed talk as stocks fell: the 2-year yield dropped 2.3 basis points to 4.738%, the 10-year 3.4 basis points to 4.863% and the 30-year 3.8 basis points to 5.242% (Newsquawk). AP had the 10-year at 4.85%, down from 5.08% earlier this month.</li>
<li>Germany's 10-year Bund yield edged down to about 3.09%, near a four-month low, ahead of the ECB (Trading Economics). The UK 10-year gilt held near 5.02%, its lowest since late August (Trading Economics). Japan's 10-year yield was around 2.54% to 2.58% ahead of the expected BoJ hike (Trading Economics gives both figures). South Africa's 2035 bond yield fell 5.5 basis points to 8.48% (IUX24).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>The SPDR S&amp;P 500 ETF (SPY) fell 1.1% to $697.43 and the Invesco QQQ Trust 1.4% to $631.80; the Technology Select Sector SPDR (XLK) lost 1.8% and the Communication Services fund (XLC) 1.9%, while the Utilities fund (XLU) rose 0.8% (Unusual Whales).</li>
<li>Last week's $571 million of net inflows to US spot bitcoin ETFs was led by Fidelity's FBTC (+$606.1 million), with BlackRock's IBIT adding $42.2 million (The Motley Fool). We could not source Monday's flows.</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Tuesday, December 15: US producer prices for November at 8:30 a.m. ET (StockTitan), expected to show wholesale inflation slowed but remains high (AP); South Africa's November CPI (IUX24); the Anthropic lock-up expiry (AP); and LabelVie's debut on the Casablanca exchange (Billionaires.Africa).</li>
<li>Wednesday: US retail sales for November (AP), UK inflation, flash PMIs and Lennar's earnings (Thrive in Markets, The Company Chronicle).</li>
<li>Thursday, December 17: the ECB and the Bank of England, both expected to raise rates (Euronews); Micron reports, with a 4:30 p.m. ET call (StockTitan), and Nike also reports (Thrive in Markets); South Africa publishes producer prices (IUX24); and MTN's deadline to complete its takeover of IHS (EWN).</li>
<li>Friday: the Bank of Japan, expected to lift its rate to 1.5% (AP), and quarterly "triple witching" options expiry (Reuters via Devdiscourse). Fidelity Bank Ghana is due to list on December 21 (Citi Newsroom).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://www.whec.com/ap-top-news/sp-500-drops-1-2-after-an-early-gain-for-us-stocks-quickly-evaporates/">AP via WHEC, S&amp;P 500 drops 1.2% after an early gain for US stocks quickly evaporates, Dec. 14, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/live/stock-market-today-monday-december-14-dow-sp-500-nasdaq-ai-trade-151411918.html">Yahoo Finance, Stock market today: Dow, S&amp;P 500, Nasdaq retreat as tech slides, Dec. 14, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/newsquawk-us-market-wrap---stocks-slide-and-treasuries-gain-amid-lingering-ai-concerns-ahead-of-ppi">Newsquawk, US market wrap: stocks slide and Treasuries gain amid lingering AI concerns ahead of PPI, Dec. 14, 2026</a></li>
<li><a href="https://vistapglobal.com/stocks-reverse-hard-as-tech-and-banks-drag-with-oracle-earnings-and-the-fed-rate-path-in-focus-daily-market-summary-for-monday-december-14-2026-amc-ant-eprx-googl-meta-modd-mu-orcl-ser/">Vista Partners, Daily market summary for Monday, December 14, 2026</a></li>
<li><a href="https://unusualwhales.com/news/stock-market-close-tech-slides-oracle-after-hours-2026-12-14">Unusual Whales, Tech drags stocks lower as SPY falls 1.1%; Oracle rises after the bell, Dec. 14, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/14/stock-market-today-dec-14-s-and-p-500-sinks-1-as-oracle-earnings-raise-the-stakes-for-micron-and-the-ai-trade/">The Motley Fool, Stock market today, Dec. 14: S&amp;P 500 sinks 1%</a></li>
<li><a href="https://investinglive.com/stocks/four-things-oracle-s-results-tell-markets-about-a-bruised-ai-trade/">investingLive, Four things Oracle's results tell markets about a bruised AI trade, Dec. 14, 2026</a></li>
<li><a href="https://www.tipranks.com/news/stock-futures-get-a-lift-from-oracles-earnings">TipRanks, Stock futures get a lift from Oracle's earnings, Dec. 14, 2026</a></li>
<li><a href="https://www.stocktitan.net/articles/stock-market-today-live-december-14-2026">StockTitan, Stock market today live, Dec. 14, 2026</a></li>
<li><a href="https://thecircuitry.to/article/brent-settles-at-8478-and-wti-at-7752-near-four-month-lows-mxnshi1a">The Circuitry, Brent settles at $84.78 and WTI at $77.52 near four-month lows, Dec. 14, 2026</a></li>
<li><a href="https://edgeconsultancykw.com/commodities-wrap-14-december-2026/">Edge Consultancy, Commodities wrap, Dec. 14, 2026</a></li>
<li><a href="https://aroundprague.cz/en/news/us/why-is-silver-down-today-futures-fall-2-7-to-42-12-as-fed-rate-hike-bets-and">Around Prague, Why is silver down today? Futures fall 2.7% to $42.12, Dec. 14, 2026</a></li>
<li><a href="https://www.tokenpost.com/news/investing/74923">TokenPost, Gold futures fall for third straight session as dollar nears 21-month high, Dec. 14, 2026</a></li>
<li><a href="https://blog.pricegroup.com/2026/12/14/grains-report-12-14-2026/">Price Futures Group, Grains report, Dec. 14, 2026</a></li>
<li><a href="https://www.wol.com/2026/12/14/treasury-yields-bonds-fed-html/">WOL, US Treasury yields waver as investors weigh further rate hikes, Dec. 14, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/14/crypto-market-today-dec-14-crypto-slides-as-risk-off-mood-prevails/">The Motley Fool, Crypto market today, Dec. 14: crypto slides as risk-off mood prevails</a></li>
<li><a href="https://squawknews.com/news/1057893-european-markets-close-mixed-euro-stoxx-50-unchanged-dax-0-17-cac-40-0-17-ftse-100-0-3">Squawk News, European markets close mixed, Dec. 14, 2026</a></li>
<li><a href="https://ca.investing.com/news/economy-news/european-shares-edge-lower-as-miners-defence-stocks-drag-puma-tumbles-5012732">Investing.com (Reuters), European shares edge lower as miners, defence stocks drag; Puma tumbles, Dec. 14, 2026</a></li>
<li><a href="https://www.euronews.com/2026/12/14/european-stocks-edge-higher-as-oil-rebounds-from-four-month-lows">Euronews, European stocks edge higher as oil rebounds from four-month lows, Dec. 14, 2026</a></li>
<li><a href="https://www.ksat.com/business/2026/12/14/asian-shares-mostly-gain-after-wall-street-halts-a-global-sell-off/">AP via KSAT, Asian shares mostly gain after Wall Street halts a global sell-off, Dec. 14, 2026</a></li>
<li><a href="https://www.kotakneo.com/news/market-news/closing-bell-14-december-2026-benchmarks-finish-flat-at-the-end-of-todays-trade-amid-domestic-and-global-headwinds/">Kotak Neo, Closing bell, 14 December 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 14, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 14, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 14, 2026</a></li>
<li><a href="https://www.iux24.com/news/south-african-rand-weakens-against-a-firming-dollar-ahead-of-crucial-local-inflation-data-and-global-central-bank-decisions-20261214/">IUX24, South African rand slips on stronger dollar, Dec. 14, 2026</a></li>
<li><a href="https://arbiterz.com/naira-dollar-rate-december-14-2026-naira-weakens-to-n1397-50-in-official-market">Arbiterz, Naira-dollar rate, Dec. 14, 2026</a></li>
<li><a href="https://www.the-star.co.ke/news/infographics/2026-12-14-central-bank-of-kenyas-inflation-forecast">The Star (Kenya), Central Bank of Kenya's inflation forecast, Dec. 14, 2026</a></li>
<li><a href="https://www.ewn.co.za/2026/12/10/mtn-closer-to-taking-full-control-of-africas-largest-cell-tower-operator">EWN, MTN closer to taking full control of Africa's largest cell tower operator, Dec. 10, 2026</a></li>
<li><a href="https://billionaires.africa/2026/12/14/african-wealth-briefing-mon-dec-14-2026">Billionaires.Africa, African wealth briefing, Dec. 14, 2026</a></li>
<li><a href="https://thriveinmarkets.com/calendar/2026-12-14/">Thrive in Markets, Economic calendar, week of Dec. 14, 2026</a></li>
<li><a href="https://www.devdiscourse.com/article/international/4019979-wall-st-week-ahead-investors-seek-balm-in-tech-earnings-after-rocky-week">Devdiscourse (Reuters), Wall St Week Ahead: investors seek balm in tech earnings, Dec. 2026</a></li>
<li><a href="https://www.citinewsroom.com/2026/12/fidelity-bank-ghana-extends-ipo-offer-period-to-december-11/">Citi Newsroom, Fidelity Bank Ghana extends IPO offer period to December 11, Dec. 9, 2026</a></li>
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
 ('Dec 14, 2026', 'Nigeria', 'Nigeria raises ₦1.18 trillion at its bond auction, below the ₦2 trillion target', "Nigeria's Debt Management Office sold ₦1.18 trillion of government bonds at Monday's auction, 59.2% of the ₦2 trillion on offer, from bids of ₦1.28 trillion. Demand was concentrated in the May 2033 bond, which drew ₦823.19 billion of bids for ₦300 billion on offer; ₦731.19 billion was allotted at a stop rate of 17.50%. Bids for the March 2028 bond covered only a tenth of its ₦700 billion offer (stop rate 17.35%) and those for the August 2030 bond about a quarter (17.55%); the April 2029 bond cleared at 17.65%. The figures come from DMO data analysed by Cowry Asset Management and reported by Punch.", 'Why it matters: investors want to lock in long-dated naira yields of about 17.5% but shy away from shorter bonds, which suggests they expect rates to fall over time; the shortfall leaves the government to fill its borrowing gap elsewhere.', 'AFREEQUE (Punch)', 'https://afreeque.com/en/news/nigeria-raises-1-18-trillion-naira-below-target'),
 ('Dec 14, 2026', 'Kenya', "Kenya's central bank sees inflation above 7% until the spring", "New projections from the Central Bank of Kenya put inflation at 7.6% in December and January, 7.4% in February and 7.2% in March, before it eases to 6.7% in April and 6% from June to August 2027, and to 5.6% by November 2027. That keeps inflation at or above the top of the bank's 2.5% to 7.5% target range for the next few months. The bank held its benchmark rate at 8.75% on December 9.", 'Why it matters: if the forecasts hold, the central bank can keep rates steady and avoid a hike, but any new pressure from fuel, food or the shilling would push inflation further above its range.', 'The Star (Kenya)', 'https://www.the-star.co.ke/news/infographics/2026-12-14-central-bank-of-kenyas-inflation-forecast'),
 ('Dec 12, 2026', 'Ghana and Morocco', 'Attijariwafa to offer cash for minority shares in Societe Generale Ghana', "Morocco's Attijariwafa Bank will make a mandatory cash offer, in cedis, to minority shareholders of Societe Generale Ghana after it completes the purchase of a 55.22% stake (391.62 million shares) from Societe Generale; Ghana's pension fund SSNIT is buying a further 5%, taking it to 24.36%. Ghana's rules require a buyer passing 50% of voting rights to offer to buy out other holders. The price will be set when the 55.22% purchase completes, and holders will have 30 days to accept. The deal still needs final Bank of Ghana approval, ECOWAS competition clearance and a Ghana Stock Exchange no-objection. At the December 10 close of GH¢4.75, the bank was worth about GH¢3.37 billion ($269 million); it earned GH¢397 million in 2025.", "Why it matters: the deal adds to Moroccan banks' push into sub-Saharan Africa and gives minority investors in a listed Ghanaian bank a cash exit, with the price still to be set.", 'Billionaires.Africa', 'https://www.billionaires.africa/2026/12/12/ghanaian-tycoon-daniel-oforis-18-million-bank-stake-to-get-moroccan-buyout-offer/'),
 ('Dec 12, 2026', 'Nigeria and Ethiopia', "Dangote signs up to $269 million turbine deal with India's BHEL", "India's Bharat Heavy Electricals (BHEL) signed a contract on December 11 with Dangote Projects Free Zone Enterprise, worth ₹2,000 crore to ₹2,500 crore ($215 million to $269 million), to supply nine gas turbine generator packages for Dangote's fertiliser plants in Nigeria and Ethiopia, and to supervise their installation and commissioning. The work must be completed within 32 months. BHEL called it its largest-ever export order. Dangote holds 60% of a $2.5 billion fertiliser complex being built at Gode, in Ethiopia's Somali region.", "Why it matters: more fertiliser capacity in Nigeria and Ethiopia could cut import bills and support farm output, and the order shows Dangote's industrial spending continuing beyond its Lagos refinery.", 'Billionaires.Africa', 'https://www.billionaires.africa/2026/12/12/nigerian-billionaire-aliko-dangote-signs-269-million-turbine-deal-with-indias-bhel/'),
 ('Dec 10, 2026', 'South Africa and Nigeria', "Tribunal clears MTN's R38 billion takeover of tower firm IHS", "South Africa's Competition Tribunal approved MTN's R38 billion deal to buy the 75% of IHS Holding, Africa's largest cell tower operator, that it does not already own. Conditions include fair, non-discriminatory access to the towers for other mobile operators, no preferential treatment for MTN, and protection of local jobs and black ownership. The companies extended their deadline to complete the deal to December 17, and IHS is expected to be delisted from the New York Stock Exchange.", "Why it matters: owning its towers should lift MTN's margins across Africa, while the access conditions are meant to protect rival operators that rent space on IHS towers.", 'EWN', 'https://www.ewn.co.za/2026/12/10/mtn-closer-to-taking-full-control-of-africas-largest-cell-tower-operator'),
 ('Dec 11, 2026', 'Nigeria', 'Nigerian stocks lose ₦13.84 trillion in a week', "The Nigerian Exchange's All-Share Index fell 5.93% in the week to Friday, December 11, to 226,518.38 points, and market value dropped ₦13.843 trillion (5.92%) to ₦220.078 trillion. Decliners outnumbered gainers 62 to 15. Industrial goods led the fall (−8.92%), with Dangote Cement down 10% to ₦1,190.70, BUA Cement 9.4% and Dangote Petroleum Refinery 11.81% to ₦530; banks slipped only 0.91%. Trading volume more than doubled to 7.16 billion shares, mostly in Jaiz Bank, GTCO and FCMB. David Adonri of Highcap Securities blamed falling oil prices, political uncertainty ahead of the 2027 elections and declining foreign-exchange reserves.", "Why it matters: Nigeria's big industrial and refinery stocks are sensitive to oil and politics; a sustained slide would also weigh on the rights issues and fund raisings now open on the exchange, such as Oando's ₦50-a-share rights offer, which runs to January 15.", 'AFREEQUE (Vanguard, Punch)', 'https://afreeque.com/en/news/nigerian-stock-market-loses-13-84-trillion-naira-in-one-week'),
 ('Dec 11, 2026', 'Benin', 'Fitch upgrades Benin to BB-, with a stable outlook', "Fitch raised Benin's long-term sovereign rating to BB- from B+ on December 11, with a stable outlook. It cited growth expected above 7% a year until 2028, a budget deficit of 2.5% of GDP in 2025 (below the West African monetary union's 3% ceiling) and a favourable debt profile: 99% of borrowing at fixed rates, an average maturity above nine years, 57% concessional loans and an average interest cost of 3.4%. Public debt was about 50% of GDP at the end of 2025. Fitch warned that a sharp rise in debt or tighter financing could weigh on the rating.", 'Why it matters: Benin joins the small group of sub-Saharan countries rated in the BB range by all three major agencies, which can lower its borrowing costs on international markets, though BB- is still below investment grade.', 'AFREEQUE', 'https://afreeque.com/en/news/fitch-upgrades-benin-s-sovereign-rating-to-bb'),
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
<div class="dateline"><span class="meta">Updated Monday, December 14, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Nigeria's bond auction raised only 59% of its ₦2 trillion target, with investors crowding into the 2033 bond at 17.5% and shunning shorter maturities. South Africa's November inflation figures on Tuesday, expected at 5.4%, will shape the Reserve Bank's next move, and its 2035 bond yield fell to 8.48% on Monday. Kenya's central bank expects inflation to stay above 7% until about March before easing towards 6%. Benin's upgrade to BB- by Fitch rewards low deficits and cheap, long-dated debt.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Attijariwafa's coming cash offer gives minority holders of Societe Generale Ghana a possible exit once the price is set. Nigerian stocks are coming off a 5.9% weekly drop, with Dangote Cement and the Dangote refinery among the biggest fallers, while Oando's rights issue stays open until January 15. Fidelity Bank Ghana is due to list on December 21.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>MTN has competition approval for its R38 billion buyout of IHS, with a December 17 deadline to complete it. Dangote's up to $269 million turbine order with India's BHEL will power fertiliser plants in Nigeria and Ethiopia, adding to the group's industrial build-out.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>The naira weakened to ₦1,397.50 per dollar on the official window last week and Nigeria's reserves are slipping, while weak demand for short-dated bonds shows caution about the outlook. Oil near four-month lows hurts exporters such as Nigeria, and inflation in Kenya and South Africa is running above target. Check currency, execution and interest-rate risk before investing.</p></div>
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
