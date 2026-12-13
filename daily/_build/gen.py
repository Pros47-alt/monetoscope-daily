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

rows = [("S&amp;P 500", "7,066.17", "+0.28%"), ("Dow 30", "48,993.88", "−0.31%"),
        ("Nasdaq Composite", "23,587.96", "+1.09%"), ("Russell 2000", "2,646.16", "−0.26%"),
        ("VIX (volatility)", "23.25", "−2.98 pts"), ("2-year Treasury yield (Treasury par curve)", "4.74%", "−4 bp"),
        ("10-year Treasury yield (Treasury par curve)", "4.88%", "−5 bp"), ("30-year Treasury yield (Treasury par curve)", "5.26%", "−4 bp"),
        ("US dollar index (late morning, New York)", "105.4", "−0.2%"),
        ("Bitcoin (Sunday, Dec 13, 21:17 UTC)", "$47,932.75", "+0.70% (24 hours)"),
        ("Ether (Sunday, Dec 13, 21:17 UTC)", "$1,477.67", "+1.37% (24 hours)")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, front month, after hours 4:23 p.m. ET)", "7,086.50", "+0.47%"),
                ("E-mini Nasdaq 100 (CME, front month, after hours 4:23 p.m. ET)", "26,358.75", "+1.32%"),
                ("E-mini Dow (CBOT, front month, about 8:45 a.m. ET)", "49,104", "−0.16%"),
                ("WTI crude oil (NYMEX, Jan 2027, settlement)", "$77.20", "−5.75%"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$84.77", "−6.00%"),
                ("RBOB gasoline (NYMEX, Jan 2027, settlement)", "$2.3563/gal", "−4.93%"),
                ("Natural gas (NYMEX, Jan 2027, settlement)", "$3.971", "−0.1%"),
                ("Gold (COMEX, Dec 2026, settlement)", "$3,720.60", "−0.04%"),
                ("Silver (COMEX, Dec 2026, settlement)", "$43.292", "−1.39%"),
                ("Copper (COMEX, close)", "$5.4560/lb", "−0.35%"),
                ("Corn (CBOT, Mar 2027, close)", "$4.44", "−2.5¢"),
                ("Chicago wheat (CBOT, Mar 2027, close)", "$5.6025", "−6.5¢"),
                ("Soybeans (CBOT, Jan 2027, close)", "$12.6425", "−7.75¢"),
                ("10-year Treasury note (CBOT, front month, close)", "106.64", "+0.10%")]
futures_note = ("Futures markets are closed for the weekend and reopen on CME Globex at 6 p.m. ET on Sunday (The Library); all figures are from Friday, December 11. "
                "Energy, metals and grain prices are settlements or closes compiled in The Library's futures report: WTI and Brent from FinancialJuice at 19:30 and 19:52 GMT, gold from Dow Jones, copper from PR Newswire/Benzinga (a close, not labelled a settlement), and grains from Pro Farmer and Brownfield; the silver settlement had no named source or time. "
                "The E-mini S&amp;P 500 and Nasdaq 100 prices are after-hours quotes at 4:23 p.m. ET from The Fed Up Report, and their changes are our calculation against Thursday's settlements of 7,053 and 26,015. The E-mini Dow is a pre-market quote at about 8:45 a.m. ET (Yahoo Finance data via MLQ), against Thursday's 49,184 settlement. The 10-year Treasury note futures close is also from The Fed Up Report. We could not source Friday settlements for the stock index futures. "
                "Gold's settlement differs from the spot price, which Kitco had up 1.2% at $3,726.70 in the morning, and The Company Chronicle had gold futures near $3,750 in the afternoon. "
                "We could not source an E-mini Russell 2000 price (The Fed Up Report says it swung between +0.61% and −0.42% during the day), or coffee and cocoa settlements. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Sunday, December 13, 2026</span><span class="badge badge--closed">Weekend edition: Friday's close, with crypto and the week ahead refreshed</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Friday's close</h2></div>
<p class="notice">Markets are closed for the weekend, so stock, bond, currency and futures figures are from Friday's session; only crypto has been refreshed. Figures are Friday, December 11 closes unless a time is given. Stock index closes are from AP. The VIX is from The Company Chronicle. Treasury yields are the Treasury Department's par-curve readings reported by The Company Chronicle, compared with Thursday's par-curve readings; AP had the 10-year at 4.89%, and Trading Economics had the 2-year at 4.76%, the 10-year at 4.90% and the 30-year at 5.28%, so treat small differences as source noise. The dollar index is a Reuters reading late Friday morning in New York, quoted by The Library; XTB had it at 105.196 (−0.15%) in the evening. Bitcoin and ether are CoinGecko prices at 21:17 UTC on Sunday, December 13, with 24-hour changes, as reported by The Motley Fool; Coinbase had bitcoin at $47,709 and ether at $1,473 at about 8 a.m. ET (The Company Chronicle), and Finnhub's Binance feed had $47,921 and $1,476 at about 13:38 UTC (The Library), so the figures agree within normal weekend swings. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Wall Street steadied after Thursday's rout as an oil slump and a rebound in chip stocks offset worries about higher rates. The S&amp;P 500 rose 0.28% to 7,066.17 and the Nasdaq Composite 1.09% to 23,587.96, while the Dow slipped 0.31% (154.71 points) to 48,993.88 and the Russell 2000 0.26% to 2,646.16 (AP). All four fell for the week: the S&amp;P 500 by 3.2%, the Dow 3.5%, the Nasdaq 2.5% and the Russell 2000 4.6% (AP). The S&amp;P 500 ended about 29 points above the level that would mark a 10% correction from its record (The Company Chronicle).</li>
<li>Chipmakers led the rebound: the PHLX semiconductor index jumped 4.24% (The Company Chronicle), Broadcom rose 8.7%, the biggest single lift to the S&amp;P 500, and Nvidia gained 1.4% after Thursday's 5.5% drop (AP); Micron added 6.6% (The Company Chronicle). The neocloud firms that slid on Thursday's AI financing worries kept falling, with IREN down 8.7% and CoreWeave 3.9% (Reuters via MarketScreener).</li>
<li>Airlines soared as fuel costs dropped: United rose 10.8%, its best day in more than two years, and American 9.3% (AP), while Delta and Southwest gained about 8% (Reuters). Exxon fell 5.3% and Chevron 5.5% (The Company Chronicle). Stitch Fix jumped 55.4% on stronger revenue and RH sank 22.6% after weaker revenue, which its CEO blamed partly on higher mortgage rates (AP). GameStop fell about 15% on a plan to more than double its share count, and Principal Financial lost 5.8% after an outage in its retirement-services business (Reuters).</li>
<li>Costco, which reported after Thursday's close, said first-quarter revenue rose 12.6% to $75.77 billion and comparable sales 11.0% (7.7% excluding gasoline and currency); earnings of $5.66 a share included $0.73 of one-time benefits (StockAnalysis), beating analysts' estimates of $75.04 billion and $4.95 a share; its shares were marginally higher at $1,074 in extended trading on Thursday (Reuters via GV Wire). We could not source its Friday close.</li>
<li>Sectors: communication services (+1.3%) and technology (+1.2%) led, while energy (−4.8% for the XLE sector fund) and utilities (−2.5%) lagged, with consumer staples and financials each down about 0.7% (The Company Chronicle).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Crypto held steady on Sunday: at 21:17 UTC bitcoin was $47,932.75 (+0.70% over 24 hours, +2.8% over seven days), ether $1,477.67 (+1.37%), solana $57.95 (+1.5%), XRP $0.7919 (+1.5%) and BNB $450.51 (flat), per CoinGecko (The Motley Fool). Bitcoin traded between about $47,387 and $48,721 over 24 hours, after dipping toward $45,000 on Friday (The Company Chronicle). The Crypto Fear &amp; Greed Index was at 7, "extreme fear" (Coinbell via The Library).</li>
<li>The weekly close at 7 p.m. ET on Sunday is the test: bitcoin needs to finish the week above about $46,500 to end a nine-week losing streak; a close below would make it a record ten weeks (The Library, The Motley Fool). Bitcoin is still less than half its October 2025 record of about $126,000 (The Company Chronicle).</li>
<li>US spot bitcoin ETFs took in a net $571.3 million in the week of December 7 to 11, their first positive week after six weeks of outflows, despite Friday's $197.2 million outflow (Farside via The Company Chronicle and The Library). Australian exchange Bamboo 61 entered voluntary administration on December 11 and suspended trading and withdrawals, affecting about 10,579 customers and roughly A$28.3 million of their funds; the Solana protocol Hylo remains paused after its exploit, and Ledger users with app versions before 2.6.0 are urged to update before moving Taproot funds (The Library).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Stock index futures were little changed before the open, with E-mini Dow futures down 0.16% at about 8:45 a.m. ET (MLQ), then followed the cash market higher: E-mini S&amp;P 500 futures were at 7,086.50 and E-mini Nasdaq 100 futures at 26,358.75 after hours, about 0.5% and 1.3% above Thursday's settlements, after hitting 7,128.75 in the late morning (The Fed Up Report). 10-year Treasury note futures closed at 106.64, up 0.10%.</li>
<li>Oil tumbled. January WTI settled $4.71 lower at $77.20 (−5.75%) and February Brent $5.41 lower at $84.77 (−6.0%), the lowest since August (The Library). Traders took out some of the Iran-war risk premium after the US House voted 213 to 208 for a resolution to stop the war unless Congress authorizes it, and Israel's Knesset voted 58 to 50 to replace Prime Minister Netanyahu with Gadi Eisenkot (The Library, Reuters via MarketScreener). The International Energy Agency's December report also points to a supply surplus into 2027 (AP, The Library). One analyst said "markets are pricing the possibility of peace, not peace itself." January gasoline fell 4.9%.</li>
<li>Natural gas was flat after Thursday's jump, settling at $3.971, down 0.1%. Gold was steady: the December contract settled $1.60 lower at $3,720.60, while spot gold rose about 1.2% in the morning as the dollar eased (Kitco via The Library). Gold is still down 14% this year, on track for its worst year since 2013 (The Company Chronicle). Silver settled 1.4% lower at $43.29 and copper eased 0.35% to $5.456 a pound (The Library).</li>
<li>Grains slipped: March corn fell 2½ cents to $4.44 a bushel, March Chicago wheat 6½ cents to $5.60¼ and January soybeans 7¾ cents to $12.64¼ (Pro Farmer and Brownfield via The Library). We could not verify coffee or cocoa settlements today.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, fell to 23.25 from 26.23 (The Company Chronicle).</li>
<li>Fed speakers kept a hawkish tone two days after the Fed raised its rate a quarter point to 4.00% to 4.25%: Chicago Fed President Austan Goolsbee said "at best inflation progress has stalled out" (CNBC via StockTitan), and Governor Lisa Cook said AI was the risk market contacts cited most often in the Fed's latest Financial Stability Report (StockTitan). Fed officials' median projection has the rate at 4.6% at the end of 2027 (The Library).</li>
<li>Washington: Congress passed the stopgap spending bill on Friday by wide bipartisan margins, hours before funding ran out, after the Senate voted 85 to 14 to advance it (Al Jazeera, Government Executive). President Trump said on Saturday that he had signed it, averting a partial government shutdown and funding the government into March 2027 (Al Jazeera).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe fell as energy shares tracked oil lower: the STOXX 600 lost 0.74% to 643.01 (−2.07% for the week), Germany's DAX 1.31% to 25,268.49, France's CAC 40 0.55% to 8,215.42 and the FTSE 100 0.89% to 10,780.24. Equinor fell 5.8%, BP 5.5% and Shell 5.0%, while airlines rallied, with Wizz Air up 7.9%, Air France-KLM 7.0% and Lufthansa 4.3% (MLQ). Britain's economy showed no growth in October.</li>
<li>Asia traded before the US rebound and took the full hit of Thursday's chip selloff: Japan's Nikkei 225 fell 3.8% to 57,564.61 and South Korea's Kospi 5.4% to 5,064.32, triggering a "sidecar" trading curb (The Library). Hong Kong's Hang Seng slipped 0.88% to 22,227.41 and the Shanghai Composite 0.65% to 3,629.10, led by chip stocks. India bucked the trend as cheaper crude helped autos and banks: the Sensex rose 0.91% to 84,605.19 and the Nifty 50 0.79% to 25,921.80 (The Library). We could not source an ASX 200 close.</li>
<li>Central banks: the ECB decides on December 17 and is expected to make its third hike of the year, the Bank of England decides on December 17, with markets pricing a hike from 4.00% at roughly 80% to 90% odds, and the Bank of Japan is expected to lift its rate to 1.5% (Trading Economics, Thrive in Markets); the BoJ meets on Friday, December 18 (TheStreet). HSBC raised its Hong Kong prime rate by 12.5 basis points (The Library).</li>
<li>Africa: South Africa publishes November consumer inflation on Tuesday and producer inflation on Thursday; October's annual CPI rose faster than expected, further above the Reserve Bank's 3% target (CNBC Africa). Kenya's central bank held at 8.75% on December 9.</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar gave back part of Thursday's surge as oil fell and stocks steadied: the dollar index was 105.4 (−0.2%) late Friday morning in New York, below Thursday's 21-month high of 105.76 (Reuters via The Library). In the evening the euro was at $1.0778 (+0.15%), the pound at $1.2905 and the dollar at 161.40 yen; traders watch for Japanese intervention around 161, though none has been confirmed (XTB via The Library). India's rupee gained 42 paise to 92.35 per dollar (The Library).</li>
<li>South Africa's rand was flat at 17.61 per dollar in early trade (CNBC Africa) after falling 1.58% on Thursday (The Library). Nigeria's naira opened Friday at ₦1,395.29 per dollar on the official NFEM window, slightly weaker than Thursday's ₦1,393.67 close, with parallel-market dealers selling at ₦1,500 to ₦1,515 (The Telegraph Nigeria). See the African currencies tab on the live board for the Kenyan shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasuries extended their rally: the 10-year yield fell to 4.88% from 4.93%, the 2-year to 4.74% from 4.78% and the 30-year to 5.26% from 5.30% on the Treasury's par curve (The Company Chronicle). AP had the 10-year at 4.89%, down from 5.08% a week earlier, a two-week low (AP, Trading Economics).</li>
<li>Elsewhere, Germany's 10-year Bund yield fell to 3.12%, a four-month low, as cheaper oil trimmed bets on further ECB hikes (Trading Economics); the UK 10-year gilt yield fell about 7 basis points to 5.03% (MLQ); and Japan's 10-year yield fell about 10 basis points to 2.54%, its lowest since May (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>The Energy Select Sector SPDR (XLE) fell 4.79%, while the Invesco QQQ Trust rose 1.26% and the SPDR S&amp;P 500 ETF (SPY) 0.27% (StockTitan). The US Global Jets ETF (JETS) jumped 7.2% (The Company Chronicle).</li>
<li>US spot bitcoin ETFs had net outflows of $197.2 million on Friday, with FBTC losing $121.4 million and IBIT $75.8 million (KuCoin), but took in $571.3 million over the week, after about $1.8 billion of outflows the week before (Farside via The Company Chronicle). Spot ether ETFs had a net outflow of $3.0 million on Friday (The Library). IBIT and FBTC fell about 1.8% on Friday and the iShares Ethereum Trust (ETHA) 2.0% (The Motley Fool).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Sunday evening: CME futures reopen at 6 p.m. ET, and the bitcoin weekly candle closes at 7 p.m. ET (The Library).</li>
<li>Monday, December 14: Oracle reports after the US close, with investors watching cloud revenue growth and data-center financing (Reuters via Devdiscourse); OPEC's monthly oil market report and Canada's November CPI (Thrive in Markets); Nigeria auctions ₦2 trillion of government bonds (The Rio Times); and President Trump hosts G20 leaders in Florida on Monday and Tuesday, with trade and AI on the agenda (Reuters via Devdiscourse). Tuesday: US producer prices for November at 8:30 a.m. ET, plus South Africa's November CPI (The Company Chronicle, CNBC Africa).</li>
<li>Wednesday: US retail sales for November at 8:30 a.m. ET (flat expected), UK inflation (3.7% expected), flash PMIs and Lennar's earnings (Thrive in Markets, The Company Chronicle).</li>
<li>Thursday, December 17: the Bank of England, where markets price about an 80% chance of a hike to 4.25% though a Reuters poll leaned 30 to 26 towards a hold, and the ECB, where all 73 economists polled by Reuters expect a quarter-point rise in the deposit rate to 2.75%; Micron and Nike report, Commerce Secretary Howard Lutnick testifies to the Senate Banking Committee on chip export controls, and South Africa publishes producer prices (Thrive in Markets, Reuters via Devdiscourse, CNBC Africa). Friday: the Bank of Japan, expected to lift its rate to 1.50% from 1.25%, with the yen near 161 per dollar, and quarterly "triple witching" options expiry (Thrive in Markets, Reuters via Devdiscourse). General Mills also reports this week. Fidelity Bank Ghana is due to list on December 21 (Citi Newsroom).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://www.rockfmtriangle.com/2026/12/11/wall-street-halts-a-global-sell-off-after-oil-prices-drop-and-ai-stocks-stabilize-at-least-for-now/">AP via Rock FM, Wall Street halts a global sell-off after oil prices drop and AI stocks stabilize, Dec. 11, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-212529439.html">AP via Yahoo Finance, How major US stock indexes fared Friday 12/11/2026</a></li>
<li><a href="https://www.marketscreener.com/news/wall-st-bounces-back-as-oil-price-slump-powers-ai-recovery-ce7850d9d98cf726">MarketScreener (Reuters), Wall St bounces back as oil price slump powers AI recovery, Dec. 11, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/stocks-close-chips-rebound-oil-slides-dow-falls-december-11-2026">The Company Chronicle, Stocks close mixed: chips jump 4.2% and the Nasdaq gains 1.1%, Dec. 11, 2026</a></li>
<li><a href="https://www.stocktitan.net/articles/stock-market-today-live-december-11-2026">StockTitan, Stock market today live, Dec. 11, 2026</a></li>
<li><a href="https://pro.thestreet.com/stock-market-today/2026-12-11">TheStreet Pro, Stock market today, Dec. 11, 2026</a></li>
<li><a href="https://stockanalysis.com/news/costco-q1-fy2027-earnings/">StockAnalysis, Costco's Q1 comparable sales grow 11%, Dec. 10, 2026</a></li>
<li><a href="https://mlq.ai/news/us-stock-futures-hold-flat-after-the-dows-1587-point-drop/">MLQ, US stock futures hold flat after the Dow's 1,587-point drop, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/united-states-markets-pre-market-briefing-futures-steady-after-thursdays-3-rout-as-oil-falls-5-dec-11-2026/">The Library, US markets pre-market briefing, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/futures-options-market-report-oil-settles-about-6-lower-lowest-since-august-as-iran-war-vote-and-israel-leadership-change-strip-out-the-risk-premium-dec-11-2026/">The Library, Futures and options market report, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/precious-metals-daily-briefing-gold-and-silver-rebound-after-thursdays-sharp-selloff-as-dollar-eases-dec-11-2026/">The Library, Precious metals daily briefing, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/forex-new-york-afternoon-update-wall-street-rebounds-as-oil-extends-its-plunge-dec-11-2026/">The Library, Forex New York afternoon update, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/cryptocurrency-markets-north-american-session-report-bitcoin-holds-in-the-46000s-as-the-etf-inflow-streak-ends-and-goldman-withdraws-its-bitcoin-income-etf-before-launch-dec-11-2026/">The Library, Cryptocurrency markets North American session report, Dec. 11, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/crypto-prices-today-december-11-2026">The Company Chronicle, Crypto prices today, Dec. 11, 2026</a></li>
<li><a href="https://mlq.ai/news/european-stocks-fall-07-and-post-a-2-weekly-loss-as-bp-and-shell-sink/">MLQ, European stocks fall 0.7% and post a 2% weekly loss, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/japan-markets-closing-report-nikkei-closes-3-8-lower-at-57564-61-as-chip-and-materials-names-lead-a-broad-sell-off-dec-11-2026/">The Library, Japan markets closing report, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/hong-kong-markets-closing-report-hang-seng-falls-0-88-as-geely-and-meituan-rise-against-the-market-dec-11-2026/">The Library, Hong Kong markets closing report, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/china-shanghai-markets-closing-report-shanghai-closes-0-65-lower-at-3629-10-as-chip-names-lead-the-fall-and-home-appliances-rise-dec-11-2026/">The Library, China (Shanghai) markets closing report, Dec. 11, 2026</a></li>
<li><a href="https://thelibraryestate.com/india-markets-closing-report-sensex-surges-765-points-to-84605-as-a-crude-slide-fuels-an-auto-and-bank-rebound-dec-11-2026/">The Library, India markets closing report, Dec. 11, 2026</a></li>
<li><a href="https://tradingeconomics.com/articles/12112026162654.htm">Trading Economics, Week ahead, Dec. 14, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-states/2-year-note-yield">Trading Economics, US 2-year, 10-year and 30-year yields, Dec. 11, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-states/government-bond-yield">Trading Economics, US 10-year Treasury yield, Dec. 11, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 11, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 11, 2026</a></li>
<li><a href="https://www.cnbcafrica.com/2026/south-african-rand-flat-as-focus-shifts-to-domestic-inflation-readings-next-week">CNBC Africa, South African rand flat as focus shifts to domestic inflation readings next week, Dec. 11, 2026</a></li>
<li><a href="https://telegraph.ng/news/2026/12/11/dollar-to-naira-exchange-rate-today-december-11-2026/">The Telegraph Nigeria, Dollar to naira exchange rate today, Dec. 11, 2026</a></li>
<li><a href="https://heritagereview.com/senate-clears-stopgap-funding-bill-nearly-dodging-a-holiday-shutdown">Heritage Review, Senate clears stopgap funding bill, Dec. 11, 2026</a></li>
<li><a href="https://www.govexec.com/management/2026/12/stopgap-funding-bill-avert-government-shutdown-clears-early-senate-vote/417736/">Government Executive, Stopgap funding bill clears early Senate vote, Dec. 11, 2026</a></li>
<li><a href="https://www.citinewsroom.com/2026/12/fidelity-bank-ghana-extends-ipo-offer-period-to-december-11/">Citi Newsroom, Fidelity Bank Ghana extends IPO offer period to December 11, Dec. 9, 2026</a></li>
<li><a href="https://daveweisberger.substack.com/p/the-fed-up-report-closing-recap-friday">The Fed Up Report, Closing recap, Friday December 11, 2026</a></li>
<li><a href="https://www.kucoin.com/news/insight/BTC/6b1d41cdfe7b0a0007ed0d9e">KuCoin, Daily crypto / Web3 briefing, Dec. 12, 2026</a></li>
<li><a href="https://gvwire.com/2026/12/10/costco-beats-quarterly-estimates-on-resilient-demand/">GV Wire (Reuters), Costco beats quarterly estimates on resilient demand, Dec. 10, 2026</a></li>
<li><a href="https://aljazeera.com/news/2026/12/12/trump-signs-spending-bill-averting-last-minute-government-shutdown">Al Jazeera, Trump signs spending bill, averting last-minute government shutdown, Dec. 12, 2026</a></li>
<li><a href="https://thriveinmarkets.com/calendar/2026-12-14/">Thrive in Markets, Economic calendar, week of Dec. 14, 2026</a></li>
<li><a href="https://www.riotimesonline.com/nigeria-bond-auction-n2-trillion-december-2026/">The Rio Times, Nigeria seeks US$1.5B in December bond sale, Dec. 11, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/13/crypto-market-today-dec-13-bitcoin-hovers-near-usd48-000-as-historic-10-week-losing-streak-looms/">The Motley Fool, Crypto market today, Dec. 13: Bitcoin hovers near $48,000, Dec. 13, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/crypto-prices-today-december-13-2026">The Company Chronicle, Bitcoin at $47,709 as ETFs take in $571 million for the week, Dec. 13, 2026</a></li>
<li><a href="https://thelibraryestate.com/cryptocurrency-markets-global-crypto-morning-brief-bitcoin-holds-near-48000-ahead-of-sundays-weekly-close-and-a-test-of-its-nine-week-losing-streak-dec-13-2026/">The Library, Global crypto morning brief, Dec. 13, 2026</a></li>
<li><a href="https://www.devdiscourse.com/article/international/4019979-wall-st-week-ahead-investors-seek-balm-in-tech-earnings-after-rocky-week">Devdiscourse (Reuters), Wall St Week Ahead: investors seek balm in tech earnings after rocky week, week of Dec. 14, 2026</a></li>
<li><a href="https://www.devdiscourse.com/article/international/4019912-graphic-take-five-2026s-last-act">Devdiscourse (Reuters), Take Five: 2026's last act, week of Dec. 14, 2026</a></li>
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
 ('Dec 11, 2026', 'Nigeria', 'Nigerian stocks lose ₦13.84 trillion in a week',
  "The Nigerian Exchange's All-Share Index fell 5.93% in the week to Friday, December 11, to 226,518.38 points, and market value dropped ₦13.843 trillion (5.92%) to ₦220.078 trillion. Decliners outnumbered gainers 62 to 15. Industrial goods led the fall (−8.92%), with Dangote Cement down 10% to ₦1,190.70, BUA Cement 9.4% and Dangote Petroleum Refinery 11.81% to ₦530; banks slipped only 0.91%. Trading volume more than doubled to 7.16 billion shares, mostly in Jaiz Bank, GTCO and FCMB. David Adonri of Highcap Securities blamed falling oil prices, political uncertainty ahead of the 2027 elections and declining foreign-exchange reserves.",
  "Why it matters: Nigeria's big industrial and refinery stocks are sensitive to oil and politics; a sustained slide would also weigh on the rights issues and fund raisings now open on the exchange, such as Oando's ₦50-a-share rights offer, which runs to January 15.",
  'AFREEQUE (Vanguard, Punch)', 'https://afreeque.com/en/news/nigerian-stock-market-loses-13-84-trillion-naira-in-one-week'),
 ('Dec 11, 2026', 'Benin', 'Fitch upgrades Benin to BB-, with a stable outlook',
  "Fitch raised Benin's long-term sovereign rating to BB- from B+ on December 11, with a stable outlook. It cited growth expected above 7% a year until 2028, a budget deficit of 2.5% of GDP in 2025 (below the West African monetary union's 3% ceiling) and a favourable debt profile: 99% of borrowing at fixed rates, an average maturity above nine years, 57% concessional loans and an average interest cost of 3.4%. Public debt was about 50% of GDP at the end of 2025. Fitch warned that a sharp rise in debt or tighter financing could weigh on the rating.",
  "Why it matters: Benin joins the small group of sub-Saharan countries rated in the BB range by all three major agencies, which can lower its borrowing costs on international markets, though BB- is still below investment grade.",
  'AFREEQUE', 'https://afreeque.com/en/news/fitch-upgrades-benin-s-sovereign-rating-to-bb'),
 ('Dec 11, 2026', 'South Africa', 'State lender IDC cleared to take a stake in Tongaat Hulett',
  "South Africa's trade ministry has conditionally allowed the Industrial Development Corporation to buy shares in Vision Investments 155, the vehicle of the Robert Gumede-led consortium acquiring the sugar producer Tongaat Hulett, which has been in business rescue since October 2022. The IDC also raised its funding facility by R350 million, to March 31, 2027, mainly to pay sugar cane growers after milling stopped in late November over a funding gap. The size of the stake was not disclosed. The deal still needs the IDC refinancing to be finalised and an agreement with the South African Sugar Association.",
  "Why it matters: Tongaat's South African operations add an estimated R9.3 billion to GDP and about 18,000 growers depend on it; state money could keep the business alive, but taxpayers take on more of the risk.",
  'AFREEQUE (Mail &amp; Guardian)', 'https://afreeque.com/en/news/south-african-public-institution-idc-cleared-to-invest-in-tongaat-hulett'),
 ('Dec 12, 2026', 'South Africa', 'Fitch cuts Sappi to BB- with a negative outlook',
  "Fitch downgraded the paper and pulp maker Sappi to BB- with a negative outlook, citing weak free cash flow (negative $181 million in its 2026 financial year), persistently weak markets and higher refinancing costs. It also sees Sappi's proposed European graphic-paper joint venture with UPM-Kymmene as less likely to close. Sappi has €400 million of bonds due in March 2028; Fitch said a refinancing delay beyond March 2027 would weigh further on the rating. Moody's cut Sappi to B2 three weeks earlier, and its market value has fallen about 70% this year to about R4.3 billion.",
  "Why it matters: higher borrowing costs for a large JSE-listed exporter show how tight credit has become for South African industrials with heavy debt, and the March 2027 refinancing deadline is now the date to watch.",
  'AFREEQUE (TimesLIVE)', 'https://afreeque.com/en/news/fitch-downgrades-sappi-to-bb'),
 ('Dec 11, 2026', 'Tanzania and South Africa', 'Absa to fold Absa Bank Tanzania into NBC',
  "Absa has signed an agreement to combine its two Tanzanian banks: National Bank of Commerce (NBC) will take over Absa Bank Tanzania's business, including its staff, loans, deposits, branches and ATMs. The deal needs approval from Tanzanian regulators and is expected to complete in the second half of 2027; no value was given. Tanzania's government, a significant minority shareholder in NBC, welcomed it. Absa has also raised its stake in its Kenyan bank to 71.99% this year, bought Standard Chartered's Uganda wealth and retail business, and is looking at Angola and Nigeria.",
  'Why it matters: South African banks are consolidating and expanding in East Africa to reduce their reliance on home markets; one larger bank in Tanzania should be cheaper to run and better placed to compete.',
  'Business Day', 'https://www.businessday.co.za/companies/insights/2026-12-11-absa-to-merge-tanzania-banks-in-east-africa-push/'),
 ('Dec 11, 2026', 'Nigeria', 'Nigeria offers ₦2 trillion of government bonds at Monday\'s auction',
  "Nigeria's Debt Management Office will auction ₦2 trillion (about $1.46 billion) of re-opened government bonds on Monday, December 14, maturing in 2028, 2029, 2030 and 2033 with coupons of 17.945% to 21%. At November's auction it sold ₦1.42 trillion, about 71% of the amount offered, at accepted rates near 17%, with heavy demand for the 2033 bond but weak demand for the 2028 bond. The income is tax-exempt.",
  'Why it matters: double-digit naira yields keep drawing local and foreign investors, and the take-up on Monday will show how much the government can borrow at home and at what cost.',
  'The Rio Times', 'https://www.riotimesonline.com/nigeria-bond-auction-n2-trillion-december-2026/'),
 ('Dec 9, 2026', 'Kenya', "Kenya's central bank holds at 8.75% even as inflation tops its range",
  'The Central Bank of Kenya kept its benchmark rate at 8.75% for a fifth straight meeting on December 9, though November inflation rose to 7.6%, just above the top of its 2.5% to 7.5% target range. It blamed temporary supply factors such as milk, maize and transport costs, and expects inflation to fall back with better weather, lower oil prices and a cut in VAT on fuel. It forecasts growth of 5.0% in 2026 and 5.3% in 2027. Private-sector credit grew 10.6% in the year to November, bad loans fell to 13.8% of the total, and reserves stood at $13.6 billion, about 5.3 months of imports. Cytonn had expected a hike to defend the shilling.',
  'Why it matters: steady rates keep credit flowing to Kenyan firms, but falling reserves and above-target inflation leave the door open to a hike in February.',
  'Rio Times', 'https://www.riotimesonline.com/kenya-central-bank-holds-rate-8-75-december-2026'),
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
<div class="dateline"><span class="meta">Updated Sunday, December 13, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Benin's upgrade to BB- by Fitch rewards low deficits and cheap, long-dated, mostly fixed-rate debt, a contrast with more indebted neighbours. Nigeria auctions ₦2 trillion of bonds on Monday with coupons of up to 21%, South Africa's November inflation figures on Tuesday will shape the Reserve Bank's next move, and Kenya held its rate at 8.75% with inflation just above its ceiling. Friday's 6% drop in oil eases pressure on fuel importers but hurts oil exporters such as Nigeria.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Nigerian stocks had a heavy week, with the All-Share Index down 5.9% and Dangote Cement and the Dangote refinery among the biggest fallers, while Oando's rights issue stays open until January 15. Fidelity Bank Ghana's IPO closed on Friday, with allotment due on December 14 to 15 and listing on December 21.</p></div>
<div class="block"><h3>Banks and development finance</h3><p>South Africa's IDC is stepping in with equity and R350 million of extra funding to keep Tongaat Hulett's sugar business running, and Absa plans to merge its two Tanzanian banks as part of a wider East African push by South African lenders.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Sappi's downgrade by Fitch, three weeks after Moody's, shows how costly refinancing has become for indebted industrial firms. Nigeria's market slide reflects oil, election and reserve worries, and Kenya's inflation is above target. Check currency, execution and interest-rate risk before investing.</p></div>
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
