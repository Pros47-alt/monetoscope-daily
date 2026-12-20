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

rows = [("S&amp;P 500", "7,301.33", "+1.46%"), ("Dow 30", "49,574.63", "+1.23%"),
        ("Nasdaq Composite", "24,888.18", "+1.92%"), ("Russell 2000", "2,687.17", "+0.72%"),
        ("VIX (volatility)", "17.39", "−2.99 pts"), ("2-year Treasury yield (Newsquawk, settlement)", "4.813%", "−0.4 bp"),
        ("10-year Treasury yield (Newsquawk, settlement)", "4.975%", "−1.4 bp"), ("30-year Treasury yield (Newsquawk, settlement)", "5.369%", "−0.4 bp"),
        ("US dollar index (late Friday)", "about 106.1", "Slightly higher"),
        ("Bitcoin (Sunday, 24-hour change)", "$46,212", "−2.32%"),
        ("Ether (Sunday, 24-hour change)", "$1,525.83", "−2.42%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, 5:26 a.m. ET quote)", "level not given", "−0.23%"),
                ("E-mini Nasdaq 100 (CME, 5:26 a.m. ET quote)", "level not given", "−0.51%"),
                ("E-mini Dow (CBOT, 5:26 a.m. ET quote)", "level not given", "−0.03%"),
                ("E-mini Russell 2000 (CME, 5:26 a.m. ET quote)", "level not given", "−0.28%"),
                ("10-year Treasury note (CBOT, Mar 2027, settlement)", "106-06+", "−1+ tick"),
                ("WTI crude oil (NYMEX, Jan 2027, settlement)", "$81.25", "−$0.26 (−0.32%)"),
                ("WTI crude oil (NYMEX, Feb 2027, settlement)", "$80.69", "−$0.22"),
                ("Brent crude oil (ICE, Feb 2027, settlement)", "$90.02", "+$0.36 (+0.40%)"),
                ("Brent crude oil (ICE, Mar 2027, settlement)", "$87.80", "+$0.09"),
                ("Gold (COMEX futures, late quote)", "$3,669.30", "−1.7%"),
                ("Silver (latest quote)", "$42.89", "−1.08%"),
                ("Copper (latest quote)", "$5.40/lb", "−0.21%"),
                ("Natural gas (US, latest quote)", "$3.571", "−1.00%")]
futures_note = ("Futures markets are closed for the weekend; these are the last session's figures, for Friday, December 18, the quarterly quad-witching expiry, when the December E-mini contracts settled on Friday's opening prices. "
                "The E-mini S&amp;P 500, Nasdaq 100, Dow and Russell 2000 changes are overnight quotes at 5:26 a.m. ET (Alertsify), which gave no price levels; stocks then rallied, so these do not reflect the close. "
                "The 10-year T-note (H7), WTI February (G7) and Brent March (H7) are Newsquawk settlements. WTI January and Brent February are settlements reported by The Circuitry; the January WTI contract expires on Monday. "
                "Gold is The Company Chronicle's late futures quote, with no contract month given; Trading Economics had spot gold at $3,654.53 (−1.06%). Silver, copper and natural gas are Trading Economics' latest quotes for the day, with no exchange or time given. "
                "We could not source closing levels for any E-mini contract, or agricultural futures (corn, wheat, soybeans, coffee, cocoa) for Friday. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Sunday, December 20, 2026 · markets closed for the weekend</span><span class="badge badge--closed">Weekend edition: Friday's closing figures, with crypto and the week ahead refreshed on Sunday. Friday: the S&amp;P 500 rises 1.5% for a third straight gain and 3.3% for the week despite Micron's 6% drop; the Bank of Japan hikes to 1.5%, its highest since 1995</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Friday's close</h2></div>
<p class="notice">Stock, bond, currency and futures markets are closed for the weekend, so these are Friday, December 18 closes unless a time is given; only the crypto rows were updated on Sunday. Stock index closes and the VIX are from The Company Chronicle; The Motley Fool and Le Private Banker match. The VIX change is measured from Thursday's 20.38 close. Treasury yields are Newsquawk's settlement readings; its changes are measured from its own Thursday reference, which differs slightly from the Thursday settlements in our previous edition, so the 10-year shows a small fall at the same 4.975% level. The Company Chronicle had the 10-year at 4.98% and the 2-year at 4.81%. The dollar index is The Company Chronicle's approximate late level; Newsquawk says it rose from an overnight low of 105.81 to 106.327, against Thursday's 106.04 (BabyPips). Bitcoin and ether are News Today World's Sunday readings with their 24-hour changes, measured from Binance prices (no clock time given); The Crypto Basic had bitcoin around $46,723 and ether at $1,542 on Sunday afternoon, so the moves are small either way. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Stocks rose for a third day on quad-witching Friday. The S&amp;P 500 gained 1.46% (104.73 points) to 7,301.33, the Dow 600.84 points (1.23%) to 49,574.63, the Nasdaq Composite 1.92% to 24,888.18 and the Russell 2000 0.72% to 2,687.17 (The Company Chronicle, Le Private Banker). For the week the S&amp;P 500 rose 3.33% and the Nasdaq 5.51%; the S&amp;P 500's 5.9% three-day climb from Tuesday's low was its best since April 2025, though it is still about 6.6% below its October 6 peak (Le Private Banker). Volume was heavy at 26.99 billion shares.</li>
<li>Micron fell 6.2% to $806.37 despite record results, as analysts pointed to a smaller beat than in past quarters and cautious comments on NAND and consumer demand (The Company Chronicle, Newsquawk). Chips still held up: the Philadelphia semiconductor index edged up 0.14% after a 15.2% two-day jump, and Nvidia rose 2.5% to $141.22 (The Company Chronicle).</li>
<li>Cybersecurity stocks jumped, with CrowdStrike and Fortinet up 5.8% each and Palo Alto Networks 4.6%. Darden rose 6.0% after quarterly sales grew 6.0% to $3.29 billion, and Carnival gained 6.5%; Nike fell 6.7% after revenue dropped 11% and earnings missed forecasts (Le Private Banker, Alertsify). Cannabis stocks fell after a DEA judge recommended against moving marijuana to Schedule III (Newsquawk).</li>
<li>The final University of Michigan consumer sentiment reading for December was revised up to 56.4 from 55.7, with one-year inflation expectations unchanged at 3.5% (Newsquawk).</li>
<li>Sectors: all 11 rose. Energy (+2.37%), consumer discretionary (+2.1%) and technology (+1.78%) led; real estate (+0.13%), health care (+0.14%) and utilities (+0.62%) gained least (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Bitcoin gave back part of Saturday's short-squeeze jump on Sunday. It briefly rose above $47,000 before slipping below $46,000 (The Crypto Basic), and was at $46,212, down 2.32% over 24 hours, within a range of $45,900 to $47,453; ether was at $1,525.83, down 2.42% (News Today World). About $279 million of crypto positions were liquidated over 24 hours, $182 million of them bets on rising prices, according to CoinGlass data cited by The Crypto Basic.</li>
<li>Sentiment stays weak: the Fear and Greed index read 13, "extreme fear," up from 12 (News Today World). Bitcoin is still down about 46% this year (Bitcoin.com News).</li>
<li>Other stories: 23 bitcoin addresses untouched since March 2018 moved about 23,000 BTC, worth about $1.07 billion, to a single address, for reasons unknown; crypto lender YouHodler confirmed a cyberattack and suspended services; and the US Senate confirmed four SEC and CFTC commissioners by 50 to 47 (The Crypto Basic).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil was mixed on the day but rose about 6% over the week after tanker attacks in the Gulf and an unexpected drop in US crude stocks. Brent's February contract settled 36 cents higher at $90.02, up 6.19% for the week, and WTI's January contract 26 cents lower at $81.25, up 5.25% for the week (The Circuitry). Forecasts of a 2027 supply surplus capped the rally. US drillers added four oil rigs, to 476 (Newsquawk).</li>
<li>Metals gave back part of Thursday's jump as the dollar firmed: gold futures fell 1.7% to $3,669.30 (The Company Chronicle), silver 1.08% to $42.89 and copper 0.21% to $5.40 a pound (Trading Economics). US natural gas eased 1.00% to $3.571 (Trading Economics).</li>
<li>Stock index futures pointed lower overnight after Micron's report, with Nasdaq 100 E-minis down 0.51% and S&amp;P 500 E-minis down 0.23% at 5:26 a.m. ET, before cash stocks turned higher. December E-mini and morning-settled S&amp;P 500 index options expired on Friday's opening prices, with more than $9 trillion of securities underlying expiring options (Alertsify). The March 10-year T-note future settled at 106-06+ (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, fell for a third day to 17.39, its lowest close since November 4 and down from 25.40 on Tuesday (Le Private Banker).</li>
<li>Futures price about 21 basis points of Fed tightening in January and about 39 by March (Newsquawk). New York Fed President John Williams said policy needs to be more restrictive (Newsquawk).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe extended Thursday's rebound as quad-witching flows and a strong US session helped: Germany's DAX rose 1.21% to 25,479, France's CAC 40 0.99% to 8,154, the Euro Stoxx 50 1.12% to 6,119 and the FTSE 100 0.84% to 10,685 (Newsquawk). Energy, telecoms and banks led in the morning, and UK retail sales rose 0.3% in November against an expected fall. Novo Nordisk rose after US approval of its CagriSema obesity treatment, while Stellantis fell 5.2% in the morning on a JPMorgan downgrade (Newsquawk). We could not source a STOXX 600 close.</li>
<li>Asia mostly rose on AI-related buying: Japan's Nikkei gained 1.2%, Hong Kong's Hang Seng 0.6% and the Shanghai Composite 0.1%, while South Korea's Kospi slipped 0.1% (Squawk News). India's Nifty 50 rose 0.58% to 25,808, ending a three-day losing streak, led by state-owned banks after reports that their foreign investment limit may rise to 49% (Upstox). We could not source an ASX 200 close.</li>
<li>Central banks: the Bank of Japan raised its policy rate by a quarter point to 1.50%, its highest since 1995, in a 7-2 vote, but gave no guidance on timing; markets price about a 60% chance of another hike in March (Newsquawk, Alertsify, Trading Economics). ECB policymaker Peter Kazimir said the ECB is "not yet at the end of the road" on inflation, and the Bank of England's Catherine Mann said a tighter stance is warranted (Newsquawk).</li>
<li>Africa: Egypt's central bank held its overnight deposit rate at 20% on Thursday, after urban inflation rose to 14.3% in November (Daily News Egypt). On Thursday, South Africa's JSE Top 40 closed at 100,048 (+0.52%), Nigeria's NGX 30 rose 0.60%, Kenya's NSE 20 0.20%, and Ghana's GSE index fell 2.15% (The Rio Times). On Friday, Nigeria's All-Share index fell 0.28% to 225,814.93, led by a 10% drop in Aradel Holdings (Nairametrics).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar rose on quad witching, with the dollar index climbing from an overnight low of 105.81 to 106.327 (Newsquawk) and ending around 106.1 (The Company Chronicle). The yen weakened after the Bank of Japan gave no hint on its next move: the dollar rebounded from 160.79 to 161.70 yen. The euro slipped from 1.0746 early in the day to 1.0684, and the pound held between $1.2773 and $1.2818 in European trading (Newsquawk).</li>
<li>South Africa's rand weakened about 0.35% to 17.72 per dollar on Friday, near its weakest level since September 2025 (Trading Economics). Nigeria's naira was quoted at ₦1,379 per dollar on the official market on Thursday (The Rio Times), after closing at ₦1,405 on Tuesday, with parallel-market dealers selling at ₦1,535 (Legit.ng). See the African currencies tab on the live board for the shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields eased slightly after Thursday's jump: the 2-year was 4.813%, the 10-year 4.975% and the 30-year 5.369% at settlement, each down 0.4 to 1.4 basis points (Newsquawk). The 10-year is still up from 4.88% a week ago (Le Private Banker). Next week the Treasury sells $13 billion of 20-year bonds on Monday and $24 billion of 5-year TIPS on Tuesday (Newsquawk).</li>
<li>Germany's 10-year Bund yield was little changed at 3.18% after Thursday's ECB-driven jump, and the UK 10-year gilt yield eased to about 5.02%. Japan's 10-year yield rose toward 2.70% after the BoJ hike, a second straight daily gain (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>The iShares Cybersecurity and Tech ETF (CIBR) rose 4.3% to $116.36 as security software stocks rallied (The Company Chronicle).</li>
<li>US spot bitcoin ETFs lost a net $902.4 million in the week to Friday despite a $12.6 million inflow on Friday, and $7.55 billion so far this year; BlackRock's IBIT lost $433.2 million on the week and Fidelity's FBTC $394.7 million. Spot ether ETFs took in $47.7 million on the week, ending an 11-week outflow streak (News Today World, citing SoSoValue).</li>
<li>Friday was the last session for index funds tracking the Nasdaq 100 to rebalance before its annual reshuffle takes effect on Monday, December 21: Anthropic, GM, Hilton, Kimberly-Clark and Medline join, and Alnylam, CoreWeave, DexCom, Microchip and Old Dominion leave (Alertsify).</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>A Christmas-shortened week. Monday, December 21: the Nasdaq 100 changes take effect before the open (Anthropic, GM, Hilton, Kimberly-Clark and Medline join) and the Treasury sells $13 billion of 20-year bonds. Tuesday, December 22: Paychex results before the open, and 5-year TIPS and 2-year floating-rate note auctions (MLQ.ai, Newsquawk).</li>
<li>Wednesday, December 23 at 8:30 a.m. ET: the third estimate of third-quarter GDP (the second estimate was 4.3% annualized), November personal income and PCE inflation (October: 3.8% headline, 3.3% core) and durable goods orders, then new home sales at 10:00 a.m. (MLQ.ai). Trading Economics expects the PCE price index flat on the month and core up 0.2%, with durable goods orders down 0.5%.</li>
<li>Thursday, December 24: US stocks close early at 1:00 p.m. ET and bonds at 2:00 p.m.; London has a half day. Friday, December 25: US and UK markets are closed for Christmas, and London stays closed on Monday, December 28 (MLQ.ai).</li>
<li>Abroad: UK final third-quarter GDP (expected 0.7%), China's loan prime rates (expected unchanged at 3% and 3.5%), minutes of the Bank of Japan's October meeting and the RBA's December meeting, Tokyo inflation, and a Bank of Thailand decision (Trading Economics). Africa: Botswana's third-quarter GDP on December 23 and Zambia's December inflation on December 24 (The Rio Times).</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://thecompanychronicle.com/story/stocks-close-nasdaq-up-1-9-percent-sp500-3-3-percent-week-micron-falls-6-2-percent-december-18-2026">The Company Chronicle, Stocks close higher a third day: Nasdaq up 1.9%, S&amp;P 500 gains 3.3% on the week, Dec. 18, 2026</a></li>
<li><a href="https://leprivatebanker.com/2026/12/18/sp-500-extends-rally-to-a-third-day-with-its-best-three-day-gain-since-april-2025-as-micron-drops-6-2/">Le Private Banker, S&amp;P 500 extends rally to a third day with its best three-day gain since April 2025, Dec. 18, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/us-market-wrap-stocks-continue-to-rebound-while-dollar-jumps-on-quad-witching">Newsquawk, US market wrap: stocks continue to rebound while dollar jumps on quad witching, Dec. 18, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/newsquawk-european-market-wrap---18th-december-2026">Newsquawk, European market wrap, Dec. 18, 2026</a></li>
<li><a href="https://www.newsquawk.com/headlines/market-analysis-european-bourses-marginally-extend-thursdays-rally-into-quad-witching-with-energy-and-telecoms-leading-nq-lags-as-microns-slump-weighs-on-chip-names">Newsquawk, European bourses extend Thursday's rally into quad witching, Dec. 18, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/18/stock-market-today-dec-18-micron-stock-finds-its-footing-after-post-earnings-plunge-despite-record-results/">The Motley Fool, Stock market today, Dec. 18: Micron after its post-earnings plunge</a></li>
<li><a href="https://alertsify.com/blog/daily-briefing-2026-12-18">Alertsify, Market briefing Dec. 18, 2026: chip rally, Micron, quad witching</a></li>
<li><a href="https://thecircuitry.to/article/brent-settles-at-9002-and-wti-at-8125-on-a-6-weekly-gain-mxtia3p6">The Circuitry, Brent settles at $90.02 and WTI at $81.25 on a 6% weekly gain, Dec. 18, 2026</a></li>
<li><a href="https://tradingeconomics.com/commodity/gold">Trading Economics, Gold, silver and copper prices, Dec. 18, 2026</a></li>
<li><a href="https://tradingeconomics.com/commodity/natural-gas">Trading Economics, US natural gas, Dec. 18, 2026</a></li>
<li><a href="https://newstodayworld.org/entertainment-news/2026/12/20/daily-crypto-news-december-20-2026/">News Today World, Bitcoin at $46,212 on a defensive Sunday, daily crypto news, Dec. 20, 2026</a></li>
<li><a href="https://thecryptobasic.com/2026/12/20/tcb-daily-edition-what-happened-in-crypto-on-december-20-2026/">The Crypto Basic, What happened in crypto on December 20, 2026</a></li>
<li><a href="https://news.bitcoin.com/market-updates/bitcoins-weekend-price-rally-above-47k-masks-mounting-christmas-selling-pressure/">Bitcoin.com News, Bitcoin's weekend rally above $47K masks mounting Christmas selling pressure, Dec. 19, 2026</a></li>
<li><a href="https://nairametrics.com/2026/12/18/nigerian-equities-lose-n605-billion-in-friday-sell-off-as-aradel-leads-market-downturn/">Nairametrics, Nigerian equities lose ₦605 billion in Friday sell-off, Dec. 18, 2026</a></li>
<li><a href="https://mlq.ai/news/week-ahead-pce-inflation-q3-gdp-and-paychex-in-a-christmas-shortened-week/">MLQ.ai, Week ahead: PCE inflation, Q3 GDP and Paychex in a Christmas-shortened week, Dec. 19, 2026</a></li>
<li><a href="https://tradingeconomics.com/articles/12182026183700.htm">Trading Economics, Week ahead, Dec. 21, 2026</a></li>
<li><a href="https://squawknews.com/news/1101673-asian-markets-close-nikkei-1-2-hang-seng-0-6-shanghai-0-1-kospi-0-1">Squawk News, Asian markets close, Dec. 18, 2026</a></li>
<li><a href="https://upstox.com/news/market-news/stocks/market-wrap-dec-18-nifty-50-snaps-3-day-losing-streak-sensex-ends-higher-bse-cipla-lead-pack-of-gainers/article-205296/">Upstox, Market wrap, Dec. 18, 2026: Nifty 50 snaps three-day losing streak</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield and BoJ decision, Dec. 18, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 18, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 18, 2026</a></li>
<li><a href="https://tradingeconomics.com/south-africa/currency">Trading Economics, South African rand, Dec. 18, 2026</a></li>
<li><a href="https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-17">BabyPips, Financial and forex market recap, Dec. 17, 2026</a></li>
<li><a href="https://legit.ng/business-economy/money/1747061-dollar-rises-highest-level-months-cbn-releases-naira-exchange-rate">Legit.ng, Dollar rises to highest level in 2026, CBN releases new exchange rates, Dec. 16, 2026</a></li>
<li><a href="https://www.riotimesonline.com/africa-intelligence-brief-thursday-december-17-2026/">The Rio Times, Africa intelligence brief, Dec. 17, 2026</a></li>
<li><a href="https://africa.dailynewsegypt.com/egypt-rate-decision-december/">Daily News Egypt, Egypt rate decision: central bank holds at 20%, Dec. 17, 2026</a></li>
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
 ('Dec 18, 2026', 'Pan-Africa', 'US-Africa Business Summit tallies $5.9 billion of deals, from Guinean power lines to a Sierra Leone gas terminal', "A US State Department fact sheet published on December 18 put the deals, investments and financing commitments announced at the 18th US-Africa Business Summit, held in Port Louis, Mauritius, on December 6 to 9, at $5.9 billion, $1.9 billion more than last year. They include a contract for Weldy Lamont to build transmission lines and substations in Guinea, backed by a $1 billion letter of interest from the US Export-Import Bank; binding heads of terms between Nant Power and Sierra Leone's government for a $300 million LNG import terminal; Absa Bank arranging up to $80 million for an Anzana Electric hydropower project supplying First Quantum's copper mines in Zambia; more than $8.3 million from the DFC and USTDA toward Buenassa Resources' copper and cobalt refinery in DR Congo; and an estimated $200 million Mauritius Africa Asia Cable from Google, Emtel and Mauritius Telecom.", "Why it matters: the list shows where US money is heading in Africa: power, gas and minerals processing tied to copper and cobalt. Letters of interest and heads of terms are early steps, though, so not all of the $5.9 billion is committed funding.", 'allAfrica (US State Department fact sheet)', 'https://allafrica.com/stories/202612180442.html'),
 ('Dec 18, 2026', 'Zimbabwe and South Africa', "Implats to take full control of Zimbabwe's Mimosa platinum mine for $220 million", "Impala Platinum (Implats) agreed on December 18 to buy Sibanye-Stillwater's 50% of Mimosa, a platinum mine on Zimbabwe's Great Dyke, for $220 million in cash, according to notices on the JSE. The two companies each own half of the Mauritius-registered holding company, and Implats' refining arm already buys all of Mimosa's concentrate. The deal lifts Implats' managed output by about 123,000 ounces to about 245,000 ounces a year of 6E concentrate. It needs regulatory approvals and is expected to close in the second quarter of 2027. Sibanye called Mimosa a mature, non-operated asset and said the sale supports lower debt; it noted the mine needs investment in its North Hill project. Sibanye keeps half of Mimosa's dividends for its financial year to June 2027.", 'Why it matters: it is one of the larger mining deals in Zimbabwe this year and concentrates the mine under one owner that must fund the next phase; investors in Implats get more Zimbabwean exposure, with the country risk that comes with it.', 'The Rio Times', 'https://www.riotimesonline.com/implats-buys-rest-of-mimosa-zimbabwe-platinum-mine/'),
  ('Dec 18, 2026', 'DR Congo', 'IMF releases about $755 million to DR Congo as Ebola and conflict weigh on the economy', "The IMF board approved nearly $755 million for the Democratic Republic of Congo on December 18 after reviewing its two programmes: $489.3 million under the Extended Credit Facility and $265.7 million under the climate-focused Resilience and Sustainability Facility. The IMF also added about 399.75 million SDRs to support the response to the Bundibugyo Ebola outbreak, which the health ministry says had caused 13,493 confirmed cases and 6,767 deaths by December 17. The IMF expects growth above 5% in 2026 and over the medium term, with inflation slightly above 9% at year-end on higher oil and food prices, and rates the country's debt risk as moderate. All June 2026 targets were met, and it urged tighter control of public spending and more domestic revenue.", "Why it matters: the money props up reserves and the budget of Africa's largest copper and cobalt producer at a hard moment; for investors in its mining sector, staying on track with the IMF is a key signal of macro stability, while the epidemic and the conflict in the east remain the main risks.", 'AFREEQUE', 'https://afreeque.com/en/news/imf-releases-755-million-dollars-for-dr-congo'),
 ('Dec 16, 2026', 'Ethiopia', "Moody's lifts Ethiopia two notches after its Eurobond swap wins 98% backing", "Moody's raised Ethiopia's foreign-currency rating on December 16 by two notches, from Caa3 to Caa1, with a positive outlook, and its local-currency rating to Caa1 from Caa2. It cited the end of the last major part of Ethiopia's external debt restructuring, foreign-exchange reserves of about $7 billion in July 2026, up from $0.4 billion in September 2023, and revenue rising to 8.5% of GDP. Two days earlier, holders of 98.46% of the defaulted $1 billion Eurobond accepted the exchange: each $1,000 of the old 6.625% bond becomes $880 of new notes paying 6.15%, plus about $89.77 in cash and a small consent fee, with settlement due on December 18. Moody's expects interest payments to rise to about 17% of revenue by fiscal 2028, from 8% in fiscal 2025.", "Why it matters: the upgrade is the first reward for ending a three-year default and could help Ethiopia return to international markets in time, but Caa1 is still deep in junk territory and the government's narrow tax base remains the main weakness.", 'The Rio Times', 'https://www.riotimesonline.com/ethiopia-moodys-upgrade-caa1-december-2026/'),
 ('Dec 16, 2026', 'Kenya', 'Kenya offers Sh70 billion of long-dated bonds paying up to 12.9%', "The Central Bank of Kenya is selling Sh70 billion of three reopened fixed-rate Treasury bonds for budget support: a 2019 20-year bond paying 12.873% that matures in 2039, a 2019 15-year bond paying 12.857% that matures in 2034, and a 2026 30-year bond paying 12.5% that matures in 2056. The sale opened on December 15 and bids close at 10 a.m. on January 6, 2027, with settlement on January 11. Individuals can bid non-competitively from Sh50,000, up to Sh50 million, through a DhowCSD account.", "Why it matters: it is an accessible way for Kenyan savers to lock in coupons near 12.9% for seven to 30 years; the trade-off is shilling risk for foreign investors and the long time the money is tied up.", 'Bizna Kenya', 'https://biznakenya.com/cbk-opens-sh70-billion-treasury-bonds/'),
 ('Dec 16, 2026', 'Nigeria', "Nigeria's inflation eases to 13.92%, but a December bond sale falls short and borrowing costs climb", "Headline inflation slowed to 13.92% a year in November from 14.06% in October, the lowest this year, the statistics office said on December 15, though prices rose 1.10% in the month, up from 0.43% in October, and food inflation was 17.94% (Legit.ng). Nigeria's Debt Management Office offered ₦2 trillion of bonds on December 14 but received only ₦1.28 trillion of bids, a cover of 0.64 times and the weakest of its twelve auctions this year, and sold ₦1.18 trillion, about 59% of the offer. Accepted yields ranged from 17.35% to 17.65%, up 0.46 to 0.66 percentage points from November (The Rio Times). Separately, the average yield on Nigeria's dollar Eurobonds rose 11 basis points in a week to 7.93%, according to an AIICO Capital update reported on December 16, as the Fed's December 9 hike weighed on demand. The 2026 budget deficit is ₦31.45 trillion, with ₦29.19 trillion to be borrowed.", "Why it matters: higher yields mean better returns for new buyers of Nigerian bonds, but they raise the government's financing bill, and a weak auction suggests investors want still higher rates while the Central Bank of Nigeria holds its policy rate at 23%.", 'The Rio Times', 'https://www.riotimesonline.com/nigeria-december-2026-bond-auction-misses-target'),
 ('Dec 16, 2026', 'Nigeria', 'AfDB approves $400 million to bring solar power to 7.5 million Nigerians', "The African Development Bank's board approved a $400 million loan on December 15, announced the next day, as the first Nigerian phase of its Desert to Power solar programme for the Sahel. It will fund interconnected solar mini-grids alongside the national grid, standalone systems for remote communities and solar hybrid systems for selected hospitals and universities, reaching about 7.5 million people, including more than 1.5 million households and 250,000 small businesses. The bank expects 350,000 direct and indirect jobs. It uses performance-linked subsidies to attract private developers and expects about $450 million of private and local-currency capital, though that is not yet committed. Terms were not disclosed.", "Why it matters: unreliable power is one of the biggest costs for Nigerian businesses; the project creates openings for mini-grid developers, equipment suppliers and local lenders, if the private co-investment materialises.", 'The Rio Times', 'https://www.riotimesonline.com/afdb-400-million-nigeria-electricity-desert-to-power-2026'),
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
<div class="dateline"><span class="meta">Updated Sunday, December 20, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Moody's raised Ethiopia two notches to Caa1 after 98.46% of bondholders backed its Eurobond swap. Kenya is selling Sh70 billion of 15- to 30-year bonds with coupons of up to 12.873%, with bids due January 6. Nigeria's inflation eased to 13.92%, but its December bond sale drew bids for only 64% of the ₦2 trillion offered, at yields of up to 17.65%. Egypt held its deposit rate at 20%. The IMF released about $755 million to DR Congo, which it expects to grow more than 5% this year with inflation a little above 9%.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>On Thursday the JSE Top 40 closed at 100,048 (+0.52%), Kenya's NSE 20 rose 0.20% and Ghana's GSE index fell 2.15%. On Friday Nigeria's All-Share index slipped 0.28% to 225,814.93 as Aradel Holdings fell 10%, wiping about ₦605 billion off market value (Nairametrics). Implats' $220 million cash purchase of the other half of Mimosa adds Zimbabwean platinum exposure for JSE investors.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>The US-Africa Business Summit's $5.9 billion of deals centre on power, gas and minerals: transmission lines in Guinea, an LNG terminal in Sierra Leone, hydropower for Zambia's copper mines and a copper-cobalt refinery in DR Congo. Implats takes full control of Mimosa, and the AfDB's $400 million Desert to Power loan opens Nigeria's solar mini-grid market to private developers.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>Brent is back near $90 after a 6% weekly gain on Gulf tanker attacks, which helps exporters such as Nigeria but raises import bills elsewhere. The rand is near its weakest since September 2025 at about 17.72 per dollar, and the naira trades at about ₦1,380 to ₦1,405 officially and ₦1,535 on the parallel market. Rising US, European and Japanese rates push up refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
