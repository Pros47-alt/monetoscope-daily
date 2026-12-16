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

rows = [("S&amp;P 500", "6,893.46", "−1.30%"), ("Dow 30", "47,713.51", "−1.62%"),
        ("Nasdaq Composite", "23,106.43", "−0.87%"), ("Russell 2000", "2,585.55", "−1.34%"),
        ("VIX (volatility)", "25.40", "+0.79 pts"), ("2-year Treasury yield (Newsquawk, settlement)", "4.691%", "−2.8 bp"),
        ("10-year Treasury yield (Newsquawk, settlement)", "4.839%", "−0.8 bp"), ("30-year Treasury yield (Newsquawk, settlement)", "5.243%", "+1.1 bp"),
        ("US dollar index (session low 105.86)", "Below 106.00", "Slightly lower"),
        ("Bitcoin (early Tuesday evening ET, FMP)", "$45,274.35", "−0.93%"),
        ("Ether (early Tuesday evening ET, FMP)", "$1,403.25", "−1.47%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("WTI crude oil (NYMEX, Jan 2027, settlement)", "$76.08", "−$1.44 (−1.9%)"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$83.17", "−$1.61"),
                ("Gold (COMEX, Feb 2027, late quote)", "$3,725.50", "+0.97%"),
                ("Silver (COMEX, Mar 2027, latest quote)", "$42.98", "+2.0%"),
                ("Copper (COMEX, 9 a.m. ET)", "$5.26/lb", "−1%"),
                ("Natural gas (NYMEX Henry Hub, Jan 2027, latest quote)", "$3.892", "−1.2%"),
                ("Corn (Mar 2027, latest quote)", "446¢/bu", "+0.1%"),
                ("Wheat (Mar 2027, latest quote)", "553¢/bu", "−0.7%"),
                ("Soybeans (Jan 2027, latest quote)", "1,244¢/bu", "−0.8%"),
                ("Coffee (Dec 2026, latest quote)", "279.5¢/lb", "+0.3%"),
                ("Cocoa (May 2027, latest quote)", "5,203", "−2.5%"),
                ("Sugar (Mar 2027, latest quote)", "17.53¢/lb", "−1.4%")]
futures_note = ("Figures are for Tuesday, December 15. WTI (F7) and Brent (G7) are settlements (Newsquawk); WTI's percentage change is from The Company Chronicle. "
                "Gold is a late quote from Vista Partners; investingLive had $3,706.45 (+1.13%) and Morgan Downey's Commodity News $3,728 (+1.0%). "
                "Silver, natural gas, corn, wheat, soybeans, coffee, cocoa and sugar are the latest quotes listed by Morgan Downey's Commodity News on Tuesday; the page gives no time and does not name the exchange, so treat them as indicative, not settlements (investingLive had silver at $42.834, +2.17%). "
                "Copper is TheStreet's 9 a.m. ET premarket quote; TheStreet had it up 0.2% at midday, and LME copper hit a fresh 52-week low of $11,477.88 a tonne in the European session (Newsquawk). "
                "We could not source Tuesday levels or settlements for the E-mini S&amp;P 500, E-mini Nasdaq 100, E-mini Dow, E-mini Russell 2000 or 10-year Treasury note futures. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Tuesday, December 15, 2026</span><span class="badge badge--closed">Today's edition: Tuesday close, Dow falls 786 points and turns negative for 2026 as hot core PPI lifts hike bets; Oracle jumps 9.9%</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Tuesday's close</h2></div>
<p class="notice">Figures are Tuesday, December 15 closes unless a time is given. Stock index closes are from AP (Reuters and investingLive match; Vista Partners had the Russell 2000 at 2,587.24). The VIX close of 25.40 is from ad-hoc-news, citing the Wall Street Journal, and matches The Company Chronicle; Vista Partners had 24.88, so we use the majority figure. Treasury yields are Newsquawk's settlement readings, compared with Monday; investingLive had the 2-year at 4.683% (−5.3 bp) and the 10-year at 4.837% (−2.2 bp). We could not source the dollar index's exact close: Newsquawk says it fell from 106.00 to a low of 105.86 at the US open and finished below 106.00. Bitcoin and ether are FMP prices early on Tuesday evening reported by The Motley Fool, with 24-hour changes; the article gives ether's change as both +1.44% and −1.47%, and we show −1.47% because ether was $1,424.80 on Monday afternoon. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>An early rally gave way to a broad selloff after hotter-than-expected core producer prices and hawkish Fed talk. The S&amp;P 500 fell 1.30% (91.12 points) to 6,893.46, the Dow lost 786.04 points (1.62%) to 47,713.51 for its fifth straight decline, and the Nasdaq Composite slipped 0.87% to 23,106.43 (AP, Reuters). The Russell 2000 fell 1.34% to 2,585.55 (AP). The Dow and the Nasdaq are now down for 2026, while the S&amp;P 500 is up just 0.7% for the year (AP) and down 6.1% so far in December (Reuters).</li>
<li>Oracle jumped 9.9% to $108.32, the S&amp;P 500's best performer, after its results and $42 billion of new contracts with Google and Meta (Reuters, The Company Chronicle). The lift did not spread: the Philadelphia semiconductor index was up as much as 2.7% but closed 0.5% lower, and Nvidia fell 3.6% to $119.22 after suspending shipments of several AI chips to China amid US export-control scrutiny; it is now 50.2% below its early-October record close (Reuters, The Company Chronicle).</li>
<li>Pfizer fell 4.9% after guiding 2027 revenue to $58 billion to $61 billion, below its 2026 range of $62 billion to $64 billion (Reuters, TheStreet). Tesla rose 1% after the EU backed the rollout of its assisted-driving system (Reuters). Cloudflare gained after signing an $8.6 billion computing deal (Newsquawk), and AstraZeneca agreed to buy Rhythm Pharmaceuticals for $128 a share in cash, about $10.1 billion upfront (Vista Partners, Newsquawk). At midday Coinbase was down 5.1% and Expedia 4.5% after a Jefferies downgrade (TheStreet).</li>
<li>Strategists turned more cautious: JPMorgan cut its 2027 S&amp;P 500 target 6% to 7,700, the lowest of 17 tracked, and Jefferies cut its target to 8,200 from 9,000 (TheStreet). Decliners beat advancers 3.2 to 1 on the NYSE (Reuters).</li>
<li>Sectors: all 11 S&amp;P 500 sectors fell. Real estate (−0.15%) and utilities (−0.62%) held up best, while energy (−2.41%), materials (−2.22%), industrials (−1.81%) and financials (−1.61%) lagged (Newsquawk). Financials fell for a fifth straight day and energy was hit by oil's slide to a four-month low (Reuters).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin was $45,274.35 early on Tuesday evening (FMP via The Motley Fool), after an overnight low of $43,675, its lowest in nine days (Ted Pillows). Ether was $1,403.25 and solana $55.81 (FMP), and XRP $0.7554 (−0.4%) per CoinGecko at 21:17 UTC (The Motley Fool).</li>
<li>More than $700 million of leveraged positions were liquidated in 24 hours, about $647 million of them bets on higher prices (Ted Pillows). The Motley Fool tied the slide to sticky inflation and a strong dollar raising the odds of another Fed hike.</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil fell to a four-month low: WTI settled $1.44 lower at $76.08 and Brent $1.61 lower at $83.17, on worries about a supply glut, even with reports of Houthi attacks on a Saudi refinery and strikes and seizures near the Strait of Hormuz (Newsquawk). President Trump said he is negotiating to send US crude to Chinese refineries (Morgan Downey).</li>
<li>Precious metals rose: gold was $3,725.50 (+0.97%) late in the session (Vista Partners) and silver $42.98 (+2.0%) (Morgan Downey). Copper hit a one-year low on doubts about AI spending and Fed tightening, with LME copper at a fresh 52-week low of $11,477.88 a tonne (Morgan Downey, Newsquawk). US natural gas was down 1.2% at $3.892 (Morgan Downey).</li>
<li>Agriculture: grains were weak on the stronger dollar and a G20 letdown, with wheat down 0.7% and soybeans 0.8%, while corn edged up 0.1%, helped by hopes for E15 fuel in the farm bill, which the Senate advanced 83 to 6. Cocoa fell 2.5% and sugar 1.4%, while coffee rose 0.3% (Morgan Downey).</li>
<li>Stock index futures: before the open, TheStreet had S&amp;P 500 futures up 1.5% and Nasdaq 100 futures up 1.9% on Oracle's results, but the cash market reversed after the PPI report. We could not source closing levels for the E-mini contracts.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, rose 0.79 points (3.21%) to 25.40, after trading as high as 25.57 (ad-hoc-news, citing the WSJ).</li>
<li>November producer prices fell 0.1% as gasoline dropped, and the annual rate slowed to 5.7%, the lowest since August. But core prices rose 0.4% against 0.2% expected, driven by record gains in AI hardware prices (TheStreet), and core inflation was 4.9% over the year (Newsquawk). New York Fed President John Williams said "some further tightening" will likely be needed in 2027 and he sees inflation reaching 2% only in 2029 (investingLive, The Company Chronicle). CME FedWatch shows an 82.7% chance of a hike in January (Reuters). The Empire State manufacturing index rose to 15.9 (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe fell to multi-week lows ahead of Thursday's central bank decisions, led by banks: the STOXX 600 lost 1.16% (Yahoo Finance), Germany's DAX 0.85% to 25,141.78, France's CAC 40 1.12% to 8,124.03 and the FTSE 100 1.42% to 10,604.87 (investingLive; Yahoo Finance had the FTSE 100 down 0.65% and Newsquawk had the DAX down 0.77%). UK banks Barclays, Standard Chartered, Lloyds, HSBC and NatWest fell 2.5% to 3.7%, Heidelberg Materials more than 7%, while Rheinmetall gained 4% (Yahoo Finance). Germany's ZEW sentiment index fell to 24.0 against 31 expected, and UK unemployment rose to 4.7% (Newsquawk).</li>
<li>Asia followed Wall Street's tech selloff: South Korea's Kospi fell 2.36% to 5,010.05 after briefly dipping below 5,000, with SK Hynix down 3.02% and Samsung Electronics 2.17%, and Japan's Nikkei 225 fell 0.83% to 58,198.21 (TradingKey). In afternoon trading Hong Kong's Hang Seng was down 1.2% at 22,058.13, the Shanghai Composite 0.2% at 3,626.04 and Australia's S&amp;P/ASX 200 0.3% at 8,843.10, and Taiwan's Taiex fell 2.5% (AP). India was nearly flat: the Sensex closed at 84,459.91 (−0.17%) and the Nifty 50 at 25,900.60 (−0.12%) (Kotak Neo).</li>
<li>Central banks: the Bank of England and the ECB decide on Thursday and the Bank of Japan on Friday. The ECB is expected to raise rates for a third time this year, money markets price nearly an 80% chance of a BoE hike, and the BoJ is widely expected to make its third hike of 2026 (Trading Economics). Wednesday's UK inflation figures are the key input for the BoE (Newsquawk).</li>
<li>Africa: South Africa's inflation rose to 5.4% in November from 5.2%, in line with forecasts and driven by transport costs; economists expect a quarter-point SARB hike in January, though Capital Economics expects no more hikes (IUX24). Core inflation rose to 4.3% from 4.2% (StockNow). Zambia secured a new $1.43 billion IMF programme (Africa Briefing).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar eased from its 2026 high, slipping from 106.00 to a low of 105.86 at the US open and finishing below 106.00 (Newsquawk). Late in the session the euro was at $1.0770 (+0.27%), the pound at $1.2845 (−0.01%) after weak UK jobs data, and the dollar at 161.77 yen (−0.04%) (investingLive). Bank of America's fund manager survey found long dollar positions the most crowded trade for the first time since January 2023 (investingLive).</li>
<li>South Africa's rand was around 17.57 per dollar after the inflation data (IOL). Nigeria's naira closed Monday at ₦1,397.50 per dollar on the official window, with the parallel market at ₦1,498 on Tuesday; external reserves slipped to $52.306 billion on December 11 (Arbiterz, citing CBN). See the African currencies tab on the live board for the Kenyan shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>The Treasury curve steepened as short-dated yields fell: the 2-year yield dropped 2.8 basis points to 4.691% and the 10-year 0.8 basis points to 4.839%, while the 30-year rose 1.1 basis points to 5.243% (Newsquawk).</li>
<li>Germany's 10-year Bund yield held at about 3.11%, near its lowest since early August, ahead of the ECB (Trading Economics). The UK 10-year gilt yield fell about 5 basis points to 4.97% after the soft jobs report (Trading Economics). Japan's 10-year yield rose about 4 basis points to 2.574% ahead of the expected BoJ hike (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>US spot bitcoin ETFs lost $289.0 million on Monday, their third straight day of outflows, led by BlackRock's IBIT and Fidelity's FBTC, for $527.0 million over three sessions; spot ether ETFs lost $46.5 million (Ted Pillows). On Tuesday IBIT and FBTC fell 2.40% and BlackRock's ether fund ETHA 2.01% (The Motley Fool).</li>
<li>The State Street sector funds showed the breadth of the selloff, with all 11 lower, energy down 2.3% and materials 2.2% (The Company Chronicle). The Health Care Select Sector SPDR (XLV) was on pace for a seventh straight losing session (Vista Partners).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Wednesday, December 16: US retail sales for November at 8:30 a.m. ET, expected flat after a 0.2% gain (The Company Chronicle), plus industrial production, S&amp;P Global's flash PMIs and the NAHB housing index; Jabil reports before the open and Lennar after the close (The Vanderbilt Report). UK inflation is also due (Newsquawk).</li>
<li>Thursday, December 17: the Bank of England at 7:00 a.m. ET and the ECB at 8:15 a.m. ET (The Vanderbilt Report); Micron reports, guiding to $61.5 billion of revenue (Chip Dispatch); and US weekly jobless claims and housing permits (The Company Chronicle).</li>
<li>Friday, December 18: the Bank of Japan, the final University of Michigan consumer sentiment reading, earnings from Darden and Carnival, and monthly options expiration (The Vanderbilt Report).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-211621873.html">AP via Yahoo Finance, How major US stock indexes fared Tuesday 12/15/2026</a></li>
<li><a href="https://ca.investing.com/news/stock-market-news/us-stock-futures-up-as-oracle-results-boost-ai-sentiment-5014172">Investing.com (Reuters), Oracle jumps but US stocks close down as energy shares weigh, Dec. 15, 2026</a></li>
<li><a href="https://thecompanychronicle.com/story/stocks-close-dow-nasdaq-negative-for-2026-december-15-2026">The Company Chronicle, Stocks close lower: Dow drops 786 points, and the Dow and Nasdaq are now down for 2026, Dec. 15, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/us-market-wrap---equity-weakness-sees-traders-unwind-hawkish-fed-bets-steepening-the-curve">Newsquawk, US market wrap: equity weakness sees traders unwind hawkish Fed bets, steepening the curve, Dec. 15, 2026</a></li>
<li><a href="https://pro.thestreet.com/stock-market-today/2026-12-15">TheStreet Pro, Stock market today, Dec. 15, 2026</a></li>
<li><a href="https://vistapglobal.com/stock-market-today-december-15-2026-bearish-sp-500-falls-1-30-dow-sheds-786-points-as-hot-core-ppi-views-fuel-fed-hike-fears-ant-azn-eprx-kod-modd-net-orcl-ser-spcx-tsla/">Vista Partners, Stock market today, Dec. 15, 2026</a></li>
<li><a href="https://www.louisvelazquez.com/investinglive-americas-fx-news-wrap-15-dec-dow-and-nasdaq-erase-their-2026-gains/">investingLive (republished by Louis Velazquez), Americas FX news wrap, Dec. 15, 2026</a></li>
<li><a href="https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-tuesday-at-25-40-up-3-21-prozent-on-market-pressure/70676076">ad-hoc-news, VIX closes Tuesday at 25.40, Dec. 15, 2026</a></li>
<li><a href="https://stocknow.ai/en/breaking-news/zp5qeo6j6g3o916w3tirv5kr/crude-wrap-wti-futures-f7-settle-usd-1-44-lower-at-76-08-bbl-brent-futures-g7-se">Newsquawk via StockNow, Crude wrap: WTI settles at $76.08, Brent at $83.17, Dec. 15, 2026</a></li>
<li><a href="https://commoditynews.morgandowney.com/news/2026-12-15">Morgan Downey's Commodity News, Dec. 15, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/15/crypto-prices-today-dec-15-bitcoin-slides-toward-usd45-000-as-sticky-inflation-fuels-rate-hike-fears-and-a-stronger-dollar/">The Motley Fool, Crypto prices today, Dec. 15: bitcoin slides toward $45,000</a></li>
<li><a href="https://tedpillows.substack.com/p/crypto-and-finance-market-report-fb2">Ted Pillows, Crypto and finance market report, Dec. 15, 2026</a></li>
<li><a href="https://stocknow.ai/en/breaking-news/uykozktwryn0a1tfllu5ajia/newsquawk-european-market-wrap-15th-december-2026">Newsquawk via StockNow, European market wrap, Dec. 15, 2026</a></li>
<li><a href="https://finance.yahoo.com/economy/policy/articles/european-stocks-fall-multi-week-190342025.html">Yahoo Finance, European stocks fall to multi-week lows before central bank decisions, Dec. 15, 2026</a></li>
<li><a href="https://www.tradingkey.com/analysis/stocks/more/262349212-japan-south-korea-stocks-kospi-nikkei-softbank-sk-hynix-samsung-kioxia-tradingkey">TradingKey, Japan, South Korea stocks close lower as Kospi falls 2.36%, Dec. 15, 2026</a></li>
<li><a href="https://www.news4jax.com/business/2026/12/15/asian-stocks-drop-after-wall-street-ends-lower-in-a-shaky-day-of-trading/">AP via News4JAX, Asian stocks drop after Wall Street ends lower, Dec. 15, 2026</a></li>
<li><a href="https://www.kotakneo.com/news/market-news/closing-bell-15-december-2026-bse-sensex-and-nifty-50-end-in-negative-broader-markets-finish-mixed/">Kotak Neo, Closing bell, 15 December 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 15, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 15, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 15, 2026</a></li>
<li><a href="https://www.iux24.com/news/south-africa-inflation-accelerates-to-5-4-percent-in-november-as-transport-costs-rise-20261215/">IUX24, South Africa inflation rises to 5.4% in November, Dec. 15, 2026</a></li>
<li><a href="https://stocknow.ai/en/breaking-news/zrwu3i3inif3r9s7vrt1mn22/south-african-core-cpi-nov-yy-4-3-prev-4-2">StockNow, South African core CPI (Nov) 4.3%, Dec. 15, 2026</a></li>
<li><a href="https://iol.co.za/business-report/economy/2026-12-15-rand-remains-under-pressure-despite-hopes-that-south-african-inflation-has-peaked/">IOL, Rand remains under pressure despite hopes that inflation has peaked, Dec. 15, 2026</a></li>
<li><a href="https://arbiterz.com/naira-dollar-rate-december-15-2026-naira-holds-at-n1397-50-in-official-market">Arbiterz, Naira-dollar rate, Dec. 15, 2026</a></li>
<li><a href="https://africabriefing.com/zambia-secures-new-1-43bn-imf-deal/">Africa Briefing, Zambia secures new $1.43bn IMF deal, Dec. 15, 2026</a></li>
<li><a href="https://vanderbiltreport.com/week-ahead-december-14-20-2026/">The Vanderbilt Report, The week ahead: Dec. 14–20, 2026</a></li>
<li><a href="https://chipdispatch.com/articles/micron-guides-to-61-5-billion-quarter-as-three-central-banks-meet">Chip Dispatch, Micron earnings, AI chip exports and central banks, Dec. 12, 2026</a></li>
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
 ('Dec 15, 2026', 'South Africa', "South Africa's inflation rises to 5.4% in November", "Consumer inflation rose to 5.4% a year in November from 5.2% in October, in line with economists' forecasts, as transport inflation climbed to 15.6% from 15.2%. South Africa imports most of its fuel, so pump prices have tracked global oil swings since the Iran conflict began in late February; fuel prices fell during November but were still above a year earlier. Core inflation rose to 4.3% from 4.2%. The Reserve Bank, which targets 3%, held its rate last month in a split decision after two hikes this year. Economists expect a 25-basis-point hike in January, though Capital Economics expects no further increases. The rand traded around 17.57 per dollar. December inflation is due on January 21.", "Why it matters: inflation is still well above the Reserve Bank's 3% target, so a January hike remains possible; that would raise borrowing costs for households and companies but support the rand and bond investors' real returns.", 'IUX24 (StockNow, IOL)', 'https://www.iux24.com/news/south-africa-inflation-accelerates-to-5-4-percent-in-november-as-transport-costs-rise-20261215/'),
 ('Dec 15, 2026', 'Nigeria and Mauritius', 'Dangote turns to Mauritius to help fund a $68 billion expansion', "Aliko Dangote met Mauritius's financial services minister, Jyoti Jeetun, on December 12, and they agreed to set up a joint working group to identify projects that could be financed or structured through Mauritius. The Dangote Group's plan, unveiled in Lagos on December 8, calls for at least $68 billion of investment across Africa by 2030, including 700,000-barrel-a-day refineries in Lamu, Kenya, and in Egypt, doubling the Lagos refinery to 1.4 million barrels a day, $15 billion for a new mining business and 10 gigawatts of power. The group plans to fund more than half from its own cash. Dangote also showed interest in ship refuelling in Mauritian waters. The refinery's shares closed at ₦529 on Monday, just above the ₦525 IPO price.", "Why it matters: a plan of this size will need large amounts of debt and equity from outside Nigeria, and Mauritius is pitching its financial centre as the platform to raise and structure it.", 'Billionaires.Africa', 'https://www.billionaires.africa/2026/12/15/africas-richest-man-looks-to-mauritius-to-help-fund-68-billion-expansion/'),
 ('Dec 15, 2026', 'Nigeria', "BUA Foods' nine-month profit rises 11% to ₦450 billion despite lower sales", "BUA Foods made a profit after tax of ₦450.47 billion ($328 million) in the nine months to September 30, up 11.2%, even though revenue fell 19.3% to ₦1.15 trillion. Cost of sales dropped 34.1%, lifting the gross margin to about 48% from 37%, and earnings per share rose to ₦25.03 from ₦22.52. Its profit was about half the combined ₦904.80 billion earned by Nigeria's ten largest listed consumer-goods firms, well ahead of Nigerian Breweries (₦114.10 billion) and Nestlé Nigeria (₦103.37 billion). At ₦760.60 a share it is worth about ₦13.69 trillion, the most valuable consumer-goods company on the Nigerian Exchange.", "Why it matters: lower input costs are boosting margins at Nigerian food makers even as sales volumes shrink, which favours companies with pricing power and scale.", 'Billionaires.Africa', 'https://www.billionaires.africa/2026/12/15/nigerian-billionaire-abdul-samad-rabius-bua-foods-tops-rivals-with-328-million-profit/'),
 ('Dec 14, 2026', 'Zambia', 'Zambia secures a new $1.43 billion IMF programme', "The IMF's board approved a 36-month, $1.43 billion Extended Credit Facility for Zambia on December 14, with about $205 million paid out immediately. Half of each later disbursement supports the budget and the rest rebuilds foreign-exchange reserves, subject to six-monthly reviews. The budget deficit is expected to reach 5.9% of GDP in 2026 against an original 2.1% target, after fuel-tax cuts, weak VAT receipts and overspending by the Food Reserve Agency. Public debt is projected to fall to 81% of GDP this year from 127.8% in 2024, and growth to slow from 5.6% to 4.9% in 2027 because of El Niño. S&amp;P upgraded Zambia to B- in November.", "Why it matters: the deal anchors Zambia's recovery from its 2020 default and ties new money to tax, mining-licence and state-company reforms; investors in copper and Zambian debt will watch whether the deficit target is met.", 'Africa Briefing', 'https://africabriefing.com/zambia-secures-new-1-43bn-imf-deal/'),
 ('Dec 14, 2026', 'Cameroon', 'Cameroon borrows €550 million over 15 years at 5.61%, backed by an AfDB guarantee', "Cameroon finalised a 15-year, €550 million (about CFA360.8 billion) loan at 5.61%, its first sustainable loan, with the African Development Bank guaranteeing up to €466 million, or 84.7%. The money is earmarked for renewable energy, clean transport, water, health, education, housing and food security, and part may repay a €200 million bridge loan from June. The rate is 2.18 percentage points below the effective 7.79% on a $750 million London loan in January, and the maturity is more than twice as long. The loan brings Cameroon's CFA1,000 billion external financing programme for 2026 to 99.8% of target. Fitch cut Cameroon to B- in October.", "Why it matters: development-bank guarantees can sharply cut borrowing costs for lower-rated African governments, though fees and hedging mean the savings are smaller than the rate gap suggests.", 'AFREEQUE (Camer.be)', 'https://afreeque.com/en/news/cameroon-borrows-550-million-over-15-years-at-5-61'),
 ('Dec 14, 2026', 'Nigeria', 'Nigeria raises ₦1.18 trillion at its bond auction, below the ₦2 trillion target', "Nigeria's Debt Management Office sold ₦1.18 trillion of government bonds at Monday's auction, 59.2% of the ₦2 trillion on offer, from bids of ₦1.28 trillion. Demand was concentrated in the May 2033 bond, which drew ₦823.19 billion of bids for ₦300 billion on offer; ₦731.19 billion was allotted at a stop rate of 17.50%. Bids for the March 2028 bond covered only a tenth of its ₦700 billion offer (stop rate 17.35%) and those for the August 2030 bond about a quarter (17.55%); the April 2029 bond cleared at 17.65%. The figures come from DMO data analysed by Cowry Asset Management and reported by Punch.", 'Why it matters: investors want to lock in long-dated naira yields of about 17.5% but shy away from shorter bonds, which suggests they expect rates to fall over time; the shortfall leaves the government to fill its borrowing gap elsewhere.', 'AFREEQUE (Punch)', 'https://afreeque.com/en/news/nigeria-raises-1-18-trillion-naira-below-target'),
 ('Dec 10, 2026', 'South Africa and Nigeria', "Tribunal clears MTN's R38 billion takeover of tower firm IHS", "South Africa's Competition Tribunal approved MTN's R38 billion deal to buy the 75% of IHS Holding, Africa's largest cell tower operator, that it does not already own. Conditions include fair, non-discriminatory access to the towers for other mobile operators, no preferential treatment for MTN, and protection of local jobs and black ownership. The companies extended their deadline to complete the deal to December 17, and IHS is expected to be delisted from the New York Stock Exchange.", "Why it matters: owning its towers should lift MTN's margins across Africa, while the access conditions are meant to protect rival operators that rent space on IHS towers.", 'EWN', 'https://www.ewn.co.za/2026/12/10/mtn-closer-to-taking-full-control-of-africas-largest-cell-tower-operator'),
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
<div class="dateline"><span class="meta">Updated Tuesday, December 15, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Zambia's new $1.43 billion IMF programme ties fresh money to a tighter budget after this year's deficit overshoot. Cameroon's €550 million, 15-year loan at 5.61% shows how an AfDB guarantee can cut a B- borrower's costs. Nigeria's bond auction raised only 59% of its ₦2 trillion target, with investors favouring the 2033 bond at 17.5%. South Africa's inflation rose to 5.4%, keeping a January Reserve Bank hike on the table.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>BUA Foods' profit of ₦450 billion for nine months makes it the most valuable consumer-goods stock on the Nigerian Exchange. Dangote Petroleum Refinery shares closed at ₦529 on Monday, only just above their ₦525 IPO price. Fidelity Bank Ghana is due to list on December 21.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>Dangote wants to raise and structure part of a $68 billion African expansion, including new refineries in Kenya and Egypt, through Mauritius. MTN has competition approval for its R38 billion buyout of IHS, with a December 17 deadline to complete it.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>The naira closed Monday at ₦1,397.50 per dollar on the official window and ₦1,498 on the parallel market, and Nigeria's reserves are slipping. Oil at a four-month low hurts exporters such as Nigeria, copper at a one-year low weighs on Zambia, and rising global rates raise refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
