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

rows = [("S&amp;P 500", "7,418.97", "−0.16%"), ("Dow 30", "50,481.92", "−0.11%"),
        ("Nasdaq Composite", "25,090.63", "−0.38%"), ("Russell 2000", "2,692.19", "−0.34%"),
        ("VIX (volatility)", "15.44", "+0.61 pts"), ("2-year Treasury yield", "4.85%", "−0.4 bp"),
        ("10-year Treasury yield", "5.03%", "unchanged"), ("30-year Treasury yield", "5.43%", "−0.2 bp"),
        ("US dollar index (midday reading)", "106.45", "+0.3%"),
        ("Bitcoin (Mon, Dec 28, about 4:56 p.m. ET)", "$48,644", "−1.9%"),
        ("Ether (Mon, Dec 28, 09:20 UTC, 24-hour change)", "$1,532", "−4.0%")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, Mar 2027, overnight)", "7,483.75", "+0.1%"),
                ("E-mini Nasdaq 100 (CME, Mar 2027, overnight)", "28,217.50", "+0.1%"),
                ("E-mini Dow (CBOT, Mar 2027)", "not available", ""),
                ("E-mini Russell 2000 (CME, Mar 2027, overnight)", "2,712.7", "0.0%"),
                ("WTI crude oil (NYMEX, front month, settlement)", "$79.89", "−$1.04 (−1.3%)"),
                ("Brent crude oil (ICE, front month, settlement)", "$90.15", "−$0.65 (−0.7%)"),
                ("Gold (COMEX, settlement)", "$3,588.20", "−1.18%"),
                ("Silver (late quote)", "$41.86", "−$0.88 (−2.07%)"),
                ("Copper (late quote)", "$5.482/lb", "−$0.032 (−0.57%)"),
                ("Natural gas (NYMEX, Jan 2027, settlement)", "$2.987/MMBtu", "−$0.457 (−13.3%)"),
                ("10-year Treasury note (CBOT)", "not available", "")]
futures_note = ("These are Monday, December 28 figures. The E-mini S&amp;P 500, Nasdaq 100 and Russell 2000 prices are March 2027 contracts quoted at 6:41 p.m. ET Monday in the overnight session by Raspberry Trades, with changes measured from Monday's settlement; they are not settlements, and the source says prices may be delayed. Earlier, at 6:54 a.m. ET, the March E-mini Nasdaq 100 was down 1.03% and the E-mini S&amp;P 500 0.55% (InsiderFinance). "
                "WTI and Brent are front-month settlements reported by CNBC (via The Boston Report); the changes match Thursday's February-contract settlements of $80.93 and $90.80. The AP put Brent at $87.88, so sources differ, and we use CNBC's figure. "
                "Gold is the COMEX settlement reported by GoldSeek, which does not name the contract month. Silver and copper are late-session quotes from investingLive's US wrap, with no contract or exact time given. Natural gas is the January 2027 NYMEX settlement reported by Energy Intelligence; that contract expires on December 29. "
                "We could not source a post-close price for the E-mini Dow or a price for the 10-year T-note future. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Monday, December 28, 2026 · First session after Christmas · closing figures, updated after the US close</span><span class="badge badge--closed">Stocks slipped after the US strike on Cuba and new AI chip export curbs: the S&amp;P 500 fell 0.16% to 7,419 and the Nasdaq 0.38%; natural gas plunged 13% and bitcoin fell below $49,000</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Monday's close</h2></div>
<p class="notice">Figures are Monday, December 28 closes unless a time is given. Stock index closes are from the Associated Press table on Yahoo Finance; the Motley Fool and investingLive match them, and investingLive gives the Russell 2000's percentage change. The VIX close and its change are TheStreet's, measured from Thursday's 14.83; our Thursday table showed 14.86 from another source, so treat the change as approximate. Treasury yields are investingLive's closing readings, with changes in basis points; TheStreet and The Boston Report also had the 10-year at 5.03% to 5.04%. The dollar index is TheStreet's midday reading, with its gain on the day; no closing level was available. Bitcoin is the Motley Fool's quote at the time of its 4:56 p.m. ET report; investingLive had $48,650 (−1.22%) and Unusual Whales said bitcoin dipped below $48,000 during the day. Ether is Crypto Times' 09:20 UTC CoinGecko reading, the latest we could source. Crypto trades around the clock, so check the live board for the latest.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Stocks slipped in the first session after Christmas. The S&amp;P 500 fell 11.96 points (0.16%) to 7,418.97, the Dow 57.23 points (0.11%) to 50,481.92, the Nasdaq Composite 96.52 points (0.38%) to 25,090.63 and the Russell 2000 9.20 points (0.34%) to 2,692.19 (AP via Yahoo Finance, investingLive). The S&amp;P 500 is up 8.4% for 2026 (AP). Two weekend events weighed on tech: US strikes on military sites in Havana, the first attack on Cuba since 1961, and President Trump's decision to let a bill tightening exports of advanced AI chips to China become law without his signature (Motley Fool, The Boston Report). Nasdaq 100 futures were down about 1% before the open, but losses narrowed through the day (InsiderFinance, TheStreet).</li>
<li>Chip stocks reversed: the Philadelphia semiconductor index opened down 1.7% and closed up 0.8%, with ASML up 4.3%, Lam Research 3.8% and KLA 2.3%; Micron fell 1.8% and Nvidia was flat (TheStreet). Rare-earth producers jumped on the chance that China retaliates by limiting minerals: USA Rare Earth rose 13% and Critical Metals 19% (TheStreet, Motley Fool). Discount retailers held up, with Dollar Tree up 4.3% and Dollar General 3.5%; Moderna fell 6.4%, and gas producers Expand Energy (−4.4%) and EQT (−3.6%) dropped with natural gas (Unusual Whales). Strategy fell 3.5% after pausing its bitcoin buying, Tesla fell 2% and Alphabet and Meta about 1% (Motley Fool, TheStreet).</li>
<li>Data: the US goods trade deficit widened to $162.7 billion, against an expected $147.2 billion, and the Dallas Fed manufacturing index fell to −1.9 from 6.8 (investingLive). The Treasury sold 2-year notes at 4.864% and 5-year notes at 4.888% (TheStreet).</li>
<li>Sectors: energy led the 11 S&amp;P 500 sectors, up about 0.4% to 0.5%, followed by consumer staples and materials; communication services lagged, down about 1%, along with consumer discretionary (TheStreet, Unusual Whales). The Motley Fool named utilities as the weakest sector, so sources differ on the bottom spot. Breadth was even: 245 S&amp;P 500 stocks rose and 252 fell (TheStreet).</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Crypto fell with tech. Bitcoin was at $48,644 late on Monday, down 1.9% (Motley Fool), after dipping to an intraday low of $47,729 (Crypto Times). Ether fell 4.0% to $1,532 by 09:20 UTC (Crypto Times, CoinGecko). Total crypto market value fell 5.5% in 24 hours to $1.75 trillion by 08:21 UTC (Top100CEX). About $142 million of bitcoin positions and $70 million of ether positions were liquidated over 24 hours, mostly bets on higher prices (Crypto Times, CoinGlass).</li>
<li>Strategy, the biggest corporate holder, paused its bitcoin buying after eight straight weeks and instead used share-sale money to buy back $243 million of its preferred stock; it holds about 855,000 BTC at an average cost of about $75,300, leaving it with roughly $23 billion of unrealised losses (Bloomberg via Yahoo Finance).</li>
<li>Sentiment is weak: the Fear and Greed Index fell to 13, "extreme fear", from 16 (Top100CEX). About one billion XRP unlock from Ripple's escrow on January 1 (CryptoTicker).</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil briefly spiked after the Cuba strike and then fell, since Cuba is not a major oil supplier and has imported no crude since March, according to Kpler (GV Wire). Brent settled 65 cents lower at $90.15 and WTI $1.04 lower at $79.89 (CNBC via The Boston Report). Traders weighed hopes of US-Iran talks against tanker attacks near the Strait of Hormuz; US Strategic Petroleum Reserve stocks fell to 255.7 million barrels, the lowest since records began in 1982 (GV Wire).</li>
<li>US natural gas futures crashed: the January contract settled at $2.987 per million BTU, down 45.7 cents or 13.3%, the biggest one-day drop in 10 months, as warmer forecasts removed the winter premium and output stayed near a record 117 Bcf a day (Energy Intelligence).</li>
<li>Gold settled 1.18% lower at $3,588.20 (GoldSeek) as the dollar firmed; silver fell 2.07% to about $41.86 and copper 0.57% to about $5.48 a pound (investingLive).</li>
<li>Stock index futures opened the week lower but recovered: after the close, the March E-mini S&amp;P 500 was at 7,483.75 and the E-mini Nasdaq 100 at 28,217.50 in overnight trade, both up 0.1% on Monday's settlement (Raspberry Trades).</li>
<li>Agriculture: we found no notable crop news today.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX rose to 15.44 from 14.83, after touching 17.29 during the morning selloff (TheStreet).</li>
<li>Markets still price another Fed rate rise early in 2027 after the December 9 hike; minutes of that meeting come out on Wednesday, December 30, at 2 p.m. ET (BusinessDay, Kalkine).</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe rose despite the tech worries, helped by energy and defence stocks. The STOXX 600 gained 0.44%, Germany's DAX 0.57% and France's CAC 40 0.23%; London was closed for the Boxing Day holiday (Reuters via Yahoo Finance). Rheinmetall rose 3.7% and Commerzbank about 2.3%, while Stellantis fell 2.5%; ASML was the STOXX 600's worst stock in the morning, down 1.7%, though its US-listed shares closed up 4.3% (Reuters via Yahoo Finance, Business Recorder, TheStreet).</li>
<li>Asia fell on the chip curbs. South Korea's Kospi dropped 2.1% to 5,139.09, dragged by Samsung Electronics and SK Hynix; Hong Kong's Hang Seng lost 1.4% to 22,383.55, Japan's Nikkei 0.5% to 59,947.27 and the Shanghai Composite 0.1% to 3,553.67 (Kalkine). India bucked the trend: the Nifty 50 rose 0.44% to 25,390.65 and the Sensex 0.41% to 82,519.08 after recovering from an early low (Marketcalls). Australian markets were closed for a holiday (Kalkine).</li>
<li>Central banks: the Bank of Japan's summary of its December meeting, when it raised rates to 1.5% by a 7-2 vote, leaned towards more tightening but set no timetable; one member warned of the danger of waiting while the yen weakens (FXStreet). In South Africa, Nedbank expects the Reserve Bank to raise rates on January 28 after inflation rose to 5.4% in November (BusinessDay). We found no new Fed, ECB, BoE, CBN or CBK decisions.</li>
<li>Africa: the IMF approved a three-year, $2 billion programme for Senegal, which is seeking about $6.55 billion of debt relief (Ahram Online). President Trump said he would ban money transfers from the US to Somalia, where remittances equal about a quarter of GDP (AFREEQUE).</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar firmed about 0.3%, with the dollar index near 106.45 at midday (TheStreet). The yen weakened to 162.72 per dollar after touching 162.90, raising the risk that Japan steps in to support it; the euro fell to 1.0666 and the pound to 1.2767 (investingLive, Kalkine).</li>
<li>South Africa's rand was at R17.78 per dollar on Monday morning (ByteWire News), near its weakest close of the year, R17.81 on December 22 (BusinessDay). Nigeria's official market reopens on December 29 after closing at ₦1,396.50 per dollar on December 24; parallel-market quotes averaged about ₦1,468 (Vanguard). Over 2026 to mid-December, Kenya's shilling lost 0.95% against the dollar, trading near Ksh130, while Ghana's cedi lost 11.63% and the Egyptian pound 11.66% (Bloomberg data via Kenyans.co.ke).</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields barely moved: the 2-year ended at 4.85%, the 10-year at 5.03% and the 30-year at 5.43% (investingLive).</li>
<li>Germany's 10-year Bund yield was 3.26%, the UK 10-year gilt 5.03% (London was closed) and Japan's 10-year yield 2.73% (Trading Economics).</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>The SPDR S&amp;P 500 ETF (SPY) fell 0.2% to $738.58 and the Invesco QQQ 0.3% to $678.67; the SPDR Dow (DIA) slipped 0.1% and the iShares Russell 2000 (IWM) 0.3% (Unusual Whales).</li>
<li>US spot bitcoin ETFs are on course for their first year of net withdrawals: $7.45 billion left them in 2026 up to December 24, even after a $281.7 million inflow on Christmas Eve; spot ether funds lost $1.71 billion (CoinReporter, citing Farside Investors). Monday's flows were not yet published.</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Tuesday, December 29: $44 billion of 7-year notes and S&amp;P/Case-Shiller house prices (Kalkine); the January natural gas contract expires (TokenPost); Nigeria's official currency market reopens (Vanguard).</li>
<li>Wednesday, December 30: minutes of the Fed's December meeting at 2 p.m. ET and the Chicago PMI. Thursday, December 31: the last trading day of 2026, with weekly jobless claims (Kalkine, FXStreet). Markets close on January 1 (Thrive in Markets).</li>
<li>Abroad: China's official PMIs, with manufacturing expected at 49.4 and services at 49.7; Spain's December inflation; and South Korea's trade data (Trading Economics). The Fed's next rate decision is on January 27 (MarketAlleys).</li>
<li>Africa: on December 31, Zambia (forecast 6.2%, previous 6.4%), Uganda (7.2%) and Kenya (7.6%) publish December inflation and South Africa its November trade balance (The Rio Times). Nigeria's 10% free-float rule takes effect on January 4, Santam's last trading day is January 5, Oando's ₦203.8 billion rights issue closes on January 15 and Nigeria holds presidential elections on January 16 (Proshare, The Rio Times). The SARB decides on rates on January 28.</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-214251417.html">AP via Yahoo Finance, How major US stock indexes fared Monday 12/28/2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/28/stock-market-today-dec-28-stocks-slip-as-tensions-with-cuba-and-new-ai-chip-export-curbs-weigh-on-tech/">Motley Fool, Stock market today, Dec. 28, 2026</a></li>
<li><a href="https://pro.thestreet.com/stock-market-today/2026-12-28">TheStreet, Stock market today, Dec. 28, 2026</a></li>
<li><a href="https://thebostonreport.com/2026/12/28/stocks-oil-bonds-december-28-2026-cuba-strike">The Boston Report, Stocks slip, oil eases after US strike on Cuba, Dec. 28, 2026 (CNBC oil settlements)</a></li>
<li><a href="https://unusualwhales.com/news/stock-market-close-cuba-strike-chip-export-bill-2026-12-28">Unusual Whales, Stocks slip after US strike on Cuba, Dec. 28, 2026</a></li>
<li><a href="https://investinglive.com/news/investinglive-americas-fx-news-wrap-28-dec-us-stocks-fall-as-chip-concerns-temper-santa-claus-rally/">investingLive, Americas FX news wrap, Dec. 28, 2026</a></li>
<li><a href="https://www.insiderfinance.io/stock-futures">InsiderFinance, Stock futures (6:54 a.m. ET, Dec. 28, 2026)</a></li>
<li><a href="https://raspberrytrades.com/stock-market-today">Raspberry Trades, Stock market today (6:41 p.m. ET, Dec. 28, 2026)</a></li>
<li><a href="https://gvwire.com/2026/12/28/oil-prices-edge-lower-shaking-off-us-strike-on-cuba/">GV Wire (Reuters), Oil prices edge lower, shaking off US strike on Cuba, Dec. 28, 2026</a></li>
<li><a href="https://www.energyintel.com/000001a2-bd26-d558-a7f2-fd6629630000">Energy Intelligence, Nymex plunges 13%, settles below $3/MMBtu, Dec. 28, 2026</a></li>
<li><a href="https://www.tokenpost.com/news/investing/83194">TokenPost, US natural gas futures drop 14.6% as winter forecasts warm, Dec. 28, 2026</a></li>
<li><a href="https://goldseek.com/article/comex-gold-settles-118-lower-358820">GoldSeek, Comex gold settles 1.18% lower at $3,588.20, Dec. 28, 2026</a></li>
<li><a href="https://www.cryptotimes.io/2026/12/28/why-is-ethereum-price-down-trumps-china-chip-law-drags-eth-to-1532/">Crypto Times, Why is Ethereum price down?, Dec. 28, 2026</a></li>
<li><a href="https://www.top100cex.com/crypto-market-today">Top100CEX, Crypto market today, Dec. 28, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/crypto/articles/strategy-pauses-bitcoin-buying-repurchases-155328397.html">Bloomberg via Yahoo Finance, Strategy pauses bitcoin buying, Dec. 28, 2026</a></li>
<li><a href="https://www.coinreporter.io/2026/12/us-spot-bitcoin-etfs-first-annual-outflow-7-45-billion/">CoinReporter, US spot bitcoin ETFs head for first annual outflow, Dec. 27, 2026</a></li>
<li><a href="https://cryptoticker.io/en/crypto-market-december-26-2026/">CryptoTicker, Crypto market December 26, 2026 (XRP unlock)</a></li>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/european-stocks-close-higher-again-191828424.html">Reuters via Yahoo Finance, European stocks close higher again in thin trade, Dec. 28, 2026</a></li>
<li><a href="https://www.brecorder.com/news/40455634/european-shares-muted-as-energy-gains-offset-tech-losses">Business Recorder, European shares muted as energy gains offset tech losses, Dec. 28, 2026</a></li>
<li><a href="https://kalkine.com/news/general-news/why-did-asian-markets-fall-with-the-kospi-down-21-and-the-hang-seng-down-14-and-what-does-it-mean-for-ishares-msci-south-korea-etf-nysearcaewy">Kalkine, Why did Asian markets fall with the Kospi down 2.1%?, Dec. 28, 2026</a></li>
<li><a href="https://www.marketcalls.in/futures-and-options/post-market-report-28-december-2026.html">Marketcalls, Post-market report, Dec. 28, 2026</a></li>
<li><a href="https://www.fxstreet.com/news/japanese-yen-steadies-as-boj-summary-signals-split-risks-202612280146">FXStreet, Japanese yen steadies as BoJ summary signals split risks, Dec. 28, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany, UK and Japan 10-year yields, Dec. 28, 2026</a></li>
<li><a href="https://bytewire.news/south-africas-rand-traded-r17-78-against-united-states/">ByteWire News, Rand traded at R17.78 on Monday morning, Dec. 28, 2026</a></li>
<li><a href="https://www.businessday.co.za/markets/2026-12-24-rand-heads-into-christmas-near-its-weakest-level-this-year/">BusinessDay, Rand heads into Christmas near its weakest level this year, Dec. 24, 2026</a></li>
<li><a href="https://www.vanguardngr.com/2026/12/dollar-to-naira-exchange-rate-today-december-28-2026/">Vanguard, Dollar to naira exchange rate today, Dec. 28, 2026</a></li>
<li><a href="https://kenyans.co.ke/news/130315-kenyan-shilling-among-africas-best-performing-currencies-2026-new-report-reveals">Kenyans.co.ke, Kenyan shilling among Africa's best-performing currencies in 2026, Dec. 16, 2026</a></li>
<li><a href="https://english.ahram.org.eg/News/586556.aspx">Ahram Online, Senegal secures $2 bln IMF programme, Dec. 23, 2026</a></li>
<li><a href="https://afreeque.com/en/news/trump-wants-to-ban-money-transfers-from-the-us-to-somalia">AFREEQUE, Trump seeks to ban money transfers from US to Somalia, Dec. 27, 2026</a></li>
<li><a href="https://kalkine.com/news/general-news/what-does-the-week-ahead-hold-after-christmas-with-usd-183-billion-of-treasury-auctions-and-fed-minutes">Kalkine, The week ahead after Christmas: $183 billion of Treasury auctions and Fed minutes, Dec. 24, 2026</a></li>
<li><a href="https://tradingeconomics.com/articles/12242026175241.htm">Trading Economics, Week ahead, Dec. 28, 2026</a></li>
<li><a href="https://www.fxstreet.com/analysis/forecasting-the-upcoming-week-nothing-but-the-fomc-minutes-202612241458">FXStreet, Forecasting the upcoming week: nothing but the FOMC minutes, Dec. 24, 2026</a></li>
<li><a href="https://thriveinmarkets.com/calendar/2026-12-28/">Thrive in Markets, Economic calendar, week of Dec. 28, 2026</a></li>
<li><a href="https://www.marketalleys.com/post/marketalleys-daily-brief-2026-12-26">MarketAlleys, Daily brief, Dec. 26, 2026 (Fed calendar)</a></li>
<li><a href="https://www.riotimesonline.com/africa-intelligence-brief-monday-december-28-2026/">The Rio Times, Africa intelligence brief, Dec. 28, 2026 (Africa calendar)</a></li>
<li><a href="https://proshare.co/articles/nigeria-s-financial-market-offerings-this-week-from-december-23-2026">Proshare, Nigeria's financial market offerings this week, Dec. 23, 2026</a></li>
<li><a href="https://nairametrics.com/2026/12/23/dangote-refinery-to-raise-free-float-to-meet-new-ngx-rules/">Nairametrics, Dangote Refinery to raise free float to meet new NGX rules, Dec. 23, 2026</a></li>
<li><a href="https://www.businesstechafrica.co.za/article/breaking-news-today-tuesday-22-december-2026">BusinessTech Africa, Breaking news today, Dec. 22, 2026 (Santam timetable)</a></li>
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
 ('Dec 28, 2026', 'South Africa', 'Rand starts the week near its weakest level of 2026', "South Africa's rand traded at R17.78 per dollar on Monday morning, weaker than before Christmas, as the dollar firmed after the US strike on Cuba, ByteWire News reported, citing Daily Investor. BusinessDay reported that the rand's weakest close this year was R17.81 on December 22, its weakest since August 2025, and that it has lost more than 10% since February 27. Drivers include the Federal Reserve's December 9 rate rise and bets on another in January, eight straight weeks of dollar strength, and South African inflation rising to 5.4% in November; Nedbank expects the Reserve Bank to raise rates in January. The JSE All Share index ended Christmas Eve at 111,711.46, its highest close since November 13.", 'Why it matters: a weaker rand raises the cost of imported fuel and goods and makes a January rate rise more likely, which would lift borrowing costs for households and firms.', 'BusinessDay', 'https://www.businessday.co.za/markets/2026-12-24-rand-heads-into-christmas-near-its-weakest-level-this-year/'),
 ('Dec 27, 2026', 'Somalia', 'Trump moves to ban money transfers from the US to Somalia', "President Trump said on December 27 that he had ordered his administration to block money transfers from the United States to Somalia, with a full ban to follow in a presidential decree, AFREEQUE reported. He claimed, without evidence, that the money reaches criminals and jihadist groups. Remittances to Somalia reached $3.13 billion in 2025, up 15% and equal to 24% of GDP, according to the Central Bank of Somalia, and more than two-thirds pass through money-transfer companies. US Treasury rules currently allow transfers to relatives unless the recipient is under sanctions. No order had been published by Monday.", 'Why it matters: diaspora money pays for food, housing and school fees for millions of Somali households; a ban would hit consumption and the money-transfer firms that serve rural areas without banks.', 'AFREEQUE', 'https://afreeque.com/en/news/trump-wants-to-ban-money-transfers-from-the-us-to-somalia'),
 ('Dec 27, 2026', 'Ghana', 'Fidelity Bank Ghana raises 1.65 billion cedis in a record bank listing', "Fidelity Bank Ghana listed on the Ghana Stock Exchange main market on December 21 under the ticker FBG after raising about 1.65 billion cedis (about $137.35 million), AFREEQUE reported on December 27, citing the bank's statement via Financial Afrik. The offer of 160 million shares at 10 cedis drew 1.649 billion cedis of demand against a 1.6 billion target, a 103.1% subscription; 164.88 million shares were allocated, including 4.88 million sold by existing shareholders. About 20% of the bank is now listed. Institutions took 86.5% of the shares and individuals 13.5%. The report calls it the largest share issue by a bank on the exchange; the listing had been delayed several times since shareholders approved it in 2012.", "Why it matters: a large, fully subscribed bank listing is a sign of returning confidence in Ghana's market after the domestic debt exchange, and gives local investors a new liquid stock.", 'AFREEQUE', 'https://afreeque.com/en/news/fidelity-bank-ghana-raises-137-35-million-on-stock-exchange'),
 ('Dec 27, 2026', 'Central Africa (CEMAC)', 'Cameroon accounts for 41% of CEMAC budgets for 2027', "The six CEMAC states plan 2027 budgets totalling 23,500 billion CFA francs, and Cameroon accounts for 9,732.2 billion, or 41.4%, AFREEQUE reported, citing Financial Afrik and a ranking by Le Quotidien de l'Économie. Cameroon's budget, adopted by parliament, is up 10.4% on 2026, with a projected deficit of 948.8 billion. Gabon follows with 5,998.5 billion and plans 1,744.1 billion of market borrowing; Congo's budget rises to 3,120.84 billion, and Chad's rises 35% to 3,065 billion, with 1,184.2 billion expected from oil. The compilers note that budget size says nothing about whether public finances are sustainable.", 'Why it matters: heavy government borrowing plans across Central Africa mean more bond issues on the regional market, offering yield to investors but adding to debt and refinancing risk.', 'AFREEQUE', 'https://afreeque.com/en/news/cameroon-accounts-for-41-of-cemac-s-2027-budgets'),
 ('Dec 26, 2026', 'Kenya', 'Kenya markets a Sh7.2 trillion project pipeline after record FDI', "Invest Kenya's December newsletter lists 350 projects worth $55.4 billion (Sh7.2 trillion) open to investors in 40 counties, The Star reported on December 26. Kenya drew $3.2 billion of foreign direct investment in 2025, up 38% from $2.32 billion in 2024 and 21.9% of East Africa's inflows, while FDI into Africa as a whole fell 26%, according to UNCTAD figures cited in the report. The agency says it attracted $1.7 billion in the year to June 2026 against a $1 billion target, and the pipeline includes about $15.5 billion of public-private partnership projects and a $43 billion National Infrastructure Fund. Chairperson Sally Mahihu said that in 2027 Invest Kenya will focus on conversion.", 'Why it matters: Kenya is drawing more foreign money while the rest of the continent sees less; the test in 2027 is how many listed projects reach financial close.', 'The Star', 'https://www.the-star.co.ke/business/2026-12-26-kenya-courts-investors-with-sh72-trillion-project-pipeline-into-2027-as-fdi-hits-record-high'),
 ('Dec 25, 2026', 'Nigeria', 'Nigeria\'s central bank sells ₦6.61 trillion of Treasury bills in December', "The Central Bank of Nigeria allotted about ₦6.61 trillion of Treasury bills in four auctions from December 2 to December 23, more than three times November's ₦1.94 trillion and about 181% of the ₦3.65 trillion it offered, Nairametrics reported. Investors bid ₦11.68 trillion. The 364-day stop rate ended at 17.72% on December 23, after peaking at 17.85% on December 16 and up from 16.60% on November 25. The figure is gross issuance: at the December 2 auction, net new borrowing was about ₦598.53 billion after ₦795.72 billion of maturities.", 'Why it matters: heavy bill sales soak up spare naira, which supports the currency but keeps short-term rates near 18%; savers get high yields, while borrowers face costly credit.', 'Nairametrics', 'https://nairametrics.com/2026/12/25/cbn-raises-n6-61-trillion-from-treasury-bills-in-december-more-than-triple-novembers-allotment/'),
 ('Dec 23, 2026', 'Senegal', 'IMF approves a $2 billion programme for Senegal as it seeks debt relief', "The IMF board approved a three-year, $2 billion financing programme for Senegal, with $365.6 million paid out immediately, Ahram Online reported on December 23. Senegal needs about $6.55 billion of debt relief to help cover an $11.3 billion financing gap for 2026 to 2029, and has asked to restructure under the G20 Common Framework. Public debt was $49.6 billion at the end of 2025, or 112.4% of GDP. The World Bank approved $400 million of an expected $1.1 billion package, and Senegal expects about $3 billion of budget support from partners over the programme. The IMF sees growth slowing to 3.5% in 2026 from 6.5% in 2025.", "Why it matters: the IMF deal opens the way to a debt restructuring, so holders of Senegal's bonds face possible losses, while new official money eases pressure on the budget.", 'Ahram Online', 'https://english.ahram.org.eg/News/586556.aspx'),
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
<div class="dateline"><span class="meta">Updated Monday, December 28, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>The IMF approved a $2 billion programme for Senegal, which is seeking about $6.55 billion of debt relief under the G20 Common Framework. Sub-Saharan governments must repay $6.6 billion of bond principal in 2027. Nigeria's central bank sold ₦6.61 trillion of Treasury bills in December, with the one-year rate at 17.72%. In South Africa, inflation rose to 5.4% in November and Nedbank expects the Reserve Bank to raise rates from 7.25% on January 28. Kenya, Uganda and Zambia report December inflation on December 31.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Fidelity Bank Ghana raised 1.65 billion cedis in a 103% subscribed listing, the largest share issue by a bank on the Ghana Stock Exchange. Lagos stocks are up 50.32% this year. Nigeria's 10% free-float rule for companies worth ₦1 trillion or more takes effect on January 4, and Oando's ₦203.8 billion rights issue closes on January 15. In Johannesburg, Santam's last trading day is January 5 as Sanlam completes its buyout. CEMAC governments plan 23,500 billion CFA francs of 2027 budgets, with Gabon alone planning 1,744.1 billion of market borrowing.</p></div>
<div class="block"><h3>Deals and infrastructure</h3><p>Kenya is marketing 350 projects worth $55.4 billion after foreign investment rose 38% to $3.2 billion in 2025. Cameroon's 2027 budget rises 10.4%, and Chad's 35%, with more than a third of Chad's expected from oil. Senegal expects about $3 billion of budget support from partners, including a World Bank package of about $1.1 billion.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>The rand is near its weakest level of 2026 at about R17.78 per dollar, and Ghana's cedi and the Egyptian pound have each lost more than 11% this year. A US ban on money transfers to Somalia would cut a lifeline worth about a quarter of its GDP. Oil fell to $90.15 for Brent on Monday, but tanker attacks near Hormuz keep oil-linked budgets exposed to headlines. Nigeria votes in presidential elections on January 16, and US 10-year yields near 5% raise refinancing costs. Check currency, execution and interest-rate risk before investing.</p></div>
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
