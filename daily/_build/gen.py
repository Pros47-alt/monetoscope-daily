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

rows = [("S&amp;P 500", "7,196.60", "+3.19%"), ("Dow 30", "48,973.79", "+2.21%"),
        ("Nasdaq Composite", "24,420.18", "+4.14%"), ("Russell 2000", "2,667.86", "+2.34%"),
        ("VIX (volatility)", "20.38", "−3.39 pts (−14.26%)"), ("2-year Treasury yield (Newsquawk, settlement)", "4.796%", "+8.5 bp"),
        ("10-year Treasury yield (Newsquawk, settlement)", "4.975%", "+7.2 bp"), ("30-year Treasury yield (Newsquawk, settlement)", "5.366%", "+6.3 bp"),
        ("US dollar index (approx. 4 p.m. ET)", "106.04", "−0.51%"),
        ("Bitcoin (approx. 4 p.m. ET)", "$46,076", "+4.84%"),
        ("Ether (2:04 p.m. ET, 24-hour change)", "about $1,483", "+10.6%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, 4:50 a.m. ET quote)", "level not given", "+87.25 (+1.25%)"),
                ("E-mini Nasdaq 100 (CME, 4:50 a.m. ET quote)", "level not given", "+504 (+1.92%)"),
                ("E-mini Dow (CBOT, 4:50 a.m. ET quote)", "level not given", "+286 (+0.6%)"),
                ("Nasdaq 100 futures (extended trading, after Micron results)", "level not given", "−0.7%"),
                ("10-year Treasury note (CBOT, Mar 2027, settlement)", "106-08", "−15+ ticks"),
                ("WTI crude oil (NYMEX, Jan 2027, settlement)", "$81.51", "+$3.17 (+4.05%)"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$89.66", "+$3.48 (+4.04%)"),
                ("Gold (COMEX, late-session quote)", "$3,719.50", "+2.22%"),
                ("Silver (COMEX, Mar 2027, European-morning quote)", "$43.335", "+3.75%"),
                ("Copper (latest quote)", "$5.41/lb", "+3.59%"),
                ("Natural gas (NYMEX, Jan 2027, 10:45 a.m. ET)", "$3.637", "−$0.26 (−6.7%)")]
futures_note = ("Figures are for Thursday, December 17. The E-mini S&amp;P 500, Nasdaq 100 and Dow changes are Reuters premarket quotes at 4:50 a.m. ET, which gave no price levels; after the close, Nasdaq 100 futures were down 0.7% in extended trading as Micron fell after its results (MyAllies). "
                "The 10-year T-note (H7) is Newsquawk's settlement. WTI (F7) and Brent (G7) are Reuters settlements; Newsquawk had WTI at $80.91 (+$2.97), which does not match Wednesday's $78.34 settlement plus its stated gain, so we use Reuters. "
                "Gold is The Company Chronicle's late-session futures quote (Vista Partners had $3,720.30, +2.24%); the contract month was not given. Silver is Upstox's COMEX March quote during the European morning. Copper is Trading Economics' latest quote, with no exchange or time given. Natural gas is an intraday quote, not a settlement (The Company Chronicle). "
                "We could not source the E-mini Russell 2000, closing levels for any E-mini contract, or agricultural futures (corn, wheat, soybeans, coffee, cocoa) for Thursday. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Thursday, December 17, 2026</span><span class="badge badge--closed">Today's edition: Thursday close, Nvidia leads the biggest rally in months as the Nasdaq jumps 4.1% and the S&amp;P 500 3.2%; oil surges 4% on tanker attacks, and the Bank of England surprises with a hold</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Thursday's close</h2></div>
<p class="notice">Figures are Thursday, December 17 closes unless a time is given. Stock index closes and the VIX are from Vista Partners; The Company Chronicle matches. Newsquawk's rounded closes differ slightly (S&amp;P 500 +3.23% at 7,199). Treasury yields are Newsquawk's settlement readings, compared with Wednesday; BabyPips had the 10-year near 4.995% at 4 p.m. ET. The dollar index and bitcoin are approximate 4 p.m. ET levels from BabyPips. Ether is CoinDesk's 2:04 p.m. ET price, with its change over 24 hours. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Chip stocks powered the biggest rally in months. The S&amp;P 500 rose 3.19% (222.52 points) to 7,196.60, the Nasdaq Composite 4.14% (971.68 points) to 24,420.18 and the Russell 2000 2.34% to 2,667.86, while the Dow gained 1,057.37 points (2.21%) to 48,973.79 (Vista Partners). All 11 S&amp;P 500 sectors rose (Reuters via AOL).</li>
<li>Nvidia jumped 11.75% to $137.77, the Dow's biggest gainer, after Commerce Secretary Howard Lutnick defended his department's handling of AI chip exports to China at a Senate hearing; markets took comfort that no new revelations emerged (Reuters via AOL, The Company Chronicle). Lutnick told the Senate Banking Committee the department saw it as unlikely that Nvidia's chips flowed directly to China, and the Nasdaq 100 rose 4.4%, adding more than $1.5 trillion in market value (NBC News via Yahoo Finance). The Philadelphia semiconductor index rose 8.65%, AMD 11.6% and Broadcom 7.87% (The Company Chronicle). Credo rose 15.7%, Astera Labs 14.7% and Robinhood 12.1% (Unusual Whales).</li>
<li>Micron closed 7.24% higher at $859.81 ahead of its results, then fell about 6% to 9% after hours even though record quarterly revenue of $63.61 billion and adjusted earnings of $39.93 a share beat forecasts, and it guided to about $68 billion next quarter (The Company Chronicle, FX Leaders, Unusual Whales). Moderna and Merck rallied on cancer-trial results, and Accenture beat forecasts but fell 3.1%; Lennar dropped 5.5% after disappointing results and Block agreed to a penalty over anti-money-laundering failures (Newsquawk, Unusual Whales).</li>
<li>Data were mixed. Weekly jobless claims fell to 181,000 against 195,000 expected, but the Philadelphia Fed manufacturing index slowed to 2.3 against 12.0 expected, housing starts fell 7.1% and building permits 8.2% (Newsquawk).</li>
<li>Sectors: technology (+5.5%) and communication services (+3.81%) led, followed by energy (+2.57%) and consumer discretionary (+2.34%). Consumer staples (+0.32%) and health care (+0.71%) gained least (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin snapped a four-day slide, climbing back above $46,000 and ending the US session around $46,076 (+4.84%) (BabyPips, CoinDesk). Ether rose about 10.6% over 24 hours to about $1,483 by 2 p.m. ET (CoinDesk).</li>
<li>Miner CleanSpark sold 7,442 bitcoin for about $372 million, and UBS is launching a fund to hold stablecoin reserves (CoinDesk). Chainalysis said crypto thefts in 2026 topped $10 billion, more than double 2025's total (Yahoo Finance).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil jumped 4% as Iran reportedly hit at least eight tankers in 24 hours, the most in a day since the war began in February, including near Fujairah and Basra. Brent settled $3.48 (4.04%) higher at $89.66 and WTI $3.17 (4.05%) higher at $81.51 (Reuters via LSE).</li>
<li>Metals rallied as the dollar eased: gold futures rose about 2.2% to $3,719.50 (The Company Chronicle), COMEX silver was up 3.75% at $43.335 in the European morning (Upstox), and copper rose 3.59% to $5.41 a pound (Trading Economics). US natural gas fell about 6.7% to $3.637 after a 55 billion cubic foot storage draw, about half the five-year average, left inventories 6.2% above normal (The Company Chronicle).</li>
<li>Stock index futures pointed sharply higher before the open, with Nasdaq 100 E-minis up 1.92% and S&amp;P 500 E-minis up 1.25% at 4:50 a.m. ET (Reuters); Nasdaq 100 futures slipped 0.7% in the evening after Micron's report (MyAllies). The March 10-year T-note future settled 15+ ticks lower at 106-08 (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, fell 14.26% to 20.38 as stocks surged (Vista Partners).</li>
<li>Futures price about 21 basis points of Fed tightening in January and about 39 by March (Newsquawk), and Cleveland Fed President Beth Hammack said she sees more rate increases ahead (BabyPips).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe ended a five-day losing streak: the STOXX 600 rose 1.18% to 636.48, Germany's DAX 1.41% to 25,172.39, France's CAC 40 0.80% to 8,077.40 and the FTSE 100 0.83% to 10,584.16. Chipmakers led, with STMicroelectronics up about 7%, and energy and miners gained 2.3% each; Deutsche Börse fell 2.5% after a US court ordered the turnover of Iranian central bank assets held at Clearstream (mlq.ai). Germany's Ifo business climate rose for an eighth month (mlq.ai).</li>
<li>Asia was mixed: Japan's Nikkei rose 3.0% and South Korea's Kospi 2.3% on AI-linked buying, with SoftBank up 11.2%, while Hong Kong's Hang Seng slipped 0.4% and the Shanghai Composite 0.2% (Squawk News, Al Jazeera). Taiwan's Taiex jumped 3.8% (Al Jazeera). India's Nifty 50 closed flat at 25,660.25 as IT stocks fell 2.1% (Marketcalls). We could not source an ASX 200 close.</li>
<li>Central banks: the ECB raised its deposit rate by a quarter point to 2.75%, its third hike this year, and lifted its 2027 inflation forecast to 3.1% (mlq.ai). The Bank of England surprised markets by holding at 4.00% in a 5-4 vote, with four members wanting a hike, and said a February increase is possible (BabyPips). Norges Bank held at 4.50%. The Bank of Japan decides early Friday, with a hike to 1.50% expected (BabyPips).</li>
<li>Africa: South Africa's producer inflation slowed to 7.9% in November from 8.1%, below the 8.2% expected; the JSE Top-40 fell 0.6% and the 2035 bond yield rose 5 basis points to 8.47% (CNBC Africa). Markets price a 68% chance of a SARB hike in late January (Trading Economics). Nigeria's All-Share index slipped 0.07% to 226,438.05, ending a two-day rally (Nairametrics). The Central Bank of Kenya held at 8.75% on December 9 (Africa Growth Intelligence).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar pulled back from Wednesday's 21-month high: the dollar index fell 0.51% to about 106.04, the euro rose 0.55% to $1.0730 after the ECB hike, the pound gained 0.29% to $1.2793 after briefly hitting a 20-month low on the Bank of England hold, and the dollar fell 0.43% to 161.51 yen (BabyPips). Norway's krone rose 1.2% on the oil spike (Reuters via AOL).</li>
<li>South Africa's rand was about 17.66 per dollar late in the day, 0.3% firmer (Trading Economics), after trading near 17.72, close to Wednesday's low for the year (CNBC Africa). Nigeria's naira was ₦1,399.38 per dollar on the official window on Wednesday, with parallel-market dealers selling at about ₦1,535 on Thursday morning; gross reserves were $52.44 billion on December 10 (WithinNigeria). See the African currencies tab on the live board for the shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields rose as the oil spike and the stock rally cut demand for bonds, with the short end leading: the 2-year yield rose 8.5 basis points to 4.796%, the 10-year 7.2 basis points to 4.975% and the 30-year 6.3 basis points to 5.366% (Newsquawk).</li>
<li>Germany's 10-year Bund yield rose about 8 basis points to 3.18% after the ECB hike and higher inflation forecasts, and the UK 10-year gilt yield rose about 7 basis points to 5.04% (Trading Economics). Japan's 10-year yield rose about 9 basis points to 2.66% ahead of Friday's expected BoJ hike (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>The Invesco QQQ rose 4.5% to $667.39 and the SPDR S&amp;P 500 ETF (SPY) 3.3% to $719.14; the Technology Select Sector SPDR (XLK) gained 5.7% and every sector fund closed higher (Unusual Whales). The equal-weight S&amp;P 500 ETF (RSP) rose only 1.73%, showing how much the gain was concentrated in big tech (The Company Chronicle).</li>
<li>US spot bitcoin ETFs lost $281.6 million on December 16, a fifth straight day of outflows, led by Fidelity's FBTC (−$137.9 million) and BlackRock's IBIT (−$120.8 million) (Bloomingbit, citing Farside Investors).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Friday, December 18: the Bank of Japan decision at about 03:00 GMT, with a hike to 1.50% expected; UK retail sales and German producer prices at 07:00 GMT; Canada retail sales at 8:30 a.m. ET; and the final University of Michigan consumer sentiment reading at 10:00 a.m. ET (BabyPips). Darden and Carnival report earnings, and it is monthly options expiration (The Vanderbilt Report). Ethiopia's Eurobond swap is due to settle (Africa Growth Intelligence).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://vistapglobal.com/stock-market-today-december-17-2026-nvidia-strongly-rebounds-as-all-sp-500-sectors-along-go-along-for-green-ride-ant-eprx-googl-mood-mu-nvda-ser-spcx-tsla-tsm-wimi/">Vista Partners, Stock market today, Dec. 17, 2026: Nvidia strongly rebounds</a></li>
<li><a href="https://thecompanychronicle.com/story/stocks-close-sp500-up-3-2-percent-nasdaq-4-1-percent-chips-december-17-2026">The Company Chronicle, Stocks close sharply higher: S&amp;P 500 jumps 3.2%, Nasdaq 4.1%, Dec. 17, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/us-market-wrap-stocks-rally-in-tech-led-rebound-weighing-on-bonds">Newsquawk, US market wrap: stocks rally in tech-led rebound, weighing on bonds, Dec. 17, 2026</a></li>
<li><a href="https://www.aol.com/articles/trading-day-nvidia-supercharges-wall-220137000.html">Reuters via AOL, Trading Day: Nvidia supercharges Wall Street surge, Dec. 17, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-17-dow-sp-500-nasdaq-lutnick-hearing-micron-earnings-on-deck-091548221.html">Yahoo Finance, Stock market today live, Dec. 17, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/stocks/articles/tech-stocks-gain-1-5-185011319.html">NBC News via Yahoo Finance, Tech stocks gain $1.5 trillion in value after Lutnick says ‘unlikely’ Nvidia chips went directly to China</a></li>
<li><a href="https://unusualwhales.com/news/stock-market-close-nvidia-leads-tech-rally-2026-12-17">Unusual Whales, QQQ jumps 4.5% and SPY adds 3.3% as Nvidia leads a broad tech rally, Dec. 17, 2026</a></li>
<li><a href="https://www.fxleaders.com/news/2026/12/17/micron-tops-estimates-as-revenue-soars-but-mu-dives-after-earnings/">FX Leaders, Micron tops estimates as revenue soars but MU dives after earnings, Dec. 17, 2026</a></li>
<li><a href="https://news.apps.myallies.com/story/210357/nasdaq-100-futures-decline-following-micron-technology-post-earnings-selloff">MyAllies, Nasdaq-100 futures decline following Micron post-earnings selloff, Dec. 17, 2026</a></li>
<li><a href="https://www.1049thewolf.com/2026/12/17/wall-st-futures-rise-as-chips-extend-rally-micron-results-awaited/">Reuters via 104.9 The Wolf, Wall St futures rise as chips extend rally; Micron results awaited, Dec. 17, 2026</a></li>
<li><a href="https://www.lse.co.uk/news/oil-prices-extend-gains-as-middle-east-tanker-attacks-fan-supply-concerns-41mhueztv60r4nn.html">Reuters via LSE, Oil prices settle up 4% as Middle East tanker attacks fan supply concerns, Dec. 17, 2026</a></li>
<li><a href="https://upstox.com/news/market-news/commodities/gold-silver-market-tracker-dec-17-mcx-gold-soars-over-1-26-lakh-silver-surges-2-1-key-things-in-focus/article-205193/">Upstox, Gold, silver market tracker, Dec. 17, 2026</a></li>
<li><a href="https://tradingeconomics.com/commodity/gold">Trading Economics, Gold, silver and copper prices, Dec. 17, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/natural-gas-storage-55-bcf-draw-futures-fall-december-17-2026">The Company Chronicle, Natural gas falls 7% as EIA reports a 55 Bcf draw, Dec. 17, 2026</a></li>
<li><a href="https://www.coindesk.com/tech/2026/12/17/live-updates-bitcoin-reclaims-usd45-000-as-dollar-eases-and-tech-stocks-rally">CoinDesk, Live updates: Bitcoin reclaims $46,000 as Nasdaq rockets higher, Dec. 17, 2026</a></li>
<li><a href="https://en.bloomingbit.io/feed/news/126785">Bloomingbit, US spot bitcoin ETFs post $281.6 million in outflows, Dec. 16, 2026</a></li>
<li><a href="https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-17">BabyPips, Financial and forex market recap, Dec. 17, 2026</a></li>
<li><a href="https://mlq.ai/news/european-stocks-close-up-12-as-chipmakers-rally-and-the-ecb-hikes/">mlq.ai, European stocks close up 1.2% as chipmakers rally and the ECB hikes, Dec. 17, 2026</a></li>
<li><a href="https://www.briefs.co/news/ecb-hikes-rates-to-2-75-as-boe-holds-at-4/">Briefs, ECB hikes to 2.75%; BoE holds at 4%, Dec. 17, 2026</a></li>
<li><a href="https://squawknews.com/news/1082476-asian-markets-close-nikkei-3-0-hang-seng-0-4-shanghai-0-2-kospi-2-3">Squawk News, Asian markets close, Dec. 17, 2026</a></li>
<li><a href="https://www.aljazeera.com/economy/2026/12/17/asian-stock-markets-climb-amid-renewed-faith-in-ai-boom">Al Jazeera, Asian stock markets climb amid renewed faith in AI boom, Dec. 17, 2026</a></li>
<li><a href="https://www.marketcalls.in/futures-and-options/post-market-report-17-december-2026.html">Marketcalls, Post-market report, Dec. 17, 2026: Nifty ends flat</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 17, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 17, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 17, 2026</a></li>
<li><a href="https://tradingeconomics.com/south-africa/currency">Trading Economics, South African rand, Dec. 17, 2026</a></li>
<li><a href="https://www.cnbcafrica.com/2026/south-african-rand-steady-near-yearly-low-as-markets-assess-producer-inflation">CNBC Africa (Reuters), South African rand steady near yearly low as markets assess producer inflation, Dec. 17, 2026</a></li>
<li><a href="https://www.withinnigeria.com/2026/12/17/dollar-to-naira-today-december-17-2026-official-nfem-rate-%E2%82%A61399-38-black-market-%E2%82%A61535/">WithinNigeria, Dollar to naira today, Dec. 17, 2026</a></li>
<li><a href="https://nairametrics.com/2026/12/17/nigerian-stock-market-sheds-n147-7-billion-ending-two-day-rally/">Nairametrics, Nigerian stock market sheds ₦147.7 billion, ending two-day rally, Dec. 17, 2026</a></li>
<li><a href="https://africagrowthintelligence.substack.com/p/africa-growth-brief-ghana-keeps-the">Africa Growth Intelligence, Africa Growth Brief, Dec. 15, 2026</a></li>
<li><a href="https://vanderbiltreport.com/week-ahead-december-14-20-2026/">The Vanderbilt Report, The week ahead: Dec. 14–20, 2026</a></li>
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
 ('Dec 17, 2026', 'South Africa', "South Africa's producer inflation slows to 7.9% as the rand hovers near its weakest this year", "Producer inflation slowed to 7.9% a year in November from 8.1% in October, below the 8.2% economists polled by Reuters had expected. It follows consumer inflation of 5.4% for November, up from 5.2%, released on Tuesday. The rand traded at 17.72 per dollar at midday on Thursday, after closing at 17.73 on Wednesday, its weakest close of the year, then firmed to about 17.66 later in the day. The JSE Top-40 index fell 0.6% and the 2035 government bond yield rose 5 basis points to 8.47%. Forward rate agreements price about a 68% chance of a Reserve Bank hike in late January, down from 72%.", "Why it matters: slowing factory-gate prices ease some pressure on future consumer inflation, but with oil climbing again and the rand weak, the Reserve Bank's January decision is still open; that matters for mortgage costs and bond returns.", 'CNBC Africa (Reuters)', 'https://www.cnbcafrica.com/2026/south-african-rand-steady-near-yearly-low-as-markets-assess-producer-inflation'),
 ('Dec 16, 2026', 'Nigeria', 'AfDB approves $400 million to bring solar power to 7.5 million Nigerians', "The African Development Bank's board approved a $400 million loan on December 15, announced the next day, as the first Nigerian phase of its Desert to Power solar programme for the Sahel. It will fund interconnected solar mini-grids alongside the national grid, standalone systems for remote communities and solar hybrid systems for selected hospitals and universities, reaching about 7.5 million people, including more than 1.5 million households and 250,000 small businesses. The bank expects 350,000 direct and indirect jobs. It uses performance-linked subsidies to attract private developers and expects about $450 million of private and local-currency capital, though that is not yet committed. Terms were not disclosed.", "Why it matters: unreliable power is one of the biggest costs for Nigerian businesses; the project creates openings for mini-grid developers, equipment suppliers and local lenders, if the private co-investment materialises.", 'The Rio Times', 'https://www.riotimesonline.com/afdb-400-million-nigeria-electricity-desert-to-power-2026'),
 ('Dec 16, 2026', 'Pan-Africa', 'Afreximbank backs a $10 billion fuel facility that lets countries pay in local currency', "Afreximbank said on December 16 that it is leading a $10 billion African fuel financing facility, backed by its Gulf Crisis Response Programme. Participating countries would pay for fuel entirely in their own currencies during the first year, cutting their immediate foreign-exchange needs for fuel imports by up to 75%. Dangote Refinery is expected to supply the first volumes, Afreximbank's trading arm ATMIN will handle cross-border supply and logistics, and Vista Bank France is a financing partner. Fuel imports cost the 24 reporting African economies nearly $127.5 billion a year, up to 41% of total imports in some countries. The bank did not name the participating countries.", "Why it matters: fuel imports drain dollar reserves and weaken currencies across the continent; with oil up sharply again this week, paying in local currency could ease that pressure and give African refiners such as Dangote a larger regional market.", 'Nairametrics', 'https://nairametrics.com/2026/12/16/dangote-refinery-to-supply-fuel-under-afreximbanks-10-billion-african-financing-deal/'),
 ('Dec 15, 2026', 'Nigeria and Mauritius', 'Dangote turns to Mauritius to help fund a $68 billion expansion', "Aliko Dangote met Mauritius's financial services minister, Jyoti Jeetun, on December 12, and they agreed to set up a joint working group to identify projects that could be financed or structured through Mauritius. The Dangote Group's plan, unveiled in Lagos on December 8, calls for at least $68 billion of investment across Africa by 2030, including 700,000-barrel-a-day refineries in Lamu, Kenya, and in Egypt, doubling the Lagos refinery to 1.4 million barrels a day, $15 billion for a new mining business and 10 gigawatts of power. The group plans to fund more than half from its own cash. Dangote also showed interest in ship refuelling in Mauritian waters. The refinery's shares closed at ₦529 on Monday, just above the ₦525 IPO price.", "Why it matters: a plan of this size will need large amounts of debt and equity from outside Nigeria, and Mauritius is pitching its financial centre as the platform to raise and structure it.", 'Billionaires.Africa', 'https://www.billionaires.africa/2026/12/15/africas-richest-man-looks-to-mauritius-to-help-fund-68-billion-expansion/'),
 ('Dec 14, 2026', 'Ethiopia', 'Ethiopia wins 98% bondholder backing to swap its defaulted Eurobond', "Holders of 98.46% of Ethiopia's defaulted $1 billion Eurobond consented to the government's exchange offer on December 14, far above the 75% threshold. The bond is swapped for $880 million of new notes due July 2029, a 12% cut in principal, plus about $99.4 million for missed interest. Settlement is expected on December 18. China separately agreed on December 11 to cancel four loans worth about $39 million. Fitch rated the proposed bond B- but kept Ethiopia at restricted default for now.", "Why it matters: closing the swap ends Ethiopia's three-year Eurobond default and should open the way to rating upgrades and, in time, a return to international markets.", 'Africa Growth Intelligence', 'https://africagrowthintelligence.substack.com/p/africa-growth-brief-ghana-keeps-the'),
 ('Dec 14, 2026', 'Zambia', 'Zambia secures a new $1.43 billion IMF programme', "The IMF's board approved a 36-month, $1.43 billion Extended Credit Facility for Zambia on December 14, with about $205 million paid out immediately. Half of each later disbursement supports the budget and the rest rebuilds foreign-exchange reserves, subject to six-monthly reviews. The budget deficit is expected to reach 5.9% of GDP in 2026 against an original 2.1% target, after fuel-tax cuts, weak VAT receipts and overspending by the Food Reserve Agency. Public debt is projected to fall to 81% of GDP this year from 127.8% in 2024, and growth to slow from 5.6% to 4.9% in 2027 because of El Niño. S&amp;P upgraded Zambia to B- in November.", "Why it matters: the deal anchors Zambia's recovery from its 2020 default and ties new money to tax, mining-licence and state-company reforms; with copper up 3.6% on Thursday, investors in Zambian mining and debt will watch whether the deficit target is met.", 'Africa Briefing', 'https://africabriefing.com/zambia-secures-new-1-43bn-imf-deal/'),
 ('Dec 14, 2026', 'Cameroon', 'Cameroon borrows €550 million over 15 years at 5.61%, backed by an AfDB guarantee', "Cameroon finalised a 15-year, €550 million (about CFA360.8 billion) loan at 5.61%, its first sustainable loan, with the African Development Bank guaranteeing up to €466 million, or 84.7%. The money is earmarked for renewable energy, clean transport, water, health, education, housing and food security, and part may repay a €200 million bridge loan from June. The rate is 2.18 percentage points below the effective 7.79% on a $750 million London loan in January, and the maturity is more than twice as long. The loan brings Cameroon's CFA1,000 billion external financing programme for 2026 to 99.8% of target. Fitch cut Cameroon to B- in October.", "Why it matters: development-bank guarantees can sharply cut borrowing costs for lower-rated African governments, though fees and hedging mean the savings are smaller than the rate gap suggests.", 'AFREEQUE (Camer.be)', 'https://afreeque.com/en/news/cameroon-borrows-550-million-over-15-years-at-5-61'),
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
<div class="dateline"><span class="meta">Updated Thursday, December 17, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>South Africa's producer inflation slowed to 7.9%, but markets still price about a 68% chance of a January SARB hike, and the 2035 bond yield rose to 8.47%. Ethiopia's Eurobond swap is due to settle on December 18, ending its default, and Zambia's new $1.43 billion IMF deal ties fresh money to a tighter budget. Cameroon's €550 million, 15-year loan at 5.61% shows how an AfDB guarantee can cut a B- borrower's costs. Kenya held at 8.75% on December 9, and Nigeria's policy rate is 23% with inflation at 13.92%.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Nigeria's All-Share index slipped 0.07% to 226,438.05 on Thursday, ending a two-day rally. South Africa's JSE Top-40 fell 0.6% even as global stocks rallied. Dangote Petroleum Refinery shares closed at ₦529 on Monday, only just above their ₦525 IPO price.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>The AfDB's $400 million Desert to Power loan opens Nigeria's solar mini-grid market to private developers, with about $450 million of private capital expected. Afreximbank's $10 billion fuel facility would let countries pay for fuel in local currency, with Dangote Refinery as first supplier, and Dangote wants to raise part of a $68 billion African expansion through Mauritius.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Oil jumped 4% on Thursday on tanker attacks in the Gulf, which helps exporters such as Nigeria but raises import bills and inflation elsewhere. The rand is near its weakest this year at about 17.7 per dollar, and the naira was ₦1,399.38 officially and about ₦1,535 on the parallel market, with Nigeria's reserves down to $52.44 billion. Rising US and European rates raise refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
