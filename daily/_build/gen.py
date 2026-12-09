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

rows = [("S&P 500", "7,258.07", "+0.01%"), ("Dow 30", "50,735.17", "−0.01%"),
        ("Nasdaq Composite", "24,063.38", "+0.16%"), ("Russell 2000", "2,734.86", "+0.68%"),
        ("VIX (volatility)", "20.73", "−1.1 pts"), ("2-year Treasury yield (after 2:30 p.m. ET)", "4.79%", "−3 bp"),
        ("10-year Treasury yield (late afternoon)", "4.939%", "−6.9 bp"), ("30-year Treasury yield (before 2 p.m. ET)", "about 5.3%", "n/a"),
        ("US dollar index (late afternoon)", "104.66", "−0.06%"),
        ("Bitcoin (about 4:15 p.m. ET)", "$50,221", "+6.2% (24h)"),
        ("Ether (about 4:15 p.m. ET)", "$1,509.55", "+5.7% (24h)")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, 7:15 a.m. ET)", "Level not given", "−0.56%"),
                ("E-mini Nasdaq 100 (CME, 7:15 a.m. ET)", "Level not given", "−1.00%"),
                ("E-mini Dow (CBOT, 7:15 a.m. ET)", "Level not given", "−0.47%"),
                ("E-mini Russell 2000 (CME, 7:15 a.m. ET)", "Level not given", "−0.34%"),
                ("WTI crude oil (NYMEX, Jan 2027)", "$82.01", "−0.34%"),
                ("Brent crude oil (ICE, Feb 2027)", "$89.70", "−1.16%"),
                ("Natural gas (NYMEX, Jan 2027)", "$3.648", "+1.14%"),
                ("Gold (COMEX, Dec 2026)", "$3,776.10", "+0.13%"),
                ("Silver (COMEX, Dec 2026)", "$45.467", "+1.21%"),
                ("Copper (LME 3-month, 5:30 a.m. ET)", "$12,252.50/tonne", "+0.7%"),
                ("Corn (CBOT, Mar 2027)", "$4.55½", "+2¢"),
                ("Wheat (CBOT, Mar 2027)", "$5.65½", "−14¼¢"),
                ("Soybeans (CBOT, Jan 2027)", "$12.69½", "+5¢"),
                ("Cotton (ICE, Mar 2027)", "91.18¢/lb", "+1.64¢"),
                ("Live cattle (CME, Feb 2027)", "$219.80", "−5¢")]
futures_note = ("All figures are from Wednesday, December 9. "
                "WTI, Brent, natural gas, gold and silver are settlements as compiled by The Library's futures report (citing Rigzone/Bloomberg, Reuters and Dow Jones). "
                "Gold and silver settle at 1:30 p.m. ET, before the Fed decision; gold then rallied late in the day, with the January contract closing at $3,846.10 (Brownfield) and Vista Partners putting gold at $3,864.90 (+1.79%) at the stock-market close. "
                "Copper is a London Metal Exchange price from 10:30 GMT (Reuters), not a COMEX settlement. "
                "Corn, wheat and soybeans are DTN closes; cotton and live cattle are Brownfield closes. "
                "The four stock index futures are pre-market percentage moves at 12:15 GMT (SquawkNews); we could not source their closing levels or settlements. "
                "We could not source 10-year Treasury note futures, gasoline, heating oil, cocoa or coffee settlements. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Wednesday, December 9, 2026</span><span class="badge badge--closed">Today's edition: Wednesday close, Fed day</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Wednesday's close</h2></div>
<p class="notice">Figures are Wednesday, December 9 closes unless a time is given. Stock indexes and the VIX are Reuters closing figures (via MarketScreener); the Russell 2000 is from Vista Partners' closing summary. Vista put the VIX at 20.57; we used Reuters' 20.73. The 10-year yield and the dollar index are Reuters late-afternoon readings (via Kitco), published about 4:45 p.m. ET; Babypips had the 10-year at 4.96% and the dollar index at 104.61. The 2-year yield is a Reuters reading taken after Chair Warsh's press conference began, and we could not source a 30-year closing yield: Vista said it was near 5.3% before the decision. Bitcoin and ether are prices reported by The Motley Fool at about 4:15 p.m. ET; Vista had bitcoin at $50,280 (+6.07%). Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>The Fed raised rates and signalled more hikes, and stocks swung widely before ending almost exactly where they began. The S&amp;P 500 rose 0.01% to 7,258.07, the Nasdaq Composite 0.16% and the Dow slipped 0.01%. Small caps did best: the Russell 2000 gained 0.7% (Reuters, Vista Partners). The Dow fell as much as 0.9% after the Fed's projections came out, then recovered as Chair Warsh spoke.</li>
<li>Chip stocks rallied. Micron jumped 11.1% after a buyback restriction tied to its CHIPS Act funding expired and its board raised its repurchase authorization to more than $35 billion; the iShares Semiconductor ETF rose more than 3% and Nvidia 2.3% (Vista). Synopsys gained 8.9% on a strong 2027 forecast and Super Micro 6.9% (Reuters).</li>
<li>Crypto-linked stocks surged with bitcoin: Mara Holdings rose 16.6%, Coinbase and Strategy nearly 9% each, and Robinhood 7.2%. Chewy jumped about 27% after third-quarter sales rose 8.3% and it added $1.25 billion to its buyback.</li>
<li>Software lagged: Microsoft fell about 4%, Adobe 5.7%, Salesforce 4.7% and Fortinet 4.7%. Northern Trust fell 6.5% and Campbell's 4.3%. Lululemon fell about 6% after hours on a 9% revenue drop and lower guidance. Broadcom reports after the close; its results were not available when this edition was prepared.</li>
<li>Sectors: five of eleven S&amp;P 500 sectors fell. Materials led (+1.25%) and consumer discretionary lagged (−0.8%) (Reuters). Advancers beat decliners about 1.6 to 1 on the NYSE.</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin climbed back above $50,000: it was about $50,220 late Wednesday, up 6.2% over 24 hours, and ether rose 5.7% to about $1,510. Solana gained 3.8% to about $61.90 and XRP 3.0% to about $0.81 (The Motley Fool).</li>
<li>Two policy moves helped: the Labor Department introduced changes that could widen access to crypto in 401(k) retirement plans, and the SEC's proposal to ease crypto custody rules for brokerages is still in focus.</li>
<li>Worry about quantum attacks on bitcoin's encryption eased somewhat after a Google Quantum AI and KTH paper (Babypips). Vista noted the paper estimated 13 quantum computers could break a bitcoin key in about 21 seconds, but such machines do not exist yet.</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil slipped after US stockpiles rose more than expected. January WTI settled at $82.01 (−0.3%) and February Brent at $89.70 (−1.2%), Brent's lowest close in more than two weeks. The EIA said crude stocks rose 2.4 million barrels (1.3 million expected), gasoline 4.4 million and distillates 5.9 million, while US output hit a record 14.2 million barrels a day (The Library, citing Reuters and Bloomberg).</li>
<li>Stock index futures were lower before the open: at 12:15 GMT, E-mini S&amp;P 500 futures were down 0.56%, E-mini Nasdaq 100 1.00%, E-mini Dow 0.47% and E-mini Russell 2000 0.34% (SquawkNews). The cash market recovered those losses by the close.</li>
<li>Gold jumped late in the day: December futures settled up just 0.1% at $3,776.10 before the Fed, but gold ended near $3,865 (+1.8%) by the stock-market close (Vista), with Babypips noting a sharp rally in the final half-hour. December silver settled up 1.2% at $45.467 and January natural gas 1.1% higher at $3.648.</li>
<li>Agriculture: March wheat fell 14¼¢ to $5.65½, with Kansas City wheat at 10-month lows, while March corn rose 2¢ to $4.55½ and January soybeans 5¢ to $12.69½ (DTN). March cotton rose 1.64¢ to 91.18¢ a pound.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The Federal Reserve raised its benchmark rate by a quarter point to a range of 4.00% to 4.25%, its second hike this year, in a unanimous 12-0 vote. Officials' median projection puts the rate at 4.6% at the end of 2027, implying two more hikes, and eight of 18 officials see a third (Reuters via Kitco). The projected long-run neutral rate rose to 3.4% from 3.2% (Reuters).</li>
<li>Chair Kevin Warsh said inflation is too high but not deteriorating, and that fourth-quarter growth "appears to be quite strong." Markets steadied once his press conference began. PCE inflation was 3.8% in October.</li>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, fell 1.1 points to 20.73. The gap between 2-year and 10-year Treasury yields narrowed to its smallest in two years.</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe rose before the Fed: the STOXX 600 gained 0.43% to about 656, Germany's DAX 0.84% to 25,975, France's CAC 40 0.79% to 8,375 and the FTSE 100 0.24% to a record close of 10,978 (Longbridge). Melrose jumped nearly 22% on a buyout proposal from a consortium including Advent and Bain Capital; Volkswagen gained nearly 2% after announcing about 7,500 job cuts; aerospace and defence led while tobacco and consumer staples lagged (Yahoo Finance).</li>
<li>Asia fell on chip worries: Japan's Nikkei 225 lost 1.1% to 59,354.99, South Korea's Kospi 1.27% to 5,260.88, Hong Kong's Hang Seng 0.49% to 22,443.29, the Shanghai Composite 0.12% to 3,635.07 and Australia's ASX 200 0.49% to 9,091.00. India rose: the Sensex gained 0.12% to 84,512.45 and the Nifty 50 0.11% to 25,963.35 (Finexus). Samsung Electronics and SK Hynix fell about 2.5% on reports of US probes into chip diversions to China. China's November consumer prices rose 0.6% from a year earlier.</li>
<li>Central banks: the Bank of Canada raised its rate a quarter point to 2.75% but dropped a line about possibly needing higher rates, and the Reserve Bank of New Zealand raised its cash rate to 3.00% and signalled more hikes (Babypips). The ECB is expected to hike next week, and money markets put about an 80% chance on a Bank of England hike in December (Trading Economics).</li>
<li>Africa: the Central Bank of Kenya held its rate at 8.75% for a fifth straight meeting, even with November inflation at 7.6%, just above its target range, saying the rise reflects temporary supply factors. Its next meeting is in February.</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar jumped on the Fed's projections, then gave the gain back during Warsh's press conference. Late in the afternoon the dollar index was down 0.06% at 104.66, the euro up 0.16% at $1.0882 and the dollar up 0.24% at 161.13 yen (Reuters via Kitco). The pound rose 0.3% to about $1.306 (Babypips). The New Zealand dollar was the strongest major currency after the RBNZ hike and the Canadian dollar the weakest.</li>
<li>South Africa's rand eased 0.2% to 17.45 per dollar early Wednesday before the Fed (Reuters via CNBC Africa). October retail sales rose 2.1% from a year earlier, down from a revised 2.5% in September.</li>
<li>Nigeria's naira weakened by ₦2.32 on Tuesday, closing at ₦1,390 per dollar on the official NFEM window; street dealers quoted ₦1,485 to ₦1,495 (Tribune). Kenya's shilling was about 130.20 per dollar, 0.23% weaker since October (NCBA via Rio Times). See the African currencies tab on the live board for the cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields fell after the decision, led by longer maturities. The 10-year yield fell 6.9 basis points to 4.939% late in the afternoon and the 2-year was down 3 bp at 4.79% after Warsh began speaking (Reuters via Kitco). We could not source a 30-year closing yield; Vista said it was near 5.3% before the decision. A 30-year bond auction is Thursday.</li>
<li>Elsewhere, Germany's 10-year Bund yield fell to about 3.17%, its lowest since mid-August; the UK 10-year gilt yield was about 5.13% and Japan's 10-year about 2.65% (Trading Economics). South Africa's 2035 bond yield fell 1 basis point to 8.62% in early trade.</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>Spot bitcoin funds rallied with bitcoin: the iShares Bitcoin Trust (IBIT) rose 5.7% and Fidelity's FBTC 5.6%, and the iShares Ethereum Trust 4.9% (The Motley Fool). The latest daily flow total we could verify is Monday's $213.9 million net inflow into US spot bitcoin ETFs, led by $340.4 million into FBTC, while IBIT lost $119.6 million (TFTC).</li>
<li>The iShares Semiconductor ETF (SOXX) rose more than 3%, while regional bank ETFs hit session lows after the Fed's projections (Vista).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Thursday, Dec. 10: US November CPI at 8:30 a.m. ET (expected 3.7% year on year); a 30-year Treasury auction at 1 p.m. ET; weekly natural gas storage (a 30 Bcf withdrawal expected); Swiss National Bank decision; South Africa mining and manufacturing output. Broadcom's results, due after Wednesday's close, will set the tone for chip stocks.</li>
<li>Friday, Dec. 11: UK October GDP and the US government funding deadline. Fidelity Bank Ghana's IPO closes.</li>
<li>Next week: Nigeria's and South Africa's November inflation on December 15; the ECB and Bank of England on December 17, the same day Micron reports; the Bank of Japan on December 18.</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://www.marketscreener.com/news/s-p-500-finishes-about-flat-after-fed-raises-rates-flags-more-hikes-ce7850dbda81f025">MarketScreener (Reuters), S&amp;P 500 finishes near flat after Fed raises rates, flags more hikes, Dec. 9, 2026</a></li>
<li><a href="https://vistapglobal.com/sp-500-dow-and-nasdaq-close-little-changed-as-the-fed-signals-more-hikes-bitcoin-gold-micron-and-chewy-in-focus-december-9-2026-ant-avgo-chwy-coin-eprx-jpm-modd-mu-nvda-ser-s/">Vista Partners, Daily market summary, Dec. 9, 2026</a></li>
<li><a href="http://www.kitco.com/news/off-the-wire/2026-12-09/us-stocks-and-yields-fall-fed-hikes-signals-more-rate-increases">Reuters via Kitco, US stocks and yields fall; Fed hikes, signals more rate increases, Dec. 9, 2026</a></li>
<li><a href="https://www.kitco.com/news/off-the-wire/2026-12-09/fed-unanimously-raises-rates-treasury-yields-pull-back">Reuters via Kitco, Fed unanimously raises rates; Treasury yields pull back, Dec. 9, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/live/stock-market-today-wednesday-december-9-dow-sp-500-nasdaq-091741216.html">Yahoo Finance, Stock market today live blog, Dec. 9, 2026</a></li>
<li><a href="https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-09">Babypips, Financial and forex market recap, Dec. 9, 2026</a></li>
<li><a href="https://thelibraryestate.com/futures-options-market-report-oil-settles-lower-as-u-s-stock-builds-beat-forecasts-on-fed-hike-day-dec-9-2026/">The Library, Futures and options market report (citing Rigzone/Bloomberg, Reuters, Dow Jones, DTN, Brownfield), Dec. 9, 2026</a></li>
<li><a href="https://squawknews.com/brief/livecast/2026-12-09">SquawkNews, Market LiveCast Brief, Dec. 9, 2026</a></li>
<li><a href="https://longbridge.com/en/news/308236475">Longbridge, European stocks close 0.43% higher as UK hits all-time high, Dec. 9, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/european-markets-close-higher-ahead-190336624.html">Yahoo Finance, European markets close higher ahead of Fed rate decision, Dec. 9, 2026</a></li>
<li><a href="https://api.finexus.net/api/news/earnings/135354/html">Finexus, Tech sell-off and Fed jitters sink North Asian markets, Dec. 9, 2026</a></li>
<li><a href="https://www.wsls.com/business/2026/12/09/asian-stocks-fall-despite-a-rebound-in-technology-shares-on-wall-street/">AP via WSLS, Asian stocks mostly fall, Dec. 9, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 9, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 9, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 9, 2026</a></li>
<li><a href="https://www.cnbcafrica.com/2026/south-african-rand-under-pressure-ahead-of-fed-local-retail-sales-data-in-focus">CNBC Africa (Reuters), South African rand under pressure ahead of Fed, Dec. 9, 2026</a></li>
<li><a href="https://www.cnbcafrica.com/2026/south-african-retail-sales-rise-2-1-year-on-year-in-october">CNBC Africa (Reuters), South African retail sales rise 2.1% in October, Dec. 9, 2026</a></li>
<li><a href="https://tribuneonlineng.com/naira-loses-n2-32-against-dollar-at-official-fx-market/">Tribune Online, Naira loses ₦2.32 against dollar at official FX market, Dec. 2026</a></li>
<li><a href="https://www.riotimesonline.com/kenya-central-bank-holds-rate-8-75-december-2026">Rio Times, Kenya holds rate at 8.75% as inflation rises, Dec. 9, 2026</a></li>
<li><a href="https://www.riotimesonline.com/africa-intelligence-brief-wednesday-december-9-2026/">Rio Times, Africa Intelligence Brief, Dec. 9, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/09/1-crypto-market-today-dec-9-bitcoin-climbs-past-usd50-000-as-fed-raises-rates-and-wall-street-gets-a-major-crypto-policy-boost/">The Motley Fool, Crypto Market Today, Dec. 9, 2026</a></li>
<li><a href="https://www.tftc.io/bitcoin-etf-flows/december-2026">TFTC, Bitcoin ETF flows, December 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/week-in-focus-december-7-11th-2026---highlights-include-fomc-us-cpi-rba-rbnz-snb-boc-and-uk-gdp">Newsquawk, Week in Focus, Dec. 7 to 11, 2026</a></li>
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
 ("Dec 9, 2026", "Kenya", "Kenya's central bank holds at 8.75% even as inflation tops its range",
  "The Central Bank of Kenya kept its benchmark rate at 8.75% for a fifth straight meeting on December 9, though November inflation rose to 7.6%, just above the top of its 2.5% to 7.5% target range. It blamed temporary supply factors such as milk, maize and transport costs, and expects inflation to fall back with better weather, lower oil prices and a cut in VAT on fuel. It forecasts growth of 5.0% in 2026 and 5.3% in 2027. Private-sector credit grew 10.6% in the year to November, bad loans fell to 13.8% of the total, and reserves stood at $13.6 billion, about 5.3 months of imports. Cytonn had expected a hike to defend the shilling.",
  "Why it matters: steady rates keep credit flowing to Kenyan firms, but falling reserves and above-target inflation leave the door open to a hike in February.",
  "Rio Times", "https://www.riotimesonline.com/kenya-central-bank-holds-rate-8-75-december-2026"),
 ("Dec 9, 2026", "Ghana and Uganda", "IFC puts up to $14 million into JUMO's mobile-loan securitisations",
  "The IFC will provide up to $14 million to asset-backed programmes run by the fintech JUMO: up to $10 million in Ghana, split between senior and mezzanine loans, and a $4 million mezzanine facility in Uganda alongside an existing Standard Bank structure. The money funds mobile-money loans, mainly to small businesses, for an initial 12 months, extendable to three years. JUMO says it has 36 million customers and has made more than 280 million loans.",
  "Why it matters: packaging small digital loans into securities could open Africa's more than $700 billion of pension and insurance money to small-business lending.",
  "Launch Base Africa", "https://launchbaseafrica.com/2026/12/09/ifc-backs-14m-jumo-deal-as-african-fintech-securitisation-gains-ground/"),
 ("Dec 9, 2026", "Ghana", "Fidelity Bank Ghana extends its IPO to December 11",
  "Fidelity Bank Ghana has extended its initial public offering by two working days, to 4 p.m. on Friday, December 11, with the approval of the Securities and Exchange Commission, after disruptions to banking apps and digital payments in Ghana. The Bank of Ghana reported cyberattacks on financial firms on November 29. Shares are now due to be allotted on December 14 to 15 and to list on the Ghana Stock Exchange on December 21. The report did not give the offer size or price.",
  "Why it matters: a sizeable bank listing would add depth to the Ghana Stock Exchange, where new listings are rare.",
  "Citi Newsroom", "https://www.citinewsroom.com/2026/12/fidelity-bank-ghana-extends-ipo-offer-period-to-december-11/"),
 ("Dec 9, 2026", "South Africa", "South African retail sales growth slows to 2.1%",
  "Retail sales rose 2.1% in October from a year earlier, down from a revised 2.5% in September, and slipped 0.1% from the month before after seasonal adjustment (Statistics South Africa, via Reuters). The rand eased about 0.2% to 17.45 per dollar early Wednesday as investors waited for the Fed.",
  "Watch: slowing spending gives the South African Reserve Bank less reason to tighten, though November inflation data on December 15 will matter more.",
  "CNBC Africa (Reuters)", "https://www.cnbcafrica.com/2026/south-african-retail-sales-rise-2-1-year-on-year-in-october"),
 ("Dec 9, 2026", "Pan-African", "African Development Bank and US DFC agree to co-invest in big projects",
  "The African Development Bank Group and the US International Development Finance Corporation signed a two-year, non-binding partnership at the US–Africa Business Summit in Mauritius to pool project preparation, guarantees, risk-sharing and loan syndication. It targets energy, transport, critical minerals, agriculture, health and industry, and could support Mission 300, the drive to connect 300 million Africans to electricity by 2030. Any financing still needs each lender's approval; progress will be reviewed at the 2027 summit in Abidjan.",
  "Why it matters: pairing a US lender with Africa's main development bank could bring more private money into large projects, but no amounts were committed.",
  "African Development Bank", "https://www.afdb.org/en/news-and-events/press-releases/african-development-bank-group-us-dfc-open-new-99287"),
 ("Dec 8, 2026", "Kenya and Nigeria", "Dangote Refinery receipts are formally launched on the Nairobi exchange",
  "Global depositary receipts in Dangote Petroleum Refinery, each representing one share, were introduced at the Nairobi Securities Exchange with an opening-bell ceremony on Tuesday, after trading began on December 1. They were offered at KSh53.50 and traded at a volume-weighted KSh68 on the first day, 27% above the offer. The Kenyan allocation of 728.9 million receipts was worth about KSh8.44 billion ($65 million). In Lagos, the shares had most recently closed at ₦629, about 20% above the ₦525 offer price.",
  "Why it matters: it is a rare cross-listing of a big Nigerian company in East Africa, giving Kenyan investors a direct stake in West Africa's largest refinery.",
  "Rio Times", "https://www.riotimesonline.com/dangote-refinery-kenya-gdr-listing-nairobi/"),
 ("Dec 8, 2026", "Nigeria", "Bank of Industry opens a $200 million dollar bond",
  "Nigeria's Bank of Industry is selling a five-year, $200 million bond through BOI Financing SPV Plc under a $1 billion programme, at an indicative coupon of 7.50% to 7.65% paid every six months. Only interest is paid for the first two years. Africa Finance Corporation and the IFC (up to $25 million) are anchor investors; pension funds can subscribe, and the minimum is $10,000. The offer closes on December 9.",
  "Why it matters: a state lender raising dollars at under 8% is another sign that Nigerian borrowing costs are easing, ahead of a planned sovereign Eurobond.",
  "AFREEQUE", "https://afreeque.com/en/news/nigeria-s-bank-of-industry-issues-200-million-in-bonds"),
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
<div class="dateline"><span class="meta">Updated Wednesday, December 9, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Kenya held its rate at 8.75% with inflation just above its ceiling, and Nigeria's Bank of Industry closed a dollar bond offer at an indicative 7.5% to 7.65%. After the Fed's hike and its signal of two more in 2027, African borrowers face higher dollar funding costs for longer.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Fidelity Bank Ghana's IPO closes on Friday ahead of a December 21 listing, and Dangote Refinery's receipts now trade in Nairobi as well as Lagos. IFC's backing for JUMO shows securitisation slowly spreading beyond South Africa and Egypt.</p></div>
<div class="block"><h3>Development finance</h3><p>The new African Development Bank and US DFC partnership aims to share risk on large energy, transport and minerals projects. It is a framework so far, so the test is which projects it actually funds.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Cyberattacks on Ghana's financial firms, slowing South African consumer spending, above-target inflation in Kenya and a Fed that expects to keep raising rates are reminders to check operational, currency and interest-rate risk before investing.</p></div>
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
