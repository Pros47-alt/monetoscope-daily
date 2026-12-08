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

rows = [("S&P 500", "7,257.08", "+0.48%"), ("Dow 30", "50,738.80", "+0.63%"),
        ("Nasdaq Composite", "24,026.11", "+0.84%"), ("Russell 2000", "2,716.49", "−0.32%"),
        ("VIX (volatility)", "21.73", "−6.58%"), ("2-year Treasury yield", "4.826%", "+2.7 bp"),
        ("10-year Treasury yield", "5.010%", "+1.6 bp"), ("30-year Treasury yield", "5.376%", "+2 bp"),
        ("US dollar index (afternoon)", "104.88", "+0.20%"),
        ("Bitcoin (CoinGecko, 4:17 p.m. ET)", "$47,482", "+0.2% (24h)"),
        ("Ether (CoinGecko, 4:17 p.m. ET)", "$1,432.79", "−0.6% (24h)")]
# Futures: (contract, level, change). Use settlement prices where available; say otherwise in futures_note.
futures_rows = [("E-mini S&amp;P 500 (CME, 2:45 a.m. ET)", "Level not given", "+0.36%"),
                ("E-mini Nasdaq 100 (CME, 2:45 a.m. ET)", "Level not given", "+0.74%"),
                ("E-mini Dow (CBOT, 2:45 a.m. ET)", "Level not given", "+0.13%"),
                ("E-mini Russell 2000 (CME, 2:45 a.m. ET)", "Level not given", "+0.2%"),
                ("WTI crude oil (NYMEX, Jan 2027)", "$82.29", "+0.86%"),
                ("Brent crude oil (ICE, Feb 2027)", "$90.75", "+0.96%"),
                ("RBOB gasoline (NYMEX, Jan 2027, 5:35 a.m. ET)", "$2.451/gal", "+0.5%"),
                ("Heating oil (NYMEX, Jan 2027, 5:35 a.m. ET)", "$3.385/gal", "+0.6%"),
                ("Natural gas (NYMEX, Jan 2027, 5:35 a.m. ET)", "$3.610", "+3.8%"),
                ("Gold (COMEX front month, at the close)", "$3,783.00", "−0.05%"),
                ("Silver (spot, not futures)", "$45.88", "+0.39%"),
                ("Copper (Mar 2027, 5:35 a.m. ET)", "$12,391/tonne", "+1.3%"),
                ("Corn (CBOT, Mar 2027)", "$4.53", "−4¢"),
                ("Wheat (CBOT, Mar 2027)", "$5.80", "+1¢"),
                ("Soybeans (CBOT, Jan 2027)", "$12.64", "+9¢"),
                ("Live cattle (CME, Feb 2027)", "$219.77", "−$2.42"),
                ("Cocoa (ICE, Dec 2026, 5:35 a.m. ET)", "$5,305/tonne", "−1.6%"),
                ("Coffee (ICE, Dec 2026, 5:35 a.m. ET)", "269.0¢/lb", "−1.5%")]
futures_note = ("All figures are from Tuesday, December 8. "
                "WTI and Brent are settlements (The Circuitry; FXBrokerTrust had the same WTI settle). "
                "Gold is the front-month futures price at the stock-market close reported by Vista Partners, which did not name the contract; USAGold put spot gold at $3,778.53 (−0.25%). Silver is a spot price from USAGold. "
                "Gasoline, heating oil, natural gas, copper, cocoa and coffee are early-morning quotes (5:35 a.m. ET) from Morgan Downey's Commodity News, not settlements; no settlements were available when this edition was prepared. Natural gas rose on colder forecasts and copper on tight Chinese supply in that early trade. "
                "Corn, wheat, soybeans and live cattle are CBOT and CME closes as published, rounded, by Sarnia News Today. "
                "The four stock index futures are early-morning percentage moves (2:45 a.m. ET) from SquawkNews, before the cash session; we could not source their closing levels or settlements, nor 10-year Treasury note futures. "
                "See the Futures tab on the live board above for current quotes.")
def cls(c): return "up" if c.startswith("+") else ("down" if c.startswith("−") else "")
board = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in rows)
fboard = "".join(f'<tr><td>{n}</td><td>{v}</td><td class="{cls(c)}">{c}</td></tr>' for n, v, c in futures_rows)

markets = head("Markets today", "A daily briefing on stocks, ETFs, crypto, futures, options and rates.") + masthead("/daily/markets/") + f"""
<main id="main"><section class="wrap page">
<p class="section-num">Daily briefing</p>
<h1>Markets today</h1>
<p class="dek">One page, every trading day: what moved in stocks, ETFs, crypto, futures, options and rates, and why it matters for your money.</p>
<div class="dateline"><span class="meta">Tuesday, December 8, 2026</span><span class="badge badge--closed">Today's edition: Tuesday close</span></div>

{LIVE}
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">The numbers</p><h2>Where things stood at Tuesday's close</h2></div>
<p class="notice">Figures are Tuesday, December 8 closes unless a time is given. Stock indexes, the Russell 2000 and the VIX are from Vista Partners' closing summary; Reuters' preliminary close had the S&amp;P 500 at 7,255.63, the Dow at 50,734.02 and the Nasdaq at 24,028.19, and we used the later Vista figures. Treasury yields are New York closing levels reported by Wallstreetcn. The dollar index is an afternoon reading from Reuters' London wrap; FinScans had it near 104.70 earlier in the day. Bitcoin and ether are CoinGecko prices at 4:17 p.m. ET reported by The Motley Fool; crypto trades around the clock, so check the live board for the latest. Asian closes differed slightly by source (SquawkNews had the Hang Seng up 0.9% to 1.3%); we used AP's levels.</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Market</th><th>Level</th><th>Change</th></tr></thead><tbody>{board}</tbody></table>
<h3 style="margin-top:40px">Futures</h3>
<p class="notice">{futures_note}</p>
<table class="board" style="margin-top:20px"><thead><tr><th>Contract</th><th>Price</th><th>Change</th></tr></thead><tbody>{fboard}</tbody></table>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head" id="briefing"><p class="section-num">The briefing</p><h2>What moved, and why</h2></div>
<div class="grid">
<div class="block"><h3>Stocks</h3><ul>
<li>Stocks bounced the day before the Fed decision, led by software and cybersecurity. The S&amp;P 500 rose 0.5% to 7,257.08, the Nasdaq Composite 0.8% and the Dow 0.6%, snapping a three-day losing streak. Small caps lagged: the Russell 2000 slipped 0.3% (Vista Partners).</li>
<li>Microsoft rose more than 3% and was among the biggest single-stock boosts to the S&amp;P 500, along with Amazon, Meta and Apple (Reuters). Cybersecurity stocks rallied: SailPoint jumped about 11% after raising its operating income outlook, Okta about 10%, CrowdStrike about 6% and Palo Alto Networks nearly 5%.</li>
<li>Nvidia ended roughly flat after falling more than 16% over the previous four sessions; its delayed quarterly filing is due Wednesday. Tesla fell about 1% after BNP Paribas cut it to "underperform," a day after it ended merger talks with SpaceX.</li>
<li>Homebuilders slid after Toll Brothers reported lower fourth-quarter profit and guided first-quarter deliveries below forecasts; D.R. Horton and Lennar also fell. JPMorgan Chase fell after investigating social media claims of a client data breach, which it said it found no evidence for. Cogent Biosciences plunged about 32% after the FDA signalled it will likely extend its review of bezuclastinib.</li>
<li>Sectors: information technology led all eleven S&amp;P 500 sectors (Reuters). Materials (−1.1%) and utilities (−0.8%) were the weakest in afternoon trading, by their sector ETFs (Dividend Channel), and financials were a drag on the S&amp;P 500 and Dow.</li>
</ul></div>
<div class="block"><h3>Crypto</h3><ul>
<li>Crypto was quiet before the Fed. Bitcoin was about $47,480 late Tuesday afternoon, up 0.2% over 24 hours but down about 22% over seven days, and ether about $1,433 (−0.6%), per CoinGecko data reported by The Motley Fool. Solana was near $60.</li>
<li>The SEC proposed rule changes that would make it easier for traditional brokerages to hold crypto, stablecoins and tokenized securities for customers. Its effect will depend on the final rules.</li>
<li>Worry about quantum and AI attacks on encryption remains the main story: developers across many networks, including bitcoin's, are speeding up work on quantum-resistant signatures. Vista Partners noted bitcoin's 30-day implied volatility topped 140, and bitcoin-linked stocks such as Strategy and Riot fell.</li>
</ul></div>
<div class="block"><h3>Futures and commodities</h3><ul>
<li>Oil ended a three-day slide: January WTI settled at $82.29 (+0.9%) and February Brent at $90.75 (+1.0%). A Houthi drone strike on a Saudi gas facility, new US sanctions on a network shipping Iranian oil and attacks near the Strait of Hormuz offset expectations of a supply surplus (The Circuitry, FXBrokerTrust).</li>
<li>Stock index futures rose overnight as AI stocks recovered: early Tuesday, E-mini S&amp;P 500 futures were up 0.4%, E-mini Nasdaq 100 futures 0.7%, E-mini Dow 0.1% and E-mini Russell 2000 0.2% (SquawkNews).</li>
<li>Gold was little changed near $3,780 an ounce as a likely Fed hike capped its rally above $3,800; silver edged up to about $45.90 (USAGold). Early in the day, natural gas jumped 3.8% on colder forecasts and copper gained 1.3% on tight Chinese supply (Morgan Downey).</li>
<li>Agriculture: January soybeans rose 9¢ to about $12.64 and March wheat edged up to $5.80, while March corn slipped 4¢ to about $4.53. February live cattle fell $2.42 to $219.77. Early quotes had cocoa down 1.6% and coffee down 1.5%.</li>
</ul></div>
<div class="block"><h3>Rates, options and volatility</h3><ul>
<li>The VIX, Wall Street's gauge of expected volatility priced from S&amp;P 500 options, fell 6.6% to 21.73 as stocks recovered.</li>
<li>The Fed's two-day meeting began. Fed funds futures price about a 95% chance of a quarter-point hike on Wednesday, which would lift the range to 4.00% to 4.25%, and about a 65% chance of another hike in January (CME, via Reuters). The decision is at 2 p.m. ET, with Chair Warsh's press conference at 2:30 p.m.</li>
<li>US data were mixed: third-quarter productivity grew 4.9%, the fastest since 2020, and unit labour costs fell 2%, while the NFIB small-business optimism index dropped to 95.2 in November, a two-year low.</li>
</ul></div>
<div class="block"><h3>Global markets</h3><ul>
<li>Europe: the STOXX 600 fell 0.27% to 653.23, a third straight loss after early gains faded. Germany's DAX slipped 0.16%, the FTSE 100 0.23% and France's CAC 40 0.43%. Thyssenkrupp sank about 11% after forecasting negative cash flow, and Stellantis fell 5.6% to a record low; tech edged up 0.5%.</li>
<li>German industrial output fell 2.8% in October, far worse than the 0.1% drop forecast, with car production down 12.3%. ECB policymaker Philip Lane said the bank would buy French bonds only in a market panic.</li>
<li>Asia: stocks mostly rose as tech recovered. South Korea's Kospi gained 2% to 5,328.41, Japan's Nikkei 225 0.7% to 60,012.33, Hong Kong's Hang Seng about 1% to 22,581.94 and the Shanghai Composite 1.1% to 3,640.36. Australia's ASX 200 dipped 0.1% and India's Sensex rose 0.5% (AP). SoftBank jumped 7.5%.</li>
<li>Central banks: the Reserve Bank of Australia held its rate at 4.85%. Japan's third-quarter contraction was revised to an annualized 0.8% from 0.1%, ahead of the Bank of Japan's December 17 to 18 meeting. China's November exports rose 30.2% from a year earlier.</li>
<li>Africa: the Central Bank of Kenya decides on rates Wednesday, with 8.75% expected to hold and inflation at 7.6%. The South African Reserve Bank's next decision is January 28.</li>
</ul></div>
<div class="block"><h3>Forex and currencies</h3><ul>
<li>The dollar index rose about 0.2% to 104.88 in afternoon trade before the Fed (Reuters). The euro eased 0.2% to about $1.085, the pound held near $1.299, and the dollar rose 0.2% to about 160.6 yen. The Australian dollar touched a one-year low after the RBA held rates.</li>
<li>South Africa's rand was little changed at 17.3650 per dollar early Tuesday, with investors waiting for the Fed (Reuters via CNBC Africa).</li>
<li>Nigeria's naira firmed for the first time in December on Monday, closing at ₦1,389 per dollar on the official NFEM window from ₦1,391 on Friday, with a weighted average of ₦1,387.64 (Nairametrics). Tuesday's close was not yet available. See the African currencies tab on the live board for the shilling, cedi, Egyptian pound and CFA franc.</li>
</ul></div>
<div class="block"><h3>Bonds</h3><ul>
<li>Treasury yields edged up. At the New York close the 2-year yield was 4.826% (+2.7 basis points), the 10-year 5.010% (+1.6 bp) and the 30-year 5.376% (+2 bp) (Wallstreetcn via Longbridge). A 10-year note auction cleared at 4.977%.</li>
<li>Europe and Japan rallied: Germany's 10-year Bund yield fell 3 basis points to about 3.19%, its lowest since August; the UK 10-year gilt yield fell 2 bp to 5.12%; and Japan's 10-year yield fell 6 bp to about 2.69% after a well-received 30-year auction (Trading Economics). Italy's 10-year yield fell 5 bp to 4.16%. South Africa's 2035 bond yield was steady at 8.6% in early trade.</li>
</ul></div>
<div class="block"><h3>ETFs</h3><ul>
<li>US spot bitcoin ETFs took in $214.0 million on Monday, as $340.4 million into Fidelity's FBTC outweighed $119.6 million out of BlackRock's IBIT (PrimeXBT). On Tuesday IBIT and FBTC dipped about 0.4% and the iShares Ethereum Trust 1.6%.</li>
<li>The Global X Cybersecurity ETF (BUG) rose about 5% to 6%, while the regional bank fund KRE steadied after seven straight losses.</li>
</ul></div>
<div class="block"><h3>Coming up</h3><ul>
<li>Wednesday, Dec. 9: Federal Reserve decision at 2 p.m. ET, with a quarter-point hike expected, new rate projections and Chair Warsh's press conference; Bank of Canada expected to hike to 2.75% and the Reserve Bank of New Zealand to 3.00%; China November CPI; Central Bank of Kenya decision; South Africa retail sales; Egypt inflation; Nvidia's 10-Q deadline.</li>
<li>Thursday, Dec. 10: US November CPI at 8:30 a.m. ET (expected 3.7% year on year, core 2.9%); Swiss National Bank (hold at 0% expected); Nvidia CEO Jensen Huang testifies to Congress; South Africa mining and manufacturing output. Synopsys, Adobe and Broadcom report this week (Newsquawk).</li>
<li>Friday, Dec. 11: UK October GDP and the US government funding deadline.</li>
<li>Next week: Nigeria's November inflation on December 15; the ECB and Bank of England on December 17; the Bank of Japan on December 18.</li>
</ul></div>
</div>
<div class="sources disclaimer"><p class="section-num">Sources</p><ul>
<li><a href="https://vistapglobal.com/wall-street-closes-higher-as-tech-rebounds-ahead-of-wednesdays-fed-decision-daily-market-summary-for-tuesday-december-8-2026-amzn-ant-bug-eprx-gs-googl-modd-nvda-okta-panw-sail-ser/">Vista Partners, Daily market summary, Dec. 8, 2026</a></li>
<li><a href="https://longbridge.com/en/news/308122514">Reuters via Longbridge, Wall Street indexes advance as tech rebounds, Dec. 8, 2026</a></li>
<li><a href="https://gvwire.com/2026/12/08/wall-street-indexes-gain-as-tech-rebounds-investors-await-fed-decision/">Reuters via GV Wire, Wall Street indexes gain as tech rebounds (2:30 p.m. ET), Dec. 8, 2026</a></li>
<li><a href="https://www.marketscreener.com/news/s-p-500-nasdaq-edge-higher-as-hyperscalers-lead-recovery-ahead-of-fed-meeting-ce7850dada8ff221">MarketScreener, S&amp;P 500, Nasdaq edge higher as hyperscalers lead recovery, Dec. 8, 2026</a></li>
<li><a href="https://www.dividendchannel.com/article/202612/tuesday-sector-performance-materials-and-utilities-lead-declines-XLB12082026spxldr.htm/">Dividend Channel, Tuesday sector performance, Dec. 8, 2026</a></li>
<li><a href="https://longbridge.com/en/news/308118079">Wallstreetcn via Longbridge, Treasury yields at the New York close, Dec. 8, 2026</a></li>
<li><a href="https://thelibraryestate.com/forex-new-york-afternoon-update-dollar-holds-its-gain-into-the-fed-dec-8-2026/">Forex New York afternoon update (citing Reuters, ADMISI, WSJ, US Treasury), Dec. 8, 2026</a></li>
<li><a href="https://thecircuitry.to/article/oil-rises-as-wti-settles-at-8229-and-brent-at-9075-mxf7uxcc">The Circuitry, Oil rises as WTI settles at $82.29 and Brent at $90.75, Dec. 8, 2026</a></li>
<li><a href="https://www.fxbrokertrust.com/insights/us-oil-settles-at-8229-up-086-recouping-less-than-half-of-mondays-drop">FXBrokerTrust, US oil settles at $82.29, Dec. 8, 2026</a></li>
<li><a href="https://commoditynews.morgandowney.com/news/2026-12-08">Morgan Downey's Commodity News, Dec. 8, 2026</a></li>
<li><a href="https://www.usagold.com/daily-precious-metals-market-report-december-8-2026/">USAGold, Daily precious metals report, Dec. 8, 2026</a></li>
<li><a href="https://sarnianewstoday.ca/midwestern/agriculture/2026/12/08/closing-markets-for-tuesday-december-8">Sarnia News Today, Closing markets for Tuesday, Dec. 8, 2026</a></li>
<li><a href="https://squawknews.com/brief/livecast/2026-12-08">SquawkNews, Market LiveCast Brief, Dec. 8, 2026</a></li>
<li><a href="https://www.marketscreener.com/news/european-shares-end-lower-as-caution-sets-in-ahead-of-fed-decision-thyssenkrupp-falls-ce7850dadd8ff120">MarketScreener (Reuters), European shares end lower ahead of Fed decision, Dec. 8, 2026</a></li>
<li><a href="https://finance.yahoo.com/markets/world-indices/articles/european-markets-close-weak-ahead-184819742.html">Yahoo Finance, European markets close weak ahead of Fed rate decision, Dec. 8, 2026</a></li>
<li><a href="https://www.clickondetroit.com/business/2026/12/08/asian-stocks-are-mixed-after-nvidia-and-other-ai-stocks-drag-wall-st-lower/">AP via ClickOnDetroit, Asian stocks after Nvidia slide, Dec. 8, 2026</a></li>
<li><a href="https://squawknews.com/news/1027177-asian-markets-close-nikkei-0-7-hang-seng-0-9-shanghai-1-1-kospi-2-0">SquawkNews, Asian markets close, Dec. 8, 2026</a></li>
<li><a href="https://tradingeconomics.com/germany/government-bond-yield">Trading Economics, Germany 10-year Bund yield, Dec. 8, 2026</a></li>
<li><a href="https://tradingeconomics.com/united-kingdom/government-bond-yield">Trading Economics, UK 10-year gilt yield, Dec. 8, 2026</a></li>
<li><a href="https://tradingeconomics.com/japan/government-bond-yield">Trading Economics, Japan 10-year yield, Dec. 8, 2026</a></li>
<li><a href="https://web.matrixnews.in/news/3bljz5f7idksg/italy-germany-bond-spread-closes-at-98-basis-points">Matrix News, Italy-Germany bond spread closes at 98 basis points, Dec. 8, 2026</a></li>
<li><a href="https://www.cnbcafrica.com/2026/south-african-rand-treads-water-as-focus-turns-to-fed-decision">CNBC Africa (Reuters), South African rand treads water, Dec. 8, 2026</a></li>
<li><a href="https://nairametrics.com/2026/12/08/naira-records-first-december-appreciation-after-weakening-on-three-trading-days/">Nairametrics, Naira records first December appreciation, Dec. 8, 2026</a></li>
<li><a href="https://www.riotimesonline.com/africa-intelligence-brief-tuesday-december-8-2026/">Rio Times, Africa Intelligence Brief, Dec. 8, 2026</a></li>
<li><a href="https://www.fool.com/coverage/stock-market-today/2026/12/08/crypto-market-today-dec-8-bitcoin-holds-near-usd47-000-as-sec-unveils-major-crypto-proposal/">The Motley Fool, Crypto Market Today, Dec. 8, 2026 (CoinGecko data)</a></li>
<li><a href="https://primexbt.com/news/us-spot-bitcoin-etfs-draw-214-0m-in-inflows-as-fbtc-offsets-ibit-and-msbt-exits/">PrimeXBT, US spot bitcoin ETFs draw $214.0M in inflows, Dec. 2026</a></li>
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
 ("Dec 8, 2026", "Kenya and Nigeria", "Dangote Refinery receipts are formally launched on the Nairobi exchange",
  "Global depositary receipts in Dangote Petroleum Refinery, each representing one share, were introduced at the Nairobi Securities Exchange with an opening-bell ceremony on Tuesday, after trading began on December 1. They were offered at KSh53.50 and traded at a volume-weighted KSh68 on the first day, 27% above the offer. The Kenyan allocation of 728.9 million receipts was worth about KSh8.44 billion ($65 million). In Lagos, the shares had most recently closed at ₦629, about 20% above the ₦525 offer price.",
  "Why it matters: it is a rare cross-listing of a big Nigerian company in East Africa, giving Kenyan investors a direct stake in West Africa's largest refinery.",
  "Rio Times", "https://www.riotimesonline.com/dangote-refinery-kenya-gdr-listing-nairobi/"),
 ("Dec 8, 2026", "Nigeria", "Bank of Industry opens a $200 million dollar bond",
  "Nigeria's Bank of Industry is selling a five-year, $200 million bond through BOI Financing SPV Plc under a $1 billion programme, at an indicative coupon of 7.50% to 7.65% paid every six months. Only interest is paid for the first two years. Africa Finance Corporation and the IFC (up to $25 million) are anchor investors; pension funds can subscribe, and the minimum is $10,000. The offer closes on December 9.",
  "Why it matters: a state lender raising dollars at under 8% is another sign that Nigerian borrowing costs are easing, ahead of a planned sovereign Eurobond.",
  "AFREEQUE", "https://afreeque.com/en/news/nigeria-s-bank-of-industry-issues-200-million-in-bonds"),
 ("Dec 8, 2026", "Pan-African", "US counts $27 billion in Africa deals at its Mauritius business summit",
  "At the US–Africa Business Summit in Mauritius, US Under Secretary of State Allison Hooker said Washington had helped close more than 58 deals worth over $27 billion across sub-Saharan Africa since January 2025. No list of the deals was given, and it is the US government's own count. The US development bank DFC and the African Development Bank signed a partnership framework, and Mauritius Telecom and Emtel agreed to connect to Google's Africa–Asia undersea cable. The summit ends on December 9.",
  "Why it matters: US finance is being offered as deals rather than aid, so the test is how much of the headline figure turns into signed, funded projects.",
  "Rio Times", "https://www.riotimesonline.com/us-africa-business-summit-27-billion-deals/"),
 ("Dec 8, 2026", "Zimbabwe", "Karo Platinum project put at $516 million and 9,600 jobs",
  "President Emmerson Mnangagwa visited the Karo Platinum project near Ngezi on December 7. The project is valued at $516 million and is expected to create more than 9,600 direct and indirect jobs, including 1,200 direct positions. Karo Resources operates it, the state holds 15% through Generation Minerals, and Valterra Platinum has a five-year deal to buy its concentrate. Work is being phased to manage swings in metal prices.",
  "Why it matters: platinum-group metals are among Zimbabwe's biggest exports, and new mines bring dollar earnings and local supplier contracts.",
  "AFREEQUE (citing 263Chat)", "https://afreeque.com/en/news/karo-mining-expansion-in-zimbabwe-set-to-create-9-600-jobs"),
 ("Dec 8, 2026", "Djibouti", "Djibouti plans a $600 million expansion of the Doraleh container terminal",
  "Djibouti's ports authority plans a $600 million expansion of the Doraleh terminal, which handles 2.4 million containers (TEUs) a year. About $240 million could come from a shipping line not yet named. Work would start in June 2027 and finish in 2030, with a target of nearly 5 million TEUs a year by then. About 600,000 TEUs of Ethiopian cargo pass through Djibouti each year.",
  "Why it matters: Djibouti is Ethiopia's main sea outlet, so port capacity there affects trade costs for one of Africa's largest economies.",
  "AFREEQUE (citing Jeune Afrique)", "https://afreeque.com/en/news/djibouti-plans-600-million-expansion-of-doraleh-terminal"),
 ("Dec 8, 2026", "South Africa", "Transnet's container terminals are all back in operation after the cyberattack",
  "Transnet said on December 8 that all its container terminals had resumed work after the malware attack that led it to declare force majeure on December 6. Durban's Pier 1 restarted on December 7. Transport Minister Barbara Creecy commended the containment. Separately, Johannesburg mayor Herman Mashaba said the city owes creditors R14 billion and is owed R78 billion.",
  "Watch: how fast the backlog at Durban clears, since delays raise costs for importers and exporters across southern Africa.",
  "Rio Times, Africa Intelligence Brief", "https://www.riotimesonline.com/africa-intelligence-brief-tuesday-december-8-2026/"),
 ("Dec 7, 2026", "Kenya", "Kenya's central bank decides on rates Wednesday with inflation above its ceiling",
  "Headline inflation rose to 7.6% in November from 7.3%, just above the top of the Central Bank of Kenya's 2.5% to 7.5% target range, and core inflation climbed to 4.6%. The benchmark rate has been 8.75% since October, and a hold is expected. The Kenya Bankers Association has urged the bank to hold, while warning that further rises in inflation may call for tighter policy.",
  "Watch: a surprise hike would raise borrowing costs for Kenyan firms and households, while a hold signals the bank sees the price rise as temporary.",
  "Rio Times", "https://www.riotimesonline.com/kenya-central-bank-rate-decision-december-2026-preview/"),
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
<div class="dateline"><span class="meta">Updated Tuesday, December 8, 2026</span></div>
<ol class="news">{news_html}</ol>
</section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="section-num">Opportunities</p><h2>Where the money is going</h2></div>
<div class="grid">
<div class="block"><h3>Debt and interest rates</h3><p>Nigeria's Bank of Industry is raising dollars at an indicative 7.5% to 7.65%, and Kenya's central bank decides Wednesday with inflation just above its ceiling. Sovereign and state-lender borrowing costs set the floor for what local companies and banks pay.</p></div>
<div class="block"><h3>Listings and capital markets</h3><p>Dangote Refinery's receipts now trade in Nairobi as well as Lagos, a test of whether East and West African capital markets can share large listings.</p></div>
<div class="block"><h3>Mining, ports and development finance</h3><p>The Karo Platinum project in Zimbabwe, Djibouti's planned Doraleh expansion and the US count of $27 billion in deals show money flowing into mines, trade routes and infrastructure, often with development lenders alongside.</p></div>
<div class="block"><h3>Risks to weigh</h3><p>The cyberattack that shut Transnet's container terminals, Johannesburg's strained finances, above-target inflation in Kenya and a possible US rate hike on Wednesday are reminders to check operational, currency and interest-rate risk before investing.</p></div>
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
