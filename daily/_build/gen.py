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

rows = [("S&amp;P 500", "7,349.16", "+0.66%"), ("Dow 30", "49,799.83", "+0.45%"),
        ("Nasdaq Composite", "25,017.28", "+0.52%"), ("Russell 2000", "2,695.66", "+0.32%"),
        ("VIX (volatility)", "17.00", "−0.39 pts"), ("2-year Treasury yield (Newsquawk, settlement)", "4.858%", "+3.6 bp"),
        ("10-year Treasury yield (Newsquawk, settlement)", "5.014%", "+2.9 bp"), ("30-year Treasury yield (Newsquawk, settlement)", "5.401%", "+2.6 bp"),
        ("US dollar index (late)", "106.21", "−0.22%"),
        ("Bitcoin (15:00 UTC, 24-hour change)", "$45,091.61", "−2.3%"),
        ("Ether (15:00 UTC, 24-hour change)", "$1,481.43", "−3.1%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, Mar 2027)", "7,372.00 (Fri settle)", "+0.53% (Mon, 4:01 p.m. ET)"),
                ("E-mini Nasdaq 100 (CME)", "28,118.25 (Fri settle)", "−0.08% (Mon, 4:01 p.m. ET)"),
                ("E-mini Dow (CBOT)", "50,003 (Fri settle)", "+0.4% (Mon pre-market)"),
                ("E-mini Russell 2000 (CME)", "level not available", "+0.4% (Mon pre-market)"),
                ("10-year Treasury note (CBOT, Mar 2027, settlement)", "105-31+", "−7 ticks"),
                ("WTI crude oil (NYMEX, Feb 2027, settlement)", "$81.67", "+$0.98 (+1.21%)"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$90.61", "+$0.59 (+0.66%)"),
                ("Brent crude oil (ICE, Mar 2027, settlement)", "$88.59", "+$0.79"),
                ("Gold (COMEX, Feb 2027, late quote)", "$3,634.60", "−1.2%"),
                ("Silver (COMEX, Mar 2027, close)", "$42.31", "−$0.83"),
                ("Copper (COMEX, Monday morning quote)", "$5.51/lb", "+1.1%"),
                ("Natural gas (NYMEX, Jan 2027, close)", "$3.50", "−$0.07 (−2.02%)")]
futures_note = ("Figures are for Monday, December 21. WTI February (G7), Brent March (H7) and the March 10-year T-note (H7) are Newsquawk settlements. "
                "Brent February is the settlement reported by AP (via CMG Plus) and Investrade; it matches Friday's $90.02 plus 59 cents. The January WTI contract expired on Monday. "
                "Gold (February) is The Company Chronicle's late-Monday quote. Silver (March) and natural gas (January) are from Investrade's closing recap; Investrade gives silver's change as −2.93%, which does not match its 83-cent drop, so we show the dollar change only. "
                "Copper is a Monday-morning reading (about 9:00 GMT) of Yahoo Finance futures data compiled by the Commodity Risk Monitor brief, not a settlement. "
                "We could not source Monday settlement levels for the E-minis: the levels shown are Friday's settlements (BBN Times; March 2027 for the S&amp;P 500, contract month not given for the others), and the changes are Monday's moves from TraderX's 4:01 p.m. ET close update (S&amp;P 500 and Nasdaq 100) and Options Oracle's pre-market note (Dow and Russell 2000). "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Monday, December 21, 2026 · after the US close</span><span class="badge badge--closed">Stocks rise a fourth day: the S&amp;P 500 adds 0.66% to 7,349 as the 10-year yield climbs back above 5%; Anthropic slips 4.2% on its first day in the Nasdaq 100, and Brent holds above $90</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Monday's close</h2></div>
<p class="notice">Figures are Monday, December 21 closes unless a time is given. Stock index closes and the VIX are from The Company Chronicle; AP (via CMG Plus), Investrade and Vistap match. The VIX change is measured from Friday's 17.39 close. Treasury yields are Newsquawk's settlement readings; The Company Chronicle had the 2-year at 4.86% and the 10-year at 5.02%. The dollar index is BabyPips' late reading; Investrade had it down about 0.1%. Bitcoin and ether are The Crypto Times' readings at 15:00 UTC with their 24-hour changes; Vistap had bitcoin at $44,925 (−2.22%) at the US close and TraderX at $44,640 (−4.13%), so the exact figure depends on the time. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Stocks rose for a fourth straight day in quiet pre-holiday trade. The S&amp;P 500 gained 0.66% (47.83 points) to 7,349.16, the Dow 225.20 points (0.45%) to 49,799.83, the Nasdaq Composite 0.52% to 25,017.28 and the Russell 2000 0.32% to 2,695.66 (The Company Chronicle, AP via CMG Plus). The S&amp;P 500 is up 6.6% from its December 15 low but still 6.0% below its October 6 record (The Company Chronicle), and sits just under its 200-day average near 7,380 (Investrade).</li>
<li>Big tech led: Alphabet rose 2.7% to $290.16 after early praise for its Gemini Helium model, Broadcom gained 2.2%, Amazon 2.0% and Microsoft 1.5% (The Company Chronicle). Chips lagged after the Senate passed limits on AI chip exports to foreign adversaries: Nvidia edged up 0.2% after swinging between a 3.3% gain and a loss, AMD fell 1.5% and the Philadelphia semiconductor index 0.67% (AP via CMG Plus, The Company Chronicle).</li>
<li>Nasdaq 100 changes took effect: Anthropic fell 4.2% to $148.50 on its first day in the index, its first drop after a six-day rally, while General Motors rose 7.4%, the best performer in the S&amp;P 500 (AP via CMG Plus). Cars.com jumped about 32% after Capital One agreed to buy it for $17 a share in cash, about $993 million; Vistra gained 6.5% after saying it is studying new nuclear capacity at its Shippingport, Pennsylvania plant that could supply Amazon (AP via CMG Plus). Viking Therapeutics sank 26% after AbbVie licensed a rival obesity drug from a Chinese company (Newsquawk, Vistap).</li>
<li>Data were thin: the Chicago Fed National Activity Index fell to −0.15 in November against a forecast of +0.2 (BabyPips).</li>
<li>Sectors: ten of 11 rose. Communication services led (+1.95%) and consumer staples were the only decliner (−0.85%), according to Newsquawk; TraderX also had energy (+1.51%) and industrials (+0.81%) among the leaders. PepsiCo was down 1.25% at midday (Benzinga).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin kept sliding as stocks rose. It traded at $45,091.61 at 15:00 UTC, down 2.3% over 24 hours, in a range of $44,674.64 to $46,912.31; ether fell 3.1% to $1,481.43 (The Crypto Times). By the US close it was around $44,900 (Vistap). The Crypto Times put the total crypto market value at $1.732 trillion, down 5.3%.</li>
<li>About $262.9 million of positions were liquidated over 24 hours, 77.7% of them bets on rising prices, according to CoinGlass data cited by The Crypto Times. Bitcoin is down about 50% this year and on course for its first back-to-back annual loss, after a 6% drop in 2025 (Investrade).</li>
<li>Coinbase rose about 4% after chief executive Brian Armstrong said the era of speculative token trading is over; Strategy was flat after Barclays cut its price target to $75 from $175 (Vistap).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil rose again after Iran widened attacks on tankers outside the Persian Gulf and Houthi rebels hit a pier near Saudi Arabia's Jazan refinery over the weekend (Nation Thailand, BabyPips). WTI's February contract settled 98 cents higher at $81.67 and Brent's March contract 79 cents higher at $88.59 (Newsquawk); Brent's February contract settled at $90.61, up 59 cents (AP via CMG Plus). Oil is up more than 40% this year (Investrade).</li>
<li>Metals fell as the 10-year yield topped 5%, raising the cost of holding assets that pay no interest (BabyPips): February gold traded near $3,634.60 late in the day, down 1.2% (The Company Chronicle), and March silver fell 83 cents to $42.31 (Investrade). Copper was firmer, near $5.51 a pound on Monday morning (Commodity Risk Monitor), after Anglo American suspended work at its Los Bronces mine in Chile (El Fondo). January natural gas fell 2.0% to $3.50 (Investrade).</li>
<li>Stock index futures followed the cash market: the S&amp;P 500 future was up 0.53% at the 4:01 p.m. ET close and the Nasdaq 100 future down 0.08% (TraderX). The March 10-year T-note future settled 7 ticks lower at 105-31+ (Newsquawk).</li>
<li>Agriculture: in a Monday-morning snapshot of Yahoo Finance futures data, cocoa was up 3.3%, coffee 2.6%, wheat 1.7%, corn 1.6% and soybeans 1.4% (Commodity Risk Monitor); these are early readings, not settlements.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, slipped 0.39 points to 17.00, its fourth decline in a row (The Company Chronicle, Vistap).</li>
<li>Futures price about 21 basis points of Fed tightening in January, 39 by March and 61 by September, up from 57.5 (Newsquawk); Investrade and Vistap put the chance of a January hike at 83% to 85%. The effective fed funds rate is 4.14% after the December 9 hike to a 4.00% to 4.25% range (Newsquawk, Vistap).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe rose on Wall Street's tech rebound in thin holiday trade: the STOXX 600 gained 0.52% to 647.10, Germany's DAX 1.26% to 25,786.97, France's CAC 40 0.82% to 8,221.56 and the FTSE 100 0.64% to 10,753.45 (El Fondo). Carmakers gained as the EU and UK agreed to delay post-Brexit rules on electric vehicles and batteries by two years, avoiding a 10% tariff from January 1: Stellantis rose 5.4% and Volkswagen 2.7%. Anglo American fell 3.2% and Novartis 2.2% after a late-stage drug trial missed its main goal (El Fondo).</li>
<li>Asia followed Friday's Wall Street rally: Japan's Nikkei rose 1.58% to 61,438.76, South Korea's Kospi 2.7%, Taiwan 2.8%, Hong Kong's Hang Seng 1.0% and the Shanghai Composite 0.1% (Squawk News, Vistap). Australia's ASX 200 gained about 0.9% to 8,866.40 (AP). Japanese defence stocks jumped after a new national security strategy, with Mitsubishi Heavy up 8.3% in Tokyo trading (AP). India fell: the Nifty 50 lost 0.68% to 25,553 and the Sensex 0.58%, led by state-owned banks, cement and metals (Upstox).</li>
<li>Central banks: the Bank of Japan's hike to 1.5% took effect, and Goldman Sachs expects further hikes in March and June to 2% (BabyPips). China kept its one-year and five-year loan prime rates at 3.00% and 3.50% for a 19th month (BabyPips). New York Fed President John Williams said AI spending could add to inflation pressure (BabyPips).</li>
<li>Africa: the South African Reserve Bank holds its repo rate at 7.25%, with its next decision on January 28 (Trading Economics, The Rio Times). The Rio Times' Monday brief listed the JSE Top 40 at 101,190 (+1.14%) at its latest close.</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar eased slightly from near 21-month highs: the dollar index slipped 0.22% to about 106.21 (BabyPips), after eight straight weekly gains (Investrade). The euro rose 0.25% to 1.0699 and the pound held at 1.2771, while the yen stayed weak at 161.73 per dollar (BabyPips), touching 161.94 as traders watched for possible intervention (Newsquawk, BabyPips). The Australian dollar outperformed, up 0.51% (BabyPips).</li>
<li>South Africa's rand was little changed at about 17.74 per dollar, near its weakest since September 2025 (Trading Economics). Nigeria's naira closed Friday at ₦1,399 per dollar on the official market, with a weighted average of ₦1,396.99, and parallel-market dealers sold at ₦1,530 on Monday (WithinNigeria). See the African currencies tab on the live board for the shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields rose in quiet trade: the 2-year settled at 4.858% (+3.6 basis points), the 10-year at 5.014% (+2.9) and the 30-year at 5.401% (+2.6) (Newsquawk). The 10-year is back above 5% for the first time since December 8 (The Company Chronicle). The Treasury sells $13 billion of 20-year bonds on Tuesday (Newsquawk).</li>
<li>Abroad, Germany's 10-year Bund yield rose 3 basis points to 3.20%, the UK 10-year gilt yield 2 basis points to 5.03%, and Japan's 10-year yield edged up to 2.71% after Friday's BoJ hike (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>Cybersecurity ETFs CIBR, HACK and BUG all hit record highs (Vistap). SPY rose 0.57%, QQQ 0.19% and IWM 0.30% by the close (TraderX).</li>
<li>US spot bitcoin ETFs took in a net $12.55 million on Friday, led by BlackRock's IBIT ($18.57 million), and spot ether ETFs $43 million on December 18; both figures predate Monday's crypto drop (The Crypto Times). Index funds tracking the Nasdaq 100 bought Anthropic on its first day in the index; JPMorgan estimated about $12.8 billion of passive buying (Vistap).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Tuesday, December 22: Conference Board consumer confidence at 10:00 a.m. ET (forecast 103.7), Paychex results before the open and KB Home after the close, and a $13 billion 20-year bond auction (BabyPips, TraderX, Newsquawk).</li>
<li>Wednesday, December 23 at 8:30 a.m. ET: November personal income and PCE inflation (core expected up 0.2% on the month), the final third-quarter GDP estimate (forecast 4.3%) and durable goods orders, then new home sales at 10:00 a.m. (Vistap, TraderX). The Treasury also sells $28 billion of 2-year floating-rate notes and $24 billion of 5-year TIPS (Newsquawk).</li>
<li>Thursday, December 24: weekly jobless claims; US stocks close early at 1:00 p.m. ET. Friday, December 25: US markets are closed for Christmas (The Company Chronicle, Vistap).</li>
<li>Abroad: UK final third-quarter GDP and minutes from the RBA, Riksbank and Bank of Japan (Newsquawk). Africa: Botswana's third-quarter GDP on December 23 and Zambia's December inflation on December 24; the SARB decides on rates on January 28 and Nigeria votes on January 16 (The Rio Times). The US-China trade truce expires on January 10 (Vistap).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://thecompanychronicle.com/story/stocks-close-sp500-fourth-gain-10-year-back-above-5-percent-december-21-2026">The Company Chronicle, S&amp;P 500 gains a fourth day to 7,349 as the 10-year yield climbs back above 5%, Dec. 21, 2026</a></li>
<li><a href="https://www.cmg-plus.com/2026/12/21/20158/">CMG Plus (AP), The closing bell: US stocks roll to another gain, Dec. 21, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/us-market-wrap---stocks-and-yields-climb-in-quiet-holiday-trade-as-attention-turns-to-pce">Newsquawk, US market wrap: stocks and yields climb in quiet holiday trade as attention turns to PCE, Dec. 21, 2026</a></li>
<li><a href="https://investrade.com/market-review-december-21-2026/">Investrade, Market review, Dec. 21, 2026</a></li>
<li><a href="https://vistapglobal.com/wall-street-opens-christmas-week-higher-as-tech-rebound-extends-and-the-10-year-yield-holds-above-5-ant-apo-asts-eprx-googl-hack-modd-nvda-ser-spcx/">Vistap Global, Daily market summary, Dec. 21, 2026</a></li>
<li><a href="https://traderxresearch.com/digest/2026-12-21">TraderX Research, Daily market digest, Dec. 21, 2026</a></li>
<li><a href="https://www.benzinga.com/etfs/sector-etfs/26/12/64344714/consumer-staples-only-sector-lower-in-monday-trading-as-consumer-staples-falls-102">Benzinga, Consumer staples only sector lower in Monday trading, Dec. 21, 2026</a></li>
<li><a href="https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-21">BabyPips, Financial and forex market recap, Dec. 21, 2026</a></li>
<li><a href="https://www.bbntimes.com/financial/s-p-500-futures-rise-1-53-to-7-372-as-the-ai-rebound-lifts-wall-street-what-to-expect-before-pce-inflation-and-the-christmas-week">BBN Times, S&amp;P 500 futures rise 1.53% to 7,372, Dec. 2026</a></li>
<li><a href="https://optionsoracle.substack.com/p/futures-rise-into-christmas-week">Options Oracle, Futures rise into Christmas week, Dec. 21, 2026</a></li>
<li><a href="https://nationthailand.com/news/world/40074861">Nation Thailand, Brent rises 0.6% on Dec 21 as Iran steps up tanker attacks</a></li>
<li><a href="https://github.com/tristanXHEC/commodity-risk-monitor/issues/9">Commodity Risk Monitor, Commodity brief, Mon 21 Dec 2026 (Yahoo Finance futures data)</a></li>
<li><a href="https://www.cryptotimes.io/2026/12/21/crypto-market-falls-5-3-to-1-732t-as-bitcoin-drops-2-and-ether-sheds-3/">The Crypto Times, Crypto market falls 5.3% to $1.732T as bitcoin drops 2% and ether sheds 3%, Dec. 21, 2026</a></li>
<li><a href="https://www.el-fondo.com/en/news/stoxx-600-rises-052-on-wall-street-tech-gains">El Fondo, Stoxx 600 rises 0.52% on Wall Street tech gains, Dec. 21, 2026</a></li>
<li><a href="https://squawknews.com/news/1118082-asian-markets-close-nikkei-1-6-hang-seng-1-0-shanghai-0-1-kospi-2-7">Squawk News, Asian markets close, Dec. 21, 2026</a></li>
<li><a href="https://www.wsls.com/business/2026/12/21/asian-shares-advance-after-us-stocks-rally-to-their-best-3-day-stretch-since-two-aprils-ago/">AP via WSLS, Asian shares advance after US stocks rally, Dec. 21, 2026</a></li>
<li><a href="https://upstox.com/news/market-news/stocks/market-wrap-dec-21-sensex-closed-376-pts-lower-nifty-50-ends-at-25-553-adani-enterprises-leads-pack-of-losers/article-205392/">Upstox, Market wrap, Dec. 21, 2026: Nifty 50 ends at 25,553</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 21, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 21, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 21, 2026</a></li>
<li><a href="https://tradingeconomics.com/south-africa/currency">Trading Economics, South African rand, Dec. 21, 2026</a></li>
<li><a href="https://www.withinnigeria.com/2026/12/21/dollar-to-naira-today-december-21-2026-nfem-cbn-rate-and-black-market-price/">WithinNigeria, Dollar to naira today, Dec. 21, 2026</a></li>
<li><a href="https://www.riotimesonline.com/africa-intelligence-brief-monday-december-21-2026">The Rio Times, Africa intelligence brief, Dec. 21, 2026</a></li>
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
 ('Dec 18, 2026', 'Benin', 'EBRD opens a €20 million trade finance line for Coris Bank International Benin', "The European Bank for Reconstruction and Development said on December 18 that it is providing a €20 million trade finance line to Coris Bank International Benin, one of the country's largest commercial banks, under its Trade Facilitation Programme. The programme gives guarantees to international banks that confirm the bank's letters of credit and provides short-term financing for import and export deals, along with technical assistance and training for the bank. Benin became an EBRD shareholder in 2024 and a country where the bank invests in July 2025.", "Why it matters: trade finance is scarce and costly for many West African firms; a guaranteed line from a development bank makes it easier for Beninese importers and exporters to get letters of credit accepted abroad, and shows the EBRD building up its new sub-Saharan business.", 'EBRD', 'https://www.ebrd.com/home/news-and-events/news/2026/ebrd-commits-eur-20-million-to-cbi-benin.html'),
 ('Dec 18, 2026', 'Zimbabwe and South Africa', "Implats to take full control of Zimbabwe's Mimosa platinum mine for $220 million", "Impala Platinum (Implats) agreed on December 18 to buy Sibanye-Stillwater's 50% of Mimosa, a platinum mine on Zimbabwe's Great Dyke, for $220 million in cash, according to notices on the JSE. The two companies each own half of the Mauritius-registered holding company, and Implats' refining arm already buys all of Mimosa's concentrate. The deal lifts Implats' managed output by about 123,000 ounces to about 245,000 ounces a year of 6E concentrate. It needs regulatory approvals and is expected to close in the second quarter of 2027. Sibanye called Mimosa a mature, non-operated asset and said the sale supports lower debt; it noted the mine needs investment in its North Hill project. Sibanye keeps half of Mimosa's dividends for its financial year to June 2027.", 'Why it matters: it is one of the larger mining deals in Zimbabwe this year and concentrates the mine under one owner that must fund the next phase; investors in Implats get more Zimbabwean exposure, with the country risk that comes with it.', 'The Rio Times', 'https://www.riotimesonline.com/implats-buys-rest-of-mimosa-zimbabwe-platinum-mine/'),
  ('Dec 18, 2026', 'DR Congo', 'IMF releases about $755 million to DR Congo as Ebola and conflict weigh on the economy', "The IMF board approved nearly $755 million for the Democratic Republic of Congo on December 18 after reviewing its two programmes: $489.3 million under the Extended Credit Facility and $265.7 million under the climate-focused Resilience and Sustainability Facility. The IMF also added about 399.75 million SDRs to support the response to the Bundibugyo Ebola outbreak, which the health ministry says had caused 13,493 confirmed cases and 6,767 deaths by December 17. The IMF expects growth above 5% in 2026 and over the medium term, with inflation slightly above 9% at year-end on higher oil and food prices, and rates the country's debt risk as moderate. All June 2026 targets were met, and it urged tighter control of public spending and more domestic revenue.", "Why it matters: the money props up reserves and the budget of Africa's largest copper and cobalt producer at a hard moment; for investors in its mining sector, staying on track with the IMF is a key signal of macro stability, while the epidemic and the conflict in the east remain the main risks.", 'AFREEQUE', 'https://afreeque.com/en/news/imf-releases-755-million-dollars-for-dr-congo'),
 ('Dec 18, 2026', 'Pan-Africa', 'US-Africa Business Summit tallies $5.9 billion of deals, from Guinean power lines to a Sierra Leone gas terminal', "A US State Department fact sheet published on December 18 put the deals, investments and financing commitments announced at the 18th US-Africa Business Summit, held in Port Louis, Mauritius, on December 6 to 9, at $5.9 billion, $1.9 billion more than last year. They include a contract for Weldy Lamont to build transmission lines and substations in Guinea, backed by a $1 billion letter of interest from the US Export-Import Bank; binding heads of terms between Nant Power and Sierra Leone's government for a $300 million LNG import terminal; Absa Bank arranging up to $80 million for an Anzana Electric hydropower project supplying First Quantum's copper mines in Zambia; more than $8.3 million from the DFC and USTDA toward Buenassa Resources' copper and cobalt refinery in DR Congo; and an estimated $200 million Mauritius Africa Asia Cable from Google, Emtel and Mauritius Telecom.", "Why it matters: the list shows where US money is heading in Africa: power, gas and minerals processing tied to copper and cobalt. Letters of interest and heads of terms are early steps, though, so not all of the $5.9 billion is committed funding.", 'allAfrica (US State Department fact sheet)', 'https://allafrica.com/stories/202612180442.html'),
 ('Dec 17, 2026', 'Mozambique, Zambia, Senegal, Ghana and South Africa', 'Grit sells $179 million of African properties to Heriot founder Steven Herring as the PIC takes its development arm', "Companies controlled by Steven Herring, founder and chairman of the JSE-listed Heriot REIT, agreed to take over 12 properties from Grit Real Estate Income Group for about $179.2 million, most of it in property-level debt (about $143.9 million) and a revolving credit facility (about $35.3 million) that they will assume. The portfolio includes six properties in Mozambique, among them Tete Mall, three shopping centres in Zambia including Mukuba Mall, the Club Med resort at Cap Skirring in Senegal, and an office building each in South Africa and Ghana. It needs lender and regulatory approval by March 31, 2027. Separately, South Africa's Public Investment Corporation, Grit's largest shareholder with 22.44%, will pay up to $149.1 million in cash for Grit's stake in its development platform and management company, with nearly all of the cash going to Grit's creditors.", "Why it matters: the restructuring moves a large pan-African property portfolio into private hands and shows how heavily indebted landlords are being rescued; tenants and lenders in Mozambique and Zambia get a new owner, while Grit's shareholders are left with a much smaller company.", 'Billionaires.Africa', 'https://www.billionaires.africa/2026/12/17/south-african-property-tycoon-steven-herring-to-buy-179-million-african-property-portfolio/'),
 ('Dec 16, 2026', 'Nigeria', "Nigeria's inflation eases to 13.92%, but a December bond sale falls short and borrowing costs climb", "Headline inflation slowed to 13.92% a year in November from 14.06% in October, the lowest this year, the statistics office said on December 15, though prices rose 1.10% in the month, up from 0.43% in October, and food inflation was 17.94% (Legit.ng). Nigeria's Debt Management Office offered ₦2 trillion of bonds on December 14 but received only ₦1.28 trillion of bids, a cover of 0.64 times and the weakest of its twelve auctions this year, and sold ₦1.18 trillion, about 59% of the offer. Accepted yields ranged from 17.35% to 17.65%, up 0.46 to 0.66 percentage points from November (The Rio Times). Separately, the average yield on Nigeria's dollar Eurobonds rose 11 basis points in a week to 7.93%, according to an AIICO Capital update reported on December 16, as the Fed's December 9 hike weighed on demand. The 2026 budget deficit is ₦31.45 trillion, with ₦29.19 trillion to be borrowed.", "Why it matters: higher yields mean better returns for new buyers of Nigerian bonds, but they raise the government's financing bill, and a weak auction suggests investors want still higher rates while the Central Bank of Nigeria holds its policy rate at 23%.", 'The Rio Times', 'https://www.riotimesonline.com/nigeria-december-2026-bond-auction-misses-target'),
 ('Dec 14, 2026', 'Zambia', 'IMF approves a $1.43 billion programme for Zambia but faults overspending on maize', "The IMF board approved a new 36-month Extended Credit Facility for Zambia worth about $1.43 billion on December 14, releasing about $205 million at once; the previous programme, which ended in January 2026, disbursed about $1.7 billion. The IMF said much higher than budgeted spending by the Food Reserve Agency, which built a record maize stock of about 3.1 million tonnes, along with weaker VAT receipts and temporary fuel-tax relief, pushed the 2026 budget deficit to 5.9% of GDP against a target of 2.1% (6.1% on the IMF's cash basis). It expects growth of 5.6% in 2026 and 4.9% in 2027, inflation of 7% at the end of 2026, and reserves of $5.9 billion, about 3.7 months of imports. Reviews come every six months.", "Why it matters: the new money supports Zambia's reserves and the kwacha after its debt restructuring, but the IMF's warning on spending is a signal for bond investors to watch fiscal discipline before the next review; Zambia's December inflation is due on December 24.", 'The Rio Times', 'https://www.riotimesonline.com/zambia-imf-fra-spending-fiscal-slippages-2026/'),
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
<div class="dateline"><span class="meta">Updated Monday, December 21, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>The IMF approved a new $1.43 billion programme for Zambia, though it blamed maize purchases for pushing the deficit to 5.9% of GDP, and released about $755 million to DR Congo. Nigeria's inflation eased to 13.92%, but its December bond sale drew bids for only 64% of the ₦2 trillion offered, at yields of up to 17.65%. South Africa's Reserve Bank holds at 7.25%, with its next decision on January 28.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>The JSE Top 40 was at 101,190 (+1.14%) at its latest close in The Rio Times' Monday brief. Implats' $220 million cash purchase of the other half of Mimosa adds Zimbabwean platinum exposure for JSE investors, and Grit's sale of 12 properties to Steven Herring's companies reshapes one of the few pan-African listed landlords.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>The US-Africa Business Summit's $5.9 billion of deals centre on power, gas and minerals: transmission lines in Guinea, an LNG terminal in Sierra Leone, hydropower for Zambia's copper mines and a copper-cobalt refinery in DR Congo. The EBRD's €20 million trade line for Coris Bank International Benin helps importers and exporters get letters of credit accepted abroad.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Brent is above $90 after Iran widened tanker attacks, which helps exporters such as Nigeria but raises import bills elsewhere. The rand is near its weakest since September 2025 at about 17.74 per dollar, and the naira trades at about ₦1,399 officially and ₦1,530 on the parallel market. US 10-year yields back above 5% and rising European and Japanese rates push up refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
