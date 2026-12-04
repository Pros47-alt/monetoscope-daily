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

rows = [("S&P 500", "7,405.98", "+0.06%"), ("Dow 30", "51,156.87", "−0.20%"),
        ("Nasdaq Composite", "24,773.02", "+0.34%"), ("Russell 2000", "2,778.70", "−0.09%"),
        ("VIX (volatility)", "18.46", "+0.44%"), ("10-year Treasury yield", "5.08%", "unch."),
        ("Bitcoin (6 p.m. ET)", "$53,463.34", "−9.16%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("Gold (COMEX)", "$3,774.40", "+2.58%"), ("WTI crude oil (NYMEX, Jan)", "$84.27", "−3.13%")]
futures_note = "Gold and WTI are late-session prices (about 3:40 p.m. ET), as reported by Yahoo Finance. E-mini stock index and Treasury futures are on the Futures tab of the live board above, and will be listed here from the next daily edition."
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Thursday, December 3, 2026</span><span class="badge badge--closed">Today's edition</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Thursday's close</h2></div>
<p class="notice">Stock indexes, the VIX and the 10-year yield are closing levels as reported by Yahoo Finance. Gold and WTI crude are from late in the session (about 3:40 p.m. ET), because sources disagreed on their final settlement. Bitcoin trades around the clock; its figure is from about 6 p.m. ET.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>The indexes ended roughly flat: the Dow slipped 0.2% while the Nasdaq recovered from early losses to close up 0.3%.</li>
<li>Nvidia closed down 0.76% at $150.57 after CEO Jensen Huang testified before the Senate Banking Committee. He acknowledged chips were being smuggled into China and said he learned of it from media reports. AMD rose about 6%; Intel and Broadcom also gained.</li>
<li>Cybersecurity stocks surged on expectations of security upgrades. Palo Alto Networks was up about 16% and Cisco about 10% by late morning.</li>
<li>Salesforce fell about 9% in morning trading after guiding fourth-quarter revenue to $12.14 to $12.29 billion, below the $12.34 billion analysts expected. C3.ai dropped more than 25% after withdrawing its long-term financial targets.</li>
<li>Anthropic shares hit a record high and have added more than $500 billion in market value since their November 25 low.</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin dropped as much as 13% and briefly fell below $51,000, its lowest level since August 2024, before steadying near $53,500 in the evening, still down about 9% on the day. It is down about 40% this year.</li>
<li>The trigger was an NSA warning urging a faster move to post-quantum encryption, backed by major tech firms. The wider crypto market lost about $170 billion in value.</li>
<li>Crypto-linked stocks fell: Strategy about 15%, Coinbase and Circle about 8%. Zcash rose as much as 16%.</li>
<li>Coinbase CEO Brian Armstrong declared a "code red" on cryptography protection, calling it the company's top priority, while saying there is no immediate threat to Coinbase or crypto.</li>
<li>Solana says it aims to upgrade its network to post-quantum protection by March 31, 2027.</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil fell about 3%: WTI near $85 and Brent near $90, even as Iran resumed attacks in the Strait of Hormuz.</li>
<li>Gold futures jumped about 2.6% to roughly $3,774 an ounce, as investors looked for safety.</li>
<li>E-mini S&amp;P 500 futures traded near 7,370 before the open, down about 0.6% from the prior settlement of 7,414.75. Nasdaq futures were down 0.7%. Both recovered once the session began.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The 10-year Treasury yield held above 5%, which weighs on richly valued tech stocks.</li>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, sat near 18.7, far below the reading of 40 it hit on November 20.</li>
<li>A quarter-point Federal Reserve rate hike is widely expected on December 9.</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe: the STOXX 600 closed slightly higher at 656.67, its sixth straight gain and longest winning streak since August. Defence stocks rose 2.1% and tech 1.7%, while banks and insurers fell. Germany's DAX ended at 25,911.32 and the FTSE 100 at 10,952.16.</li>
<li>Asia: Japan's Nikkei 225 was up 0.5% at 60,633 in Thursday trading and Australia's ASX 200 rose 0.9%. Chinese shares lagged, with the MSCI China index down 0.7%.</li>
<li>The European Central Bank is widely expected to raise rates by a quarter point at its December 17 meeting.</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The US dollar index rose 0.26% to 105.03 in the New York afternoon, after touching its highest level since March 2025, as the crypto selloff drove demand for safety.</li>
<li>The euro fell to about $1.081, its lowest since April 2025, and the pound to about $1.297. The yen held near 160.7 per dollar, while Japan and the US said they would keep in close contact on currencies.</li>
<li>African currencies: see the African currencies tab on the live board for the rand, naira, shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>The US 10-year Treasury yield eased to about 5.02% in the afternoon after strong data: jobless claims fell to 181,000 and the ISM services index rose to 55.8.</li>
<li>Overseas, Germany's 10-year Bund yield rose to about 3.35% and Japan's 10-year yield climbed to about 2.73% in morning trading.</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>Broad index funds such as SPY and QQQ followed their indexes: flat for the S&amp;P 500, slightly up for the Nasdaq 100.</li>
<li>Gold funds benefited from the jump in gold. See the ETF tab on the live board for current prices.</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Friday: the November jobs report.</li>
<li>December 9: the Federal Reserve's rate decision.</li>
<li>Layoffs: Challenger counted more than 75,000 announced job cuts in November, up 6% from a year earlier.</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-3-dow-sp-500-nasdaq-crypto-encryption-nvidia-ceo-jensen-huang-173424234.html">Yahoo Finance, live coverage, Dec. 3, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/03/stock-market-today-dec-3-wall-street-s-ai-trade-takes-a-turn-as-cybersecurity-stocks-surge-and-nvidia-ceo-faces-congress/">The Motley Fool, Stock Market Today, Dec. 3, 2026</a></li>
<li><a href="https://www.brecorder.com/news/40452043/europes-stoxx-600-ends-slightly-higher">Business Recorder (Reuters), Europe's STOXX 600 ends slightly higher, Dec. 3, 2026</a></li>
<li><a href="https://www.home.saxo/en-ch/content/articles/morning-brew/morning-brew-december-3-2026-03122026">Saxo, Morning Brew, Dec. 3, 2026</a></li>
<li><a href="https://thelibraryestate.com/forex-new-york-afternoon-update-dollar-extends-six-day-run-as-crypto-selloff-fuels-safe-haven-demand-dec-3-2026/">Forex New York afternoon update (citing Reuters), Dec. 3, 2026</a></li>
<li><a href="https://orderflowfutures.com/en/sessions/es/2026-12-03">OrderFlow Futures, S&amp;P 500 futures session, Dec. 3, 2026</a></li>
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
 ("Dec 1, 2026", "Nigeria · Kenya", "Dangote refinery lists across two exchanges",
  "Kenyan investors were allotted 157.78 million global depository receipts in Dangote Petroleum Refinery, worth KSh8.44 billion ($65.4 million), or 21.64% of the maximum offer. The shares list on the Nigerian Exchange and the receipts trade on the Nairobi Securities Exchange.",
  "Why it matters: a rare chance for East African savers to own a stake in West Africa's largest industrial project, and a test for cross-border listings.",
  "BusinessDay", "https://businessday.ng/africa/article/africa-finance-in-brief-dangotes-cross-border-ipo-inflation-pressures-and-banking-consolidation/"),
 ("Dec 3, 2026", "Pan-African", "EBRD puts up to $75 million into a $1 billion private equity fund",
  "The European Bank for Reconstruction and Development committed up to $75 million to African Development Partners IV, managed by Development Partners International. The fund targets about $1 billion and invests in Kenya, Côte d'Ivoire and Nigeria as well as Egypt and Morocco.",
  "Sectors in focus: consumer and retail, healthcare and education, financial services and fintech, industry and agriculture, and digital infrastructure.",
  "Techweez", "https://techweez.com/2026/12/03/ebrd-75-million-african-private-equity-kenya/"),
 ("Dec 2, 2026", "Kenya · West Africa", "EBRD opens a Nairobi hub for sub-Saharan Africa",
  "The EBRD opened its first Nairobi office, which covers Benin, Côte d'Ivoire, Kenya, Nigeria and Senegal. It has already agreed about €150 million of investment in Kenya across finance, telecoms and climate infrastructure.",
  "Why it matters: a new lender on the ground means more financing options for mid-sized African companies.",
  "fundsforNGOs News", "https://news.fundsforngos.org/2026/12/02/ebrd-opens-nairobi-hub-e150-million-kenya-investment/"),
 ("Dec 1, 2026", "Pan-African · Kenya · Nigeria · Zambia", "WIOCC lines up as much as $450 million for fiber and data centers",
  "The Africa Finance Corporation and Saudi-backed Vision Invest signed for $300 million of new equity, and the U.S. International Development Finance Corporation authorized up to $142 million more, plus up to $13 million in follow-on funding. The money will extend fiber and add nearly 25 megawatts of data center capacity, with upgrades named in Kenya, Nigeria and Zambia. The deal is expected to close by mid-2027.",
  "Why it matters: faster, cheaper connectivity underpins fintech, cloud and AI services across the continent.",
  "Empower Africa", "https://empowerafrica.com/wiocc-group-signs-up-to-450-million-deal-to-expand-africas-digital-infrastructure/"),
 ("Dec 1, 2026", "Pan-African", "LoftyInc closes a $60 million-plus fund for African startups",
  "LoftyInc Capital closed its Alpha Fund at more than $60 million from 38 investors, including FMO, the IFC and Ci Gaba, a fund of funds backed largely by Ghanaian pension funds. It will write cheques of about $1 million, up to $2 million, to startups preparing for Series A in Nigeria, Kenya, South Africa, Egypt and French-speaking Africa.",
  "Why it matters: African pension money is starting to back local venture capital, a source of long-term funding the region has lacked.",
  "Empower Africa", "https://empowerafrica.com/loftyinc-capital-has-closed-its-alpha-fund-at-more-than-60-million-to-back-african-tech-startups-as-they-prepare-for-series-a/"),
 ("Dec 1, 2026", "Kenya", "Kenyan inflation breaks the central bank's target",
  "Annual inflation rose to 7.6% in November from 7.3% in October, above the Central Bank of Kenya's 2.5% to 7.5% range for the first time in more than three years. Food and housing costs drove the rise.",
  "Watch: a possible rate response from the central bank, and pressure on household budgets.",
  "BusinessDay", "https://businessday.ng/africa/article/africa-finance-in-brief-dangotes-cross-border-ipo-inflation-pressures-and-banking-consolidation/"),
 ("Dec 1, 2026", "Pan-African", "Smaller African banks face consolidation",
  "KPMG's Africa Banking Survey 2026 says rising costs for digital systems, cybersecurity, data privacy and AI are squeezing smaller lenders and will speed up mergers in several markets.",
  "Watch: acquisition opportunities for larger regional banks, and fewer, stronger lenders.",
  "BusinessDay", "https://businessday.ng/africa/article/africa-finance-in-brief-dangotes-cross-border-ipo-inflation-pressures-and-banking-consolidation/"),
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
<div class="dateline"><span class="meta">Updated Thursday, December 3, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Capital markets</h3><p>Cross-border listings like Dangote's let investors in one country buy into companies in another. Watch the Nairobi and Lagos exchanges for more.</p></div>
<div class="block"><h3>Private equity</h3><p>Development lenders are backing funds that invest in consumer goods, healthcare, education, fintech and agriculture across Kenya, Nigeria and Côte d'Ivoire.</p></div>
<div class="block"><h3>Digital infrastructure and venture</h3><p>Fiber and data center money, like WIOCC's, and new startup funds such as LoftyInc's, point to growing demand for digital services and the businesses built on them.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Rising inflation in Kenya and pressure on small banks are reminders to check currency, interest-rate and counterparty risk before investing.</p></div>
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
