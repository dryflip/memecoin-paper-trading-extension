# Memecoin Paper Trading on Live Charts with DryFlip

[![How to paper trade memecoins safely with DryFlip, full video tutorial](img/how-to-paper-trade-memecoins-video.jpg)](https://www.youtube.com/watch?v=CyvKmvZX_Q4)

**▶ [Watch the tutorial: How to Paper Trade Memecoins Safely with DryFlip](https://www.youtube.com/watch?v=CyvKmvZX_Q4)** (4 min)

**Memecoin paper trading** means buying and selling real memecoins at live prices with virtual money. DryFlip is a free browser extension that lets you do it inside Axiom, GMGN, Terminal (Padre), pump.fun and 10 more platforms. It charges your practice trades the fees a real trade would pay, and it needs no wallet and no account.

**Install free:** [Chrome](https://chromewebstore.google.com/detail/dryflip-memecoin-paper-tr/aehjhejjgmbhahniliogialmockfojib) · [Edge](https://microsoftedge.microsoft.com/addons/detail/dryflip/oipfjbjpaojhiigoccdhfddmnhepafoi) · [Firefox](https://addons.mozilla.org/en-US/firefox/addon/dryflip/) · [dryflip.com](https://dryflip.com)

| DryFlip at a glance | |
|---|---|
| What it is | A memecoin trading simulator that runs as a browser extension |
| Price | Free, with no account |
| Wallet connection | None. It cannot send a transaction |
| Works on | [14 trading platforms](#where-can-you-paper-trade-memecoins) and 7 chains |
| Costs simulated | Platform fee, token tax, priority fee and bribe |
| Orders | Market, take profit, stop loss, limit buy, DCA and Quick Buy |
| Version described | 0.2.18, December 2026 |

**On this page:** [What it is](#what-is-memecoin-paper-trading) · [How to do it](#how-to-paper-trade-meme-coins) · [Platforms](#where-can-you-paper-trade-memecoins) · [Realism](#what-makes-a-memecoin-trading-simulator-realistic) · [Features](#what-you-can-practise) · [Safety](#is-it-safe) · [Limits](#what-paper-trading-cannot-show-you) · [FAQ](#memecoin-paper-trading-faq)

## What is memecoin paper trading?

Paper trading is practice trading. You choose a real coin, enter at its current price and exit when you want, but the money is simulated. With memecoins, the point is to find out whether your entries, exits and position size still make money **after costs**, before you risk any of your own.

Costs matter more here than in most markets. This is a real DryFlip capture on Axiom:

![Memecoin paper trading on Axiom with DryFlip: a buy, two sells and the fees charged](img/dryflip-buy-and-sell.gif)

The coin went **up** after the buy. Price movement earned $0.36, fees cost $1.41, and the trade closed at **−$1.05**. A simulator that ignores fees would have called it a win.

## How to paper trade meme coins

1. **Install DryFlip** in Chrome, Edge or Firefox. Brave, Opera and Vivaldi can use the Chrome version. ([0:00 in the video](https://www.youtube.com/watch?v=CyvKmvZX_Q4&t=0s))
2. **Open a token page** on a supported platform. The DryFlip widget appears over the chart. pump.fun and Phantom must first be enabled in the DryFlip popup. ([0:13](https://www.youtube.com/watch?v=CyvKmvZX_Q4&t=13s))
3. **Buy with virtual funds.** Click an amount under **Buy** in the widget. A green **B** marks your entry on the chart. You start with 3 virtual SOL and can top up or reset at any time. ([0:23](https://www.youtube.com/watch?v=CyvKmvZX_Q4&t=23s))
4. **Set your exits.** Open **TP/SL** and choose a stop loss and a profit target. ([2:22](https://www.youtube.com/watch?v=CyvKmvZX_Q4&t=142s))
5. **Sell.** Click 10%, 25%, 50% or 100%. **Sell Init** sells just enough to recover what you put in.
6. **Review the trade.** Compare the result before and after fees, and add a note to your journal. ([1:28](https://www.youtube.com/watch?v=CyvKmvZX_Q4&t=88s))

> [!WARNING]
> The trading site's own Buy and Sell buttons are still real. Only the buttons inside the DryFlip widget are simulated. Practise while logged out, or with an unfunded account.

![Paper trading memecoins on an Axiom chart with DryFlip buy and sell markers and average lines](img/dryflip-axiom-paper-trade-markers.webp)

**To get useful results,** trade the size you would really use, write down why you entered, and wait for at least 30 closed trades before you believe a win rate.

## Where can you paper trade memecoins?

DryFlip adds the same widget to 14 platforms and applies each platform's own default fee.

| Platform | Default fee per trade | Chart markers | Quick Buy from feeds |
|---|---|---|---|
| Axiom | 1% | Yes | Yes |
| GMGN | 1% | Yes | Yes |
| Terminal (Padre) | 1% | Yes | Yes |
| Fomo | By trade size | Yes | No |
| pump.fun | 0.45% | Yes | Yes |
| Phantom (trade.phantom.com) | 0.85% | Yes | Yes |
| Photon | 1% | Yes | Yes |
| Trojan | 1% | Yes | Yes |
| Telemetry | 1% | Yes | Yes |
| Shotgun | 1% | Yes | Yes |
| Trenchers | 0.75% | Yes | Yes |
| Cielo | 0.60% | Yes | Yes |
| Definitive | 0% | Yes | No |
| DexScreener | 0% | No | No |

If your account has a fee discount, you can change the rate.

**Chains:** Solana, BNB Chain, Ethereum, Base, Robinhood Chain, Elysium and Arc. Each has its own paper wallet. Which chains you can use depends on the platform.

<img src="img/dryflip-popup-14-platforms.webp" alt="DryFlip popup listing the 14 platforms where you can paper trade meme coins" width="380">

## What makes a memecoin trading simulator realistic?

Four things decide whether a paper result resembles a real one. This is how DryFlip handles each.

| Part of a real trade | What DryFlip does |
|---|---|
| **Price** | Uses the live price on the token page you have open, with DexScreener as backup |
| **Delay** | Waits about 250 to 800 ms before filling. A higher priority fee and bribe shorten the wait |
| **Slippage** | Reads the price again after the delay, and cancels the order if it moved past your tolerance (30% by default) |
| **Fees** | Charges the platform fee, the token's tax when it is known, a priority fee and a bribe |

### How much must a memecoin rise to break even?

This is for one buy and one full sell on a platform that charges 1%, with 0.001 SOL priority fee and 0.001 SOL bribe on each side:

| Trade size | 0.30% token tax | 0.80% token tax | 1.25% token tax |
|---|---|---|---|
| 0.1 SOL | +6.8% | +7.8% | **+8.8%** |
| 0.5 SOL | +3.5% | +4.5% | +5.5% |
| 1 SOL | +3.1% | +4.1% | +5.0% |
| 5 SOL | +2.7% | +3.8% | +4.7% |

A pump.fun coin still on its bonding curve pays 1.25%. A 0.1 SOL trade on one therefore has to rise almost 9% before you earn anything.

### Evidence

- **Checked against real swaps.** On 28 December 2026 we compared DryFlip's fee formula with 226 real pump.fun bonding-curve swaps made through Axiom, Terminal, Photon and GMGN. It matched the fee pump.fun recorded in **223 of 226**. In the 3 misses, pump.fun had charged no creator fee. [See all 226 swaps](data/onchain-fee-check.csv), or repeat the check with [fetch.py](data/fetch.py) and [score.py](data/score.py).
- **Tested on live tokens.** Over 32 test days in November and December 2026, we wrote down 166 full profit and loss calculations. All 166 agreed with DryFlip within $0.02. These are our own tests, not an independent audit.

## What you can practise

- **Take profit and stop loss.** Set exits before the trade moves. With the tab closed and the browser running, DryFlip checks them about every 30 seconds.
- **Limit buys and DCA.** Wait for your price, or split an entry into several orders.
- **Quick Buy.** Buy straight from token feeds such as Axiom Pulse, for practising fast entries.
- **Chart markers.** See every buy, every sell and your average prices on the chart.
- **Trade history, journal and PNL calendar.** Find out which habits cost you money, and export your noted trades to CSV.
- **PNL cards.** Make a shareable card for any trade, with your own background.

![Take profit and stop loss settings in the DryFlip memecoin trading simulator](img/dryflip-take-profit-stop-loss.webp)

![DryFlip trade history for reviewing paper trades on memecoins](img/dryflip-trade-history.webp)

![DryFlip PNL cards made from memecoin paper trades](img/dryflip-pnl-cards-still.webp)

## Is it safe?

DryFlip cannot spend your crypto. It does not connect to a wallet, never asks for a private key or seed phrase, and contains no code that signs or sends a transaction. Your trades are stored only in your browser.

It can read and change pages on the supported trading sites, which it needs to show the widget and read prices. You can open the installed files in your browser and check what they do.

The extension is free. Most platform links in its popup are referral links, so we may earn a commission if you sign up through one. They do not change any price, fee or result in the simulator.

## What paper trading cannot show you

DryFlip does not simulate everything, and most of what is missing makes paper results look **better** than real ones:

- **Price impact.** Your paper order does not move the price. Keep trades small compared with the liquidity pool.
- **Failed transactions.** Real orders sometimes do not go through.
- **Sandwich attacks and other MEV.** Bots cannot see a paper order.
- **Coins that cannot be sold.** A paper trade can show a profit on a honeypot.
- **Emotion.** Losing virtual SOL does not feel like losing real SOL.

A strategy that loses on paper would very likely have lost more with real money. A paper profit does not predict a real one.

## Memecoin paper trading FAQ

### Is there a free memecoin trading simulator?

Yes. DryFlip is free, with no paid plan and no account. It is available for Chrome, Edge and Firefox.

### Can I paper trade meme coins on Axiom, GMGN or pump.fun?

Yes. DryFlip works on all three. On GMGN it also works while you are logged out, which removes the risk of clicking a real trade button.

### Is paper trading meme coins realistic?

For fees and live prices, yes. For large orders in small pools, no, because price impact is not simulated. Results are most reliable when your trade is small compared with the pool.

### Why did my paper trade lose money when the price went up?

Fees. The widget shows your result before fees with the fees beside it, so you can see which one decided the trade.

### How is DryFlip different from other meme coin paper trading tools?

We read the public pages of nine tools, including ours, on 28 December 2026. DryFlip named the most chains (seven), and it was the only one we found that publishes a comparison of its fees with real swaps. Two others name one more trading site than DryFlip does.

### Does DryFlip work on a phone?

No. It is a desktop browser extension.

### Is paper trading memecoins worth it?

Yes, for testing whether your plan survives fees and whether you follow it. It cannot tell you that you will make money.

## Start paper trading memecoins

**[Chrome Web Store](https://chromewebstore.google.com/detail/dryflip-memecoin-paper-tr/aehjhejjgmbhahniliogialmockfojib)** · **[Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/dryflip/oipfjbjpaojhiigoccdhfddmnhepafoi)** · **[Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/dryflip/)** · [Video tutorial](https://www.youtube.com/watch?v=CyvKmvZX_Q4) · [dryflip.com](https://dryflip.com)

Found a wrong number? Send the platform, token address, time and a screenshot to support@dryflip.com.

---

This repository describes the extension and holds the fee-check data. The extension's source code is not published here. DryFlip is an educational simulator, and nothing here is financial advice. Coins shown in images are examples, not recommendations.
