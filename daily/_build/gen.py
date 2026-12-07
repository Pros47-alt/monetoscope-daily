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

rows = [("S&P 500", "7,222.54", "−1.02%"), ("Dow 30", "50,420.61", "−0.67%"),
        ("Nasdaq Composite", "23,826.04", "−1.49%"), ("Russell 2000", "2,725.25", "−1.72%"),
        ("VIX (volatility)", "23.29", "+7.5%"), ("2-year Treasury yield (3:41 p.m. ET)", "4.794%", "−1.0 bp"),
        ("10-year Treasury yield", "5.012%", "−1 bp"), ("30-year Treasury yield (3:13 p.m. ET)", "5.373%", "−0.5 bp"),
        ("US dollar index", "104.65", "−0.28%"),
        ("Bitcoin (CoinGecko, 3:59 p.m. ET)", "$47,613", "+1.85% (24h)"),
        ("Ether (CoinGecko, 3:59 p.m. ET)", "$1,455.93", "+0.35% (24h)")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, 4:43 p.m. ET)", "Level not given", "−1.07%"),
                ("E-mini Nasdaq 100 (CME, 4:43 p.m. ET)", "Level not given", "−1.64%"),
                ("E-mini Dow (CBOT, 4:15 p.m. ET)", "Level not given", "−0.7%"),
                ("E-mini Russell 2000 (CME, 4:43 p.m. ET)", "Level not given", "−1.72%"),
                ("WTI crude oil (NYMEX, Jan 2027)", "$81.59", "−1.88%"),
                ("Brent crude oil (ICE, Feb 2027)", "$89.89", "−1.90%"),
                ("RBOB gasoline (NYMEX, Jan 2027)", "$2.4385/gal", "−1.05%"),
                ("Ultra-low sulfur diesel (NYMEX, Jan 2027)", "$3.3659/gal", "−2.72%"),
                ("Natural gas (NYMEX, Jan 2027)", "$3.477", "−2.99%"),
                ("Gold (COMEX, Dec 2026)", "$3,758.40", "+0.05%"),
                ("Silver (COMEX, Dec 2026)", "$44.634", "−2.30%"),
                ("Copper (COMEX, Mar 2027, 3:30 a.m. ET)", "$5.62/lb", "−0.63%"),
                ("Corn (CBOT, Mar 2027)", "$4.58¼", "−2¢"),
                ("Wheat (CBOT, Mar 2027)", "$5.79¾", "−4¾¢"),
                ("Soybeans (CBOT, Jan 2027)", "$12.54¾", "−3¼¢"),
                ("Live cattle (CME, Feb 2027)", "$222.20", "+$1.02")]
futures_note = ("All figures are from Monday, December 7. "
                "WTI, Brent, gasoline and diesel are settlements (DTN, 2:58 p.m. CT); natural gas is the settlement reported by the Wall Street Journal and Barchart. "
                "Gold and silver are settlements for the December contracts (Dow Jones Data Talk via Morningstar); Brownfield put January gold at $3,789.90 (+$20.10) at its close, and Reuters had spot gold up 0.08% at $3,779.94. "
                "Corn, wheat, soybeans and live cattle are CBOT and CME closes (Brownfield). "
                "Copper is an early-morning COMEX quote (3:30 a.m. ET), not a settlement; no settlement was available. "
                "The four stock index futures are percentage moves reported by SquawkNews shortly after the cash close, which did not give price levels or contract months. "
                "We could not source 10-year Treasury note futures, cocoa or coffee settlements; "
                "see the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Monday, December 7, 2026</span><span class="badge badge--closed">Today's edition: Monday close</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Monday's close</h2></div>
<p class="notice">Figures are Monday, December 7 closes unless a time is given. Stock indexes, the 10-year yield and the dollar index are from Reuters' closing report; the VIX is from Vista Partners. Sources differed on the Russell 2000: Investrade and SquawkNews had it down 1.72% (about 2,725), while Vista Partners reported 2,722.83 (−1.81%); we used the majority figure. The 2-year yield is from the Wall Street Journal at 3:41 p.m. ET and the 30-year from SquawkNews at 3:13 p.m. ET. Bitcoin and ether are CoinGecko prices at 3:59 p.m. ET (MarketAlleys); crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Stocks fell for a second day as Tesla and Nvidia slid two days before the Fed decision. The S&amp;P 500 lost 1.0% to 7,222.54, the Nasdaq Composite 1.5% and the Dow 0.7%. Small caps fared worst: the Russell 2000 dropped about 1.7%. MSCI's global stock index fell 0.9% (Reuters).</li>
<li>Tesla sank 10.4% after it and SpaceX ended merger talks: their special committees could not agree on terms, including valuation. SpaceX slipped about 3%.</li>
<li>Nvidia fell 5.7% to $130.87, a fourth straight loss, after it delayed its quarterly 10-Q filing and disclosed material weaknesses in internal controls. The company said it does not expect to restate past results; the filing is due by December 9 and CEO Jensen Huang testifies to Congress on Thursday. Citigroup cut its price target to $190 from $240. Other chipmakers fell too: Micron about 8%, AMD 5.0% and Broadcom 2.2%.</li>
<li>Sectors: ten of eleven S&amp;P 500 sectors fell. Technology (−2.2%), industrials (−2.2%) and consumer discretionary (−2.2%) lagged most, by their sector ETFs; communication services was the only gainer, helped by Meta (+4.0%) after Morgan Stanley reiterated its overweight rating. Microsoft (+1.9%) and Apple (+1.0%) also rose.</li>
<li>Eli Lilly's experimental drug retatrutide beat Zepbound in a head-to-head Phase 3 trial. Monday was also the first day of 23-hour, five-day trading, with an overnight session from 9 p.m. to about 4 a.m. ET; regular hours are unchanged.</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin extended its rebound from last weekend's low near $40,900. It was about $47,600 late Monday afternoon, up 1.9% over 24 hours, and ether about $1,456 (+0.4%), per CoinGecko data. Early Monday, CryptoTicker had bitcoin up more than 10% on the day at about $48,300.</li>
<li>The bounce followed a December 5 joint statement from OpenAI and Anthropic that the encryption weaknesses their researchers found "do not pose an immediate threat to the public." The statement did not say whether bitcoin's signatures are affected. The Crypto Fear and Greed Index stood at 6, deep in "extreme fear."</li>
<li>Next test: Wednesday's Fed decision. CME futures price about a 94% to 95% chance of a quarter-point hike.</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil settled lower for a third day as a surplus outlook erased an early gain driven by tanker attacks near the UAE and in the Gulf of Oman: January WTI at $81.59 (−1.9%) and February Brent at $89.89 (−1.9%). Gulf exports are back near prewar levels, Saudi Arabia cut January prices to Asian buyers for a third month, and the US said it would remove several Iran-linked vessels from a sanctions list.</li>
<li>Stock index futures tracked the cash market lower after the close: E-mini S&amp;P 500 −1.1%, E-mini Nasdaq 100 −1.6%, E-mini Dow −0.7% and E-mini Russell 2000 −1.7% (SquawkNews).</li>
<li>December gold settled up $2.00 at $3,758.40, while December silver fell 2.3% to $44.634. January natural gas fell 3.0% to $3.477.</li>
<li>Grains eased: March corn closed at $4.58¼ (−2¢), March wheat at $5.79¾ (−4¾¢) and January soybeans at $12.54¾ (−3¼¢). February live cattle rose $1.02 to $222.20 (Brownfield).</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, jumped about 7.5% to 23.29.</li>
<li>The Fed's two-day meeting starts Tuesday. LSEG pricing fully reflects a quarter-point hike on Wednesday, December 9, which would lift the fed funds range to 4.00% to 4.25%; CME FedWatch shows 94.3% for a quarter point and 5.7% for a half point.</li>
<li>Consumers are borrowing less: consumer credit grew $6.15 billion in October, against forecasts near $14.1 billion, and revolving credit such as credit cards shrank $2.9 billion. The New York Fed's survey showed one-year inflation expectations eased to 3.5% from 3.9% in November.</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe: the STOXX 600 fell 0.25% to 654.96 as tech (−0.8%) and industrials (−0.5%) tracked Nvidia's troubles. Germany's DAX lost 0.45% and France's CAC 40 was flat, while the FTSE 100 edged up to a record closing high of 10,976.93. Vestas fell 18.5% after a blade failure on a turbine at a Dutch offshore wind farm.</li>
<li>Euro zone third-quarter growth was confirmed at 0.4% on the quarter and 1.3% on the year. German factory orders fell 3.1% in October. Bundesbank chief Joachim Nagel said nobody should be surprised if the ECB raises rates next week; markets price about a 98% chance of a hike to 2.75% on December 17. UBS now expects the Bank of England to hike in December.</li>
<li>Asia: Japan's Nikkei 225 fell 0.7% to 59,615.85, a second daily loss on AI worries. Taiwan's Taiex dropped 5.1% to close at its session low. Other markets were mixed during the session (AP); we could not verify closing levels for Hong Kong, Shanghai, Seoul, Sydney or Mumbai. The Bank of Japan is expected to raise its rate to 1.5% at its December 17 to 18 meeting.</li>
<li>Africa: South Africa's Top 40 index was down 0.2% in afternoon trade. Kenya's central bank decides on rates Wednesday, with inflation at 7.6%, just above its 7.5% ceiling; the South African Reserve Bank's next decision is January 28.</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar index fell 0.28% to 104.65 as Treasury yields eased before the Fed. The euro rose 0.4% to about $1.087, the pound held near $1.2990, and the dollar slipped 0.2% to 160.35 yen.</li>
<li>South Africa's rand firmed 0.2% to 17.3950 per dollar at 1309 GMT, with investors focused on the Fed and Thursday's US inflation data. Investec's Annabel Bishop said the rand will stay volatile.</li>
<li>Nigeria's naira weakened to ₦1,387.64 per dollar at Monday's official close, from ₦1,385.57 on Friday, and traded at about ₦1,460 on the parallel market (Dmarketforces). See the African currencies tab on the live board for the shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields dipped. The 10-year yield fell 1 basis point to 5.012% (Reuters), the 2-year was 4.794% at 3:41 p.m. ET (WSJ) and the 30-year 5.373% in late trade. A $58 billion 3-year note auction cleared at 4.819%, with bids worth 2.74 times the amount on offer.</li>
<li>Germany's 10-year Bund yield was little changed at 3.231% in the European morning, and the 2-year fell for a fourth session to 3.059%. Britain's 30-year gilt yield fell to 5.587%, its lowest since November 10. South Africa's 2035 bond yield fell 2.5 basis points to 8.605%. We could not source closing UK 10-year or Japanese 10-year yields.</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>US spot bitcoin ETFs lost $535.7 million on Friday, almost all from BlackRock's IBIT (−$528.4 million), and about $1.80 billion over the week. Spot ether ETFs lost $70 million on Friday and $364.7 million for the week (Farside data via Investors King). Monday's flows were not yet available.</li>
<li>Sector funds: the tech (XLK), industrials (XLI) and consumer discretionary (XLY) funds each fell about 2.2%, and only the communication services fund (XLC) rose. The Russell 2000 fund IWM fell 1.6% and the Nasdaq 100 fund QQQ 1.6%.</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Tuesday, Dec. 8: the Fed's two-day meeting begins; Japan's revised third-quarter GDP; Reserve Bank of Australia (hold at 4.85% expected); China trade data; US NFIB small-business survey, trade balance and productivity; Tanzania inflation. AutoZone reports.</li>
<li>Wednesday, Dec. 9: Federal Reserve decision at 2 p.m. ET, with a quarter-point hike expected, new rate projections and Chair Warsh's press conference; Bank of Canada expected to hike to 2.75%; Central Bank of Kenya decision (hold expected at 8.75%); South Africa retail sales; Egypt inflation; Nvidia's 10-Q deadline.</li>
<li>Thursday, Dec. 10: US November CPI at 8:30 a.m. ET (expected 3.7% year on year); Swiss National Bank (hold at 0% expected); Nvidia CEO Jensen Huang testifies; South Africa mining and manufacturing output. Costco and Synopsys report this week.</li>
<li>Friday, Dec. 11: UK October GDP and the US government funding deadline. Then the ECB and Bank of England on December 17 and the Bank of Japan on December 18.</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://live.euronext.com/en/financial-news/stocks-fall-tesla-nvidia-us-yields-and-dollar-ease-ahead-fed">Reuters via Euronext, Stocks fall with Tesla, Nvidia; US yields and dollar ease ahead of Fed, Dec. 7, 2026</a></li>
<li><a href="https://vistapglobal.com/wall-street-falls-fear-rises-as-23-hour-five-day-trading-on-nasdaq-nyse-begins-ahead-of-fed-rate-decision-daily-market-summary-for-monday-december-7-2026-avgo-eprx-googl-lly-meta-mo/">Vista Partners, Daily market summary, Dec. 7, 2026</a></li>
<li><a href="https://investrade.com/market-review-december-07-2026/">Investrade, Market Review, Dec. 7, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/07/stock-market-today-dec-7-nvidia-falls-after-delayed-10-q-filing-discloses-material-internal-control-weaknesses/">The Motley Fool, Nvidia falls after delayed 10-Q filing, Dec. 7, 2026</a></li>
<li><a href="https://marketalleys.com/post/marketalleys-closing-tape-2026-12-07">MarketAlleys, Closing Tape, Dec. 7, 2026 (CoinGecko and Finnhub data)</a></li>
<li><a href="https://squawknews.com/brief/livecast/2026-12-07">SquawkNews, Market LiveCast Brief, Dec. 7, 2026</a></li>
<li><a href="https://thelibraryestate.com/futures-options-market-report-oil-settles-lower-for-a-third-day-as-a-surplus-outlook-erases-an-early-tanker-attack-gain-dec-7-2026/">Futures and options market report (citing DTN, Dow Jones, Brownfield), Dec. 7, 2026</a></li>
<li><a href="https://thecircuitry.to/article/oil-falls-as-wti-settles-at-8159-and-brent-at-8989">The Circuitry, Oil falls as WTI settles at $81.59 and Brent at $89.89, Dec. 7, 2026</a></li>
<li><a href="https://thelibraryestate.com/forex-day-close-report-dollar-gives-back-gains-ahead-of-fed-decision-as-consumer-borrowing-slows-sharply-dec-7-2026/">Forex day close report (citing Reuters, WSJ, CME FedWatch), Dec. 7, 2026</a></li>
<li><a href="https://www.el-fondo.com/en/news/stoxx-600-falls-025-as-tech-and-industrial-shares-drop">El Fondo, Stoxx 600 falls 0.25%, Dec. 7, 2026</a></li>
<li><a href="https://api.finexus.net/api/news/earnings/134469/html">Finexus, European markets diverge as German industrial slump offsets FTSE 100 record, Dec. 7, 2026</a></li>
<li><a href="https://www.marketscreener.com/news/japan-s-nikkei-falls-for-second-day-on-ai-concerns-honda-climbs-ce7851d3d98ff625">MarketScreener, Japan's Nikkei falls for second day on AI concerns, Dec. 7, 2026</a></li>
<li><a href="https://edgeconsultancykw.com/asia-market-wrap-7-december-2026/">The Edge, Asia market wrap: Taiwan's Taiex falls 5.07%, Dec. 7, 2026</a></li>
<li><a href="https://www.news4jax.com/business/2026/12/07/asian-shares-trade-mixed-as-caution-sets-in-over-ai-related-shares/">AP via News4JAX, Asian shares trade mixed, Dec. 7, 2026</a></li>
<li><a href="https://admiralmarkets.com/analytics/traders-blog/japan-gdp-q3-2026-yen-usdjpy-160">Admirals, Japan GDP and the BoJ December call, Nov. 2026</a></li>
<li><a href="https://gazewire.com/economy/macroeconomics/german-bund-yields-hold-steady-before-central-bank-decision-week">GazeWire, German Bund yields steady ahead of central bank week, Dec. 7, 2026</a></li>
<li><a href="https://www.cnbcafrica.com/2026/south-african-rand-firms-as-focus-turns-to-fed-rates-decision">CNBC Africa (Reuters), South African rand firms, Dec. 7, 2026</a></li>
<li><a href="https://dmarketforces.com/exchange-rate-weakens-to-n1387-as-demand-for-dollar-rises/">Dmarketforces, Exchange rate weakens to ₦1,387, Dec. 7, 2026</a></li>
<li><a href="https://www.riotimesonline.com/kenya-central-bank-rate-decision-december-2026-preview/">Rio Times, Kenya's central bank faces inflation test, Dec. 7, 2026</a></li>
<li><a href="https://www.riotimesonline.com/africa-intelligence-brief-monday-december-7-2026">Rio Times, Africa Intelligence Brief, Dec. 7, 2026</a></li>
<li><a href="https://cryptoticker.io/en/crypto-market-december-7-2026/">CryptoTicker, Crypto market December 7, 2026</a></li>
<li><a href="https://investorsking.com/2026/12/07/u-s-spot-bitcoin-and-ether-etfs-post-605-7-million-in-friday-net-outflows/">Investors King (Farside data), Spot bitcoin and ether ETFs post $605.7 million in Friday outflows, Dec. 7, 2026</a></li>
<li><a href="https://www.tickmill.com/blog/daily-market-outlook-december-7-2026">Tickmill, Daily Market Outlook, Dec. 7, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/week-in-focus-december-7-11th-2026---highlights-include-fomc-us-cpi-rba-rbnz-snb-boc-and-uk-gdp">Newsquawk, Week in Focus, Dec. 7 to 11, 2026</a></li>
<li><a href="https://www.earningswhispers.com/calweek/20261207">Earnings Whispers, earnings calendar, week of Dec. 7, 2026</a></li>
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
 ("Dec 7, 2026", "South Africa", "Cyberattack forces Transnet to declare force majeure at its container terminals",
  "Transnet Port Terminals declared force majeure on December 6 after malware disrupted five container terminals. Services were returning in phases, starting with Durban's Pier 1, and Durban Gateway Terminal was unaffected but congested. Business Day reported that backlogs had delayed critical medicines; BusinessTech Africa said no data compromise had been found.",
  "Why it matters: port delays raise costs for importers and exporters who ship through South Africa, and this attack came days after a cyberattack disrupted online banking in Ghana.",
  "Rio Times, Africa Intelligence Brief (citing Moneyweb and Business Day)", "https://www.riotimesonline.com/africa-intelligence-brief-monday-december-7-2026"),
 ("Dec 7, 2026", "Nigeria", "Oando opens a ₦203.8 billion rights issue; Dangote shares end their first week up 14.5%",
  "Oando's rights issue opened on Monday on both the Nigerian Exchange and the JSE: up to 4.076 billion new shares at ₦50 each, one for every two held. Dangote Refinery shares closed their first week of trading on Friday at ₦601, 14.5% above the ₦525 offer price, after rising 6.41% that day. The NGX All-Share Index still fell 1.68% for the week.",
  "Why it matters: two large equity raises in one month are a test of how much local capital Nigerian markets can absorb.",
  "BusinessTech Africa", "https://www.businesstechafrica.co.za/article/breaking-news-today-monday-7-december-2026"),
 ("Dec 7, 2026", "Pan-African", "US development bank and AfDB agree to co-develop projects at the US–Africa Business Summit",
  "The US International Development Finance Corporation (DFC) and the African Development Bank Group signed a letter of intent in Mauritius for a partnership framework to co-develop commercially viable projects. No deal value was given. The 18th US–Africa Business Summit runs to December 9; the next one will be in Abidjan. A COMESA and UNCTAD report also put 2025 foreign direct investment into the 21-member bloc at $36 billion, the second-highest on record.",
  "Why it matters: closer DFC and AfDB co-financing could bring more US-backed money into African infrastructure and private companies.",
  "Platform Africa", "https://platformafrica.com/2026/12/07/dfc-and-african-development-bank-sign-partnership-framework-at-u-s-africa-business-summit-in-mauritius/"),
 ("Dec 7, 2026", "Kenya", "Kenya's central bank decides on rates Wednesday with inflation above its ceiling",
  "Headline inflation rose to 7.6% in November from 7.3%, just above the top of the Central Bank of Kenya's 2.5% to 7.5% target range, and core inflation climbed to 4.6%. The benchmark rate has been 8.75% since October. The Kenya Bankers Association has urged the central bank to hold, while warning that further rises in inflation may call for tighter policy.",
  "Watch: a surprise hike would raise borrowing costs for Kenyan firms and households, while a hold signals the bank sees the price rise as temporary.",
  "Rio Times", "https://www.riotimesonline.com/kenya-central-bank-rate-decision-december-2026-preview/"),
 ("Dec 7, 2026", "Djibouti and Zimbabwe", "AfDB fund adds $44.6 million for a Horn of Africa power link; Kavango buys a Zimbabwe gold project",
  "The African Development Fund approved $44.6 million in extra financing for Djibouti's section of the second Ethiopia–Djibouti power interconnection, a project costing about $189.3 million in total, of which the bank group provides $126.4 million. In Zimbabwe, Kavango Resources completed its purchase of the Nara gold project on December 6, with Purebond committing $5 million in shares for the deal and working capital.",
  "Why it matters: cross-border power links let countries share electricity across borders, and development-bank money often comes first in projects that private investors later join.",
  "BusinessTech Africa", "https://www.businesstechafrica.co.za/article/breaking-news-today-monday-7-december-2026"),
 ("Dec 4, 2026", "Nigeria", "Nigeria lines up a Eurobond after its fastest growth in five years",
  "Nigeria could sell Eurobonds as soon as this month, targeting yields of 7.5% to 8% on five- to ten-year bonds, after lawmakers approved $7.7 billion of external borrowing. Its last sale, in November 2025, raised $2.35 billion at yields near 9%. Third-quarter GDP grew 4.99% from a year earlier, the fastest pace since 2021, and Coronation raised its 2026 growth forecast to 4.60%.",
  "Why it matters: a cheaper Eurobond would signal improving investor confidence in Nigeria and could ease pressure on the naira, which closed at ₦1,387.64 per dollar on the official window on Monday.",
  "Frontier Markets News (citing Bloomberg and BusinessFront)", "https://www.frontiermarkets.co/frontier-markets-news-december-4th-2026/"),
 ("Dec 6, 2026", "Ghana", "State cocoa processor plans to grow capacity to 222,000 tonnes",
  "Cocoa Processing Company (CPC) plans to raise annual processing capacity to 222,000 tonnes in three stages: restoring 30,000 tonnes a year at existing equipment by the end of December 2026, adding a line to lift Factory 2 to 94,000 tonnes by December 2028, then two more lines at Factory 1. The finance ministry has given about $26.6 million in commitment authorisations, and CPC says it has cleared GH¢39.4 million of debts.",
  "Why it matters: processing more cocoa at home lets Ghana earn more from its biggest farm export instead of shipping raw beans.",
  "GhanaWeb", "https://www.ghanaweb.com/GhanaHomePage/business/CPC-targets-222-000-tonne-annual-cocoa-processing-capacity-under-expansion-plan-2064656"),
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
<div class="dateline"><span class="meta">Updated Monday, December 7, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Nigeria is preparing a Eurobond at lower yields than last year, and Kenya's central bank decides Wednesday with inflation just above its ceiling. Sovereign borrowing costs and policy rates set the floor for what local companies and banks pay.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Dangote Refinery's shares ended their first week well above the offer price, and Oando's rights issue is now open on the Lagos and Johannesburg exchanges. Both are tests of how deep local capital markets are becoming.</p></div>
<div class="block"><h3>Development finance, power and agro-processing</h3><p>The DFC and AfDB plan to co-develop projects, the African Development Fund is adding money for the Ethiopia–Djibouti power link, and Ghana plans to process far more of its own cocoa. Public lenders are still the anchor for much of the region's infrastructure.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>The cyberattack that shut Transnet's container terminals, online banking outages in Ghana, above-target inflation in Kenya and the global sell-off in tech stocks are reminders to check operational, currency and interest-rate risk before investing.</p></div>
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
