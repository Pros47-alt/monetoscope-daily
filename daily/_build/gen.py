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

rows = [("S&amp;P 500", "6,974.08", "+1.17%"), ("Dow 30", "47,916.42", "+0.43%"),
        ("Nasdaq Composite", "23,448.50", "+1.48%"), ("Russell 2000", "2,606.77", "+0.82%"),
        ("VIX (volatility, 4:45 p.m. ET)", "23.70", "−1.70 pts"), ("2-year Treasury yield (Newsquawk, settlement)", "4.717%", "+3.8 bp"),
        ("10-year Treasury yield (Newsquawk, settlement)", "4.895%", "+5.6 bp"), ("30-year Treasury yield (Newsquawk, settlement)", "5.300%", "+5.7 bp"),
        ("US dollar index (approx. 4 p.m. ET)", "106.59", "+0.73%"),
        ("Bitcoin (approx. 4 p.m. ET)", "$43,697", "−2.63%"),
        ("Ether (1 p.m. ET)", "$1,313.77", "−6.1%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, premarket quote)", "6,998.00", "+38.25 (+0.55%)"),
                ("E-mini Nasdaq 100 (CME, premarket quote)", "26,373.25", "+357.00 (+1.37%)"),
                ("E-mini Dow (CBOT, premarket quote)", "48,098", "−45 (−0.09%)"),
                ("E-mini Russell 2000 (CME, premarket quote)", "2,615.80", "+8.70 (+0.33%)"),
                ("10-year Treasury note (CBOT, Mar 2027, settlement)", "106-23+", "−11 ticks"),
                ("WTI crude oil (NYMEX, Jan 2027, settlement)", "$78.34", "+$2.26 (+2.97%)"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$86.18", "+$3.01 (+3.62%)"),
                ("Gold (COMEX, settlement)", "$3,617.80", "−2.65%"),
                ("Silver (spot, 11:47 a.m. ET)", "$41.59", "−2.9%"),
                ("Copper (latest quote)", "$5.28/lb", "+0.6%")]
futures_note = ("Figures are for Wednesday, December 16. The four E-mini stock index contracts are premarket quotes shown on Yahoo Finance shortly before the 9:30 a.m. ET open, not settlements; CNBC quotes at 4:01 a.m. ET had S&amp;P 500 futures at 7,009.25 (+0.71%), Nasdaq 100 futures at 26,307.75 (+1.12%) and Dow futures at 48,304 (+0.33%) (StockInvest.us). "
                "The 10-year T-note (H7), WTI (F7) and Brent (G7) are settlements (Newsquawk; Reuters via AOL matches for oil and gives the percentage changes). "
                "Gold is GoldSeek's COMEX settlement, which does not give the contract month; Kitco had US gold futures at $3,639.90 (−2.6%) and spot gold at $3,620.99 at 11:47 a.m. ET. "
                "Silver is Kitco's spot price at 11:47 a.m. ET, as we could not source a futures settlement; Trading Economics showed $42.54 (−0.54%). Copper is Trading Economics' latest quote, with no time or exchange given; LME three-month copper was back above $11,700 a tonne in the European session (Newsquawk). "
                "We could not source natural gas or agricultural futures for Wednesday, or closing levels for the E-mini contracts. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Wednesday, December 16, 2026</span><span class="badge badge--closed">Today's edition: Wednesday close, chipmakers lead a rebound as the Nasdaq gains 1.5% and the Dow snaps a five-day slide; oil jumps 3% on tanker attacks</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Wednesday's close</h2></div>
<p class="notice">Figures are Wednesday, December 16 closes unless a time is given. Stock index closes are from AP; CEO Economy and Vista Partners match (Vista had the Russell 2000 at 2,606.95), while Newsquawk's earlier snapshot had the S&amp;P 500 up 1.08%. Sources differ on the VIX: we use TheStreet's 4:45 p.m. ET figure of 23.70 (−6.69%), and show the change in points against Tuesday's 25.40 close; CEO Economy had 23.77 and Vista Partners 23.48. Treasury yields are Newsquawk's settlement readings, compared with Tuesday; CEO Economy's rounded figures match. The dollar index and bitcoin are approximate 4 p.m. ET levels from BabyPips. Ether is Bloomberg's 1 p.m. ET price (via Swissinfo), when bitcoin was $42,649.13 (−5.6%). Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Chipmakers led a rebound after two losing sessions. The S&amp;P 500 rose 1.17% (80.62 points) to 6,974.08, the Nasdaq Composite 1.48% to 23,448.50 and the Russell 2000 0.82% to 2,606.77, while the Dow added 202.91 points (0.43%) to 47,916.42, ending a five-day losing streak (AP, CEO Economy). For 2026 the S&amp;P 500 is up 1.9% and the Nasdaq 0.9%, while the Dow is still down 0.3% (AP). The S&amp;P 500 remains 10.8% below its October 6 record close (CEO Economy).</li>
<li>The Philadelphia semiconductor index jumped 5.99% (CEO Economy) on reports that Presidents Trump and Xi agreed to cooperate on chips and that the US is open to expanding chip exports to China (Bloomberg via Swissinfo, The Motley Fool). AMD rose 9.30% and Micron 7.87% to $801.79, helped by an $8.5 billion memory partnership with Apple; Micron reports on Thursday (The Motley Fool). CoreWeave gained 14.35%, Sandisk 11.87% and Western Digital 11.06% (CEO Economy). Bloomberg reported Anthropic is in talks to buy about $17 billion of Nvidia chips (Vista Partners, Newsquawk).</li>
<li>Jabil jumped 21.0% after beating earnings forecasts and raising its outlook (Newsquawk), and Worthington Enterprises 19.61% on a quarterly beat (The Motley Fool). Stellantis fell 9.60% on reports that it is delaying some supplier payments into 2027 (The Motley Fool). Salesforce lost 2.69% after a KeyBanc downgrade and Disney 2.68% (CEO Economy, Newsquawk). AppLovin made a $27.50-a-share offer for Criteo, and First Majestic agreed to buy Endeavour Silver for about $2.6 billion (Newsquawk, Vista Partners).</li>
<li>Data were mixed. November retail sales were flat, as expected, but the control group rose 0.7% against 0.4% expected. Industrial production fell 0.1%, and S&amp;P Global's December flash PMIs slowed to 52.2 for manufacturing and 51.7 for services, both well below forecasts (Newsquawk). The NAHB homebuilder index fell 1 point to 24 (TheStreet), a 15-year low (The Motley Fool).</li>
<li>Sectors: technology (+2.53%) and communication services (+1.43%) led, followed by financials (+0.67%) and industrials (+0.62%). Consumer staples (−0.30%) and consumer discretionary (−0.27%) were the only decliners, and materials were flat (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin fell for a fourth straight day, briefly dipping below $43,000 and ending the US session around $43,697 (−2.63%) (BabyPips). Bloomberg had it at $42,649.13 (−5.6%) and ether at $1,313.77 (−6.1%) at 1 p.m. ET (Swissinfo).</li>
<li>The crypto Fear &amp; Greed Index read 6 on Wednesday morning, one point above its record low of 5 (The Company Chronicle). Strategy holds 853,500 bitcoin at an average cost of about $75,400, well above the current price (The Company Chronicle). Bitcoin treasury stocks fell as the price slipped below $44,000 (TheStreet).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil jumped, with Brent posting its biggest one-day gain since November 5: Brent settled $3.01 (3.62%) higher at $86.18 and WTI $2.26 (2.97%) higher at $78.34. US crude stocks fell 2.1 million barrels against an expected rise of 860,000, and Iran's Revolutionary Guards said four tankers were on fire in the Strait of Hormuz, which Reuters could not verify; tankers were also hit near Iraq's Basra port. A forecast supply surplus capped gains (Reuters via AOL).</li>
<li>Gold fell to a two-week low as the dollar neared a 21-month high and Treasury yields rose: COMEX gold settled 2.65% lower at $3,617.80 (GoldSeek), and spot silver was down 2.9% at $41.59 late in the morning (Kitco). CME FedWatch showed an 83% chance of a January Fed hike (Kitco). Copper edged up 0.6% to $5.28 a pound (Trading Economics).</li>
<li>Stock index futures pointed higher before the open, with E-mini S&amp;P 500 futures up 0.55% and Nasdaq 100 futures up 1.37% (Yahoo Finance). The 10-year T-note future (March) settled 11 ticks lower at 106-23+ (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, fell 6.69% to 23.70 as stocks rebounded (TheStreet).</li>
<li>Fed Governor Michelle Bowman said financial conditions have tightened significantly but inflation remains too high, and Goldman Sachs moved its call for a quarter-point hike to January from March (Newsquawk). Futures price about 20 basis points of tightening in January and about 37 by March (Newsquawk). The Atlanta Fed's GDPNow estimate for fourth-quarter growth rose to 1.7% (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe fell for a fifth day after weak flash PMIs: the STOXX 600 lost 0.9% to 629.03, a three-week low, with luxury (−3.1%), defence (−2.7%) and autos (−2.2%) the weakest sectors (Reuters via AOL). Germany's DAX fell 1.37% to 24,797 and France's CAC 40 1.24% (Newsquawk), and the FTSE 100 lost 1.02% to 10,496.61 as HSBC fell 2.2% (ad-hoc-news). Stellantis fell more than 9%, while STMicroelectronics rose 6.2% on an Amazon chip deal (Reuters via AOL). The eurozone composite PMI slowed to 51.3, the weakest in six months (Newsquawk).</li>
<li>Asia was mostly lower: Japan's Nikkei 225 slipped 0.28% to 58,033.11, Hong Kong's Hang Seng 0.77% to 21,956.81 and the Shanghai Composite 0.15% to 3,622.14 (Armenpress), while South Korea's Kospi rose 0.6% (Squawk News). Australia's S&amp;P/ASX 200 was down 1.7% at 8,689.90 in early trading (AP). India's Sensex fell about 820 points, nearly 1%, and the Nifty 50 closed below 25,700, led by state-run banks and IT stocks (IndustryWired).</li>
<li>Central banks: UK inflation held at 3.6% in November, below the 3.7% expected, trimming bets on a Bank of England hike on Thursday to about 75% to 79% (Trading Economics, ad-hoc-news). The ECB is expected to raise its deposit rate to 2.75% from 2.50% on Thursday, and the Bank of Japan is expected to hike on Friday (BabyPips). Sweden's Riksbank held at 2.00% (BabyPips).</li>
<li>Africa: the Central Bank of Kenya held its rate at 8.75% on December 9 even as inflation rose to 7.6%, above its target range (The Rio Times). Markets have trimmed bets on a January SARB hike after South Africa's inflation rose to 5.4% (Trading Economics). Afreximbank launched a $10 billion fuel financing facility that lets countries pay for fuel in local currencies (Nairametrics). Nigeria's All-Share index rose 0.21% to 226,590.08 (Nairametrics).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar rallied to a 21-month high, with the dollar index around 106.59 (+0.73%) late in the US session after touching 106.65 (BabyPips, Newsquawk). The euro fell 0.89% to $1.0668, near its lowest since March 2025, the pound 0.67% to $1.2758 after a 20-month low of $1.2728, and the dollar rose 0.27% to 162.20 yen as Japanese ministers warned against yen weakness (BabyPips, Newsquawk).</li>
<li>South Africa's rand weakened 0.46% to 17.70 per dollar after touching 17.73, its weakest since September 2025 (Trading Economics). Nigeria's naira was ₦1,398.68 per dollar on the official window on Tuesday, with parallel-market dealers quoting about ₦1,510 to ₦1,530 on Wednesday morning (Nigerian Bulletin). Kenya's shilling was about 130.20 per dollar at the central bank's December 9 meeting (The Rio Times). See the African currencies tab on the live board for the cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields rose across the curve: the 2-year yield rose 3.8 basis points to 4.717%, the 10-year 5.6 basis points to 4.895% and the 30-year 5.7 basis points to 5.300% (Newsquawk).</li>
<li>Europe went the other way. Germany's 10-year Bund yield slipped to about 3.11%, briefly below 3.1% and near a five-month low, after the weak PMIs (Trading Economics). The UK 10-year gilt yield was about 4.97% after dipping to 4.95%, its lowest since mid-August, on the softer inflation data (Trading Economics). Japan's 10-year yield was about 2.57% ahead of Friday's expected BoJ hike (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>US spot bitcoin ETFs lost about $250.8 million on December 15, led by BlackRock's IBIT (−$140.7 million) and Fidelity's FBTC (−$111.4 million), for $777.8 million of outflows over four sessions; spot ether ETFs took in about $14 million, all into BlackRock's ETHA (The Crypto Basic, citing Farside Investors).</li>
<li>At 1 p.m. ET the SPDR S&amp;P 500 ETF (SPY) traded around $694.31 and the Invesco QQQ around $635.09 (TheStreet).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Thursday, December 17: the Bank of England at 12:00 GMT (7:00 a.m. ET) and the ECB at 13:15 GMT (8:15 a.m. ET), with Christine Lagarde's press conference 30 minutes later (BabyPips); also Norges Bank and Banxico (Newsquawk). US weekly jobless claims (195,000 expected), the Philadelphia Fed index, housing starts and building permits are due at 8:30 a.m. ET (BabyPips). Micron and Nike report earnings (Newsquawk); options imply an 8.2% move in Micron (The Motley Fool). Japan's November CPI follows late Thursday (BabyPips).</li>
<li>Friday, December 18: the Bank of Japan, the final University of Michigan consumer sentiment reading, earnings from Darden and Carnival, and monthly options expiration (The Vanderbilt Report).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-212030028.html">AP via Yahoo Finance, How major US stock indexes fared Wednesday 12/16/2026</a></li>
<li><a href="https://ceoeconomy.com/article/nyse-market-close-2026-12-16">CEO Economy, S&amp;P 500 climbs 1.17% as chipmakers lead broad Wall Street rally, Dec. 16, 2026</a></li>
<li><a href="https://vistapglobal.com/stocks-rebound-as-chips-roar-back-sp-500-gains-1-17-on-december-16-2026-aapl-4ag-amd-amzn-ant-dis-eprx-googl-hl-jbl-modd-mu-nvda-panw-pltr-ser-spcx-tsla/">Vista Partners, Stocks rebound as chips roar back, Dec. 16, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/us-market-wrap-tech-rebounds-ahead-of-micron-earnings">Newsquawk, US market wrap: tech rebounds ahead of Micron earnings, Dec. 16, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/16/stock-market-today-dec-16-stocks-rebound-as-chipmakers-rally-on-us-china-trade-hopes/">The Motley Fool, Stock market today, Dec. 16: stocks rebound as chipmakers rally on US-China trade hopes</a></li>
<li><a href="https://pro.thestreet.com/dougs-daily-diary/2026-12-16">TheStreet Pro, Doug&#39;s Daily Diary, Dec. 16, 2026</a></li>
<li><a href="https://www.swissinfo.ch/eng/us-stocks-rise-on-tech-gains-as-treasuries-decline:-markets-wrap/92549032">Bloomberg via Swissinfo, US stocks rise on tech gains as Treasuries decline, Dec. 16, 2026</a></li>
<li><a href="https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-16">BabyPips, Financial and forex market recap, Dec. 16, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/live/stock-market-today-wednesday-december-16-dow-sp-500-nasdaq-093640971.html">Yahoo Finance, Stock market today live, Dec. 16, 2026 (premarket futures quotes)</a></li>
<li><a href="https://stockinvest.us/digest/digest-us-premarket-2026-12-16">StockInvest.us, US premarket digest, Dec. 16, 2026</a></li>
<li><a href="https://www.aol.com/articles/oil-prices-edge-higher-us-015956000.html">Reuters via AOL, Oil settles 3% higher on surprise US crude draw, Middle East tanker attacks, Dec. 16, 2026</a></li>
<li><a href="https://goldseek.com/article/comex-gold-settles-265-lower-361780">GoldSeek, Comex gold settles 2.65% lower at $3,617.80, Dec. 16, 2026</a></li>
<li><a href="https://www.kitco.com/news/off-the-wire/2026-12-16/gold-dips-two-week-low-dollar-yields-rise-fed-hike-concerns-loom">Kitco (Reuters), Gold dips to two-week low as dollar, yields rise, Dec. 16, 2026</a></li>
<li><a href="https://tradingeconomics.com/commodity/gold">Trading Economics, Gold, silver and copper prices, Dec. 16, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/crypto-prices-today-december-16-2026">The Company Chronicle, Crypto prices today, Dec. 16, 2026</a></li>
<li><a href="https://thecryptobasic.com/2026/12/16/bitcoin-etfs-lose-777-8-million-in-four-trading-days-as-ethereum-etfs-return-to-positive-inflows/">The Crypto Basic, Bitcoin ETFs lose $777.8 million in four trading days, Dec. 16, 2026</a></li>
<li><a href="https://www.aol.com/articles/european-shares-three-week-low-101858000.html">Reuters via AOL, European shares slide as soft euro zone PMI data adds to growth fears, Dec. 16, 2026</a></li>
<li><a href="https://stocknow.ai/en/breaking-news/jd79hn7vtto8dixr2i8cpph3/newsquawk-european-market-wrap-16th-december-2026">Newsquawk via StockNow, European market wrap, Dec. 16, 2026</a></li>
<li><a href="https://www.ad-hoc-news.de/boerse/news/marktberichte/ftse-100-closes-1-02-prozent-lower-as-banks-and-industry-weigh/70679418">ad-hoc-news, FTSE 100 closes 1.02% lower as banks and industry weigh, Dec. 16, 2026</a></li>
<li><a href="https://armenpress.am/en/article/1268506">Armenpress, Asian stocks, Dec. 16, 2026</a></li>
<li><a href="https://squawknews.com/news/1069527-asian-markets-close-nikkei-0-3-hang-seng-0-8-shanghai-0-2-kospi-0-6">Squawk News, Asian markets close, Dec. 16, 2026</a></li>
<li><a href="https://www.wsls.com/business/2026/12/16/asian-stocks-are-mixed-after-losses-in-major-technology-stocks-deepen-on-wall-st/">AP via WSLS, Asian stocks are mixed after losses in major technology stocks deepen on Wall St, Dec. 16, 2026</a></li>
<li><a href="https://industrywired.com/stocks/closing-bell-sensex-crashes-820-points-nifty-below-25700-as-psu-banks-tumble-12915121">IndustryWired, Closing bell: Sensex falls 820 points, Nifty below 25,700, Dec. 16, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 16, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 16, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 16, 2026</a></li>
<li><a href="https://tradingeconomics.com/south-africa/currency">Trading Economics, South African rand, Dec. 16, 2026</a></li>
<li><a href="https://nigerianbulletin.com/ams/dollar-to-naira-rate-today-16-december-2026-black-market-%E2%82%A61-530-cbn-%E2%82%A61-398-68.34444/">Nigerian Bulletin, Dollar to naira rate today, Dec. 16, 2026</a></li>
<li><a href="https://www.riotimesonline.com/kenya-central-bank-holds-rate-8-75-december-2026">The Rio Times, Kenya holds rate at 8.75% as inflation rises, Dec. 9, 2026</a></li>
<li><a href="https://nairametrics.com/2026/12/16/dangote-refinery-to-supply-fuel-under-afreximbanks-10-billion-african-financing-deal/">Nairametrics, Dangote Refinery to supply fuel under Afreximbank&#39;s $10 billion financing deal, Dec. 16, 2026</a></li>
<li><a href="https://nairametrics.com/2026/12/16/nigerian-stocks-gain-n462-billion-as-industrial-and-insurance-stocks-spearhead-rally/">Nairametrics, Nigerian stocks gain ₦462 billion, Dec. 16, 2026</a></li>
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
 ('Dec 16, 2026', 'Pan-Africa', 'Afreximbank backs a $10 billion fuel facility that lets countries pay in local currency', "Afreximbank said on December 16 that it is leading a $10 billion African fuel financing facility, backed by its Gulf Crisis Response Programme. Participating countries would pay for fuel entirely in their own currencies during the first year, cutting their immediate foreign-exchange needs for fuel imports by up to 75%. Dangote Refinery is expected to supply the first volumes, Afreximbank's trading arm ATMIN will handle cross-border supply and logistics, and Vista Bank France is a financing partner. Fuel imports cost the 24 reporting African economies nearly $127.5 billion a year, up to 41% of total imports in some countries. The bank did not name the participating countries.", "Why it matters: fuel imports drain dollar reserves and weaken currencies across the continent; paying in local currency could ease that pressure and give African refiners such as Dangote a larger regional market.", 'Nairametrics', 'https://nairametrics.com/2026/12/16/dangote-refinery-to-supply-fuel-under-afreximbanks-10-billion-african-financing-deal/'),
 ('Dec 15, 2026', 'South Africa', "South Africa's inflation rises to 5.4% in November", "Consumer inflation rose to 5.4% a year in November from 5.2% in October, in line with economists' forecasts, as transport inflation climbed to 15.6% from 15.2%. South Africa imports most of its fuel, so pump prices have tracked global oil swings since the Iran conflict began in late February; fuel prices fell during November but were still above a year earlier. Core inflation rose to 4.3% from 4.2%. The Reserve Bank, which targets 3%, held its rate last month in a split decision after two hikes this year. Economists expect a 25-basis-point hike in January, though Capital Economics expects no further increases. The rand traded around 17.57 per dollar. December inflation is due on January 21.", "Why it matters: inflation is still well above the Reserve Bank's 3% target, so a January hike remains possible; that would raise borrowing costs for households and companies but support the rand and bond investors' real returns.", 'IUX24 (StockNow, IOL)', 'https://www.iux24.com/news/south-africa-inflation-accelerates-to-5-4-percent-in-november-as-transport-costs-rise-20261215/'),
 ('Dec 15, 2026', 'Nigeria and Mauritius', 'Dangote turns to Mauritius to help fund a $68 billion expansion', "Aliko Dangote met Mauritius's financial services minister, Jyoti Jeetun, on December 12, and they agreed to set up a joint working group to identify projects that could be financed or structured through Mauritius. The Dangote Group's plan, unveiled in Lagos on December 8, calls for at least $68 billion of investment across Africa by 2030, including 700,000-barrel-a-day refineries in Lamu, Kenya, and in Egypt, doubling the Lagos refinery to 1.4 million barrels a day, $15 billion for a new mining business and 10 gigawatts of power. The group plans to fund more than half from its own cash. Dangote also showed interest in ship refuelling in Mauritian waters. The refinery's shares closed at ₦529 on Monday, just above the ₦525 IPO price.", "Why it matters: a plan of this size will need large amounts of debt and equity from outside Nigeria, and Mauritius is pitching its financial centre as the platform to raise and structure it.", 'Billionaires.Africa', 'https://www.billionaires.africa/2026/12/15/africas-richest-man-looks-to-mauritius-to-help-fund-68-billion-expansion/'),
 ('Dec 14, 2026', 'Ethiopia', 'Ethiopia wins 98% bondholder backing to swap its defaulted Eurobond', "Holders of 98.46% of Ethiopia's defaulted $1 billion Eurobond consented to the government's exchange offer on December 14, far above the 75% threshold. The bond is swapped for $880 million of new notes due July 2029, a 12% cut in principal, plus about $99.4 million for missed interest. Settlement is expected on December 18. China separately agreed on December 11 to cancel four loans worth about $39 million. Fitch rated the proposed bond B- but kept Ethiopia at restricted default for now.", "Why it matters: closing the swap ends Ethiopia's three-year Eurobond default and should open the way to rating upgrades and, in time, a return to international markets.", 'Africa Growth Intelligence', 'https://africagrowthintelligence.substack.com/p/africa-growth-brief-ghana-keeps-the'),
 ('Dec 14, 2026', 'Senegal', 'Senegal enacts its 2027 budget by decree, clearing the way for an IMF programme', "President Bassirou Diomaye Faye enacted Senegal's 2027 budget by decree on December 14, after parliament rejected it on November 18. The budget targets a deficit of 4.7% of GDP, down from 7.6% in the revised 2026 budget. Public debt was about 132% of GDP at the end of 2024. With the budget in force, the IMF board can consider a $2.2 billion programme, which has not yet been approved.", "Why it matters: with public debt above 130% of GDP, an IMF deal would anchor Senegal's finances; investors in its Eurobonds will watch whether the board approves it and whether the deficit target holds.", 'Africa Growth Intelligence', 'https://africagrowthintelligence.substack.com/p/africa-growth-brief-ghana-keeps-the'),
 ('Dec 14, 2026', 'Zambia', 'Zambia secures a new $1.43 billion IMF programme', "The IMF's board approved a 36-month, $1.43 billion Extended Credit Facility for Zambia on December 14, with about $205 million paid out immediately. Half of each later disbursement supports the budget and the rest rebuilds foreign-exchange reserves, subject to six-monthly reviews. The budget deficit is expected to reach 5.9% of GDP in 2026 against an original 2.1% target, after fuel-tax cuts, weak VAT receipts and overspending by the Food Reserve Agency. Public debt is projected to fall to 81% of GDP this year from 127.8% in 2024, and growth to slow from 5.6% to 4.9% in 2027 because of El Niño. S&amp;P upgraded Zambia to B- in November.", "Why it matters: the deal anchors Zambia's recovery from its 2020 default and ties new money to tax, mining-licence and state-company reforms; investors in copper and Zambian debt will watch whether the deficit target is met.", 'Africa Briefing', 'https://africabriefing.com/zambia-secures-new-1-43bn-imf-deal/'),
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
<div class="dateline"><span class="meta">Updated Wednesday, December 16, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Ethiopia's Eurobond swap won 98% backing and should settle on December 18, ending its default. Senegal's budget, enacted by decree, opens the door to a $2.2 billion IMF programme, and Zambia's new $1.43 billion IMF deal ties fresh money to a tighter budget. Cameroon's €550 million, 15-year loan at 5.61% shows how an AfDB guarantee can cut a B- borrower's costs. Kenya held its rate at 8.75% even with inflation above target, and South Africa's inflation rose to 5.4%.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Nigeria's All-Share index rose 0.21% to 226,590.08 on Wednesday, led by insurance stocks. Dangote Petroleum Refinery shares closed at ₦529 on Monday, only just above their ₦525 IPO price. Fidelity Bank Ghana is due to list on December 21.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>Afreximbank's $10 billion fuel facility would let countries pay for fuel in local currency, with Dangote Refinery as first supplier. Dangote also wants to raise and structure part of a $68 billion African expansion, including new refineries in Kenya and Egypt, through Mauritius.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>The dollar is at a 21-month high: the rand touched 17.73, its weakest since September 2025, and the naira was ₦1,398.68 officially and about ₦1,510 to ₦1,530 on the parallel market. Oil's rebound helps exporters such as Nigeria but raises import bills elsewhere, and rising US rates raise refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
