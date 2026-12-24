# Coffee roast planning spreadsheet

**Will a late wholesale bag need another batch?** Check a day when you packed both retail and wholesale bags of one coffee. This worksheet separates what you must pack from what you still need to roast.

[Download the Excel worksheet](One-coffee-check.xlsx?raw=true) · [Preview a completed sheet](One-coffee-example.pdf) · [Print the metric exercise in English and French](Shared-roaster-EN-FR.pdf)

**En español** · [Diez bolsas, dos perfiles de tueste y un cambio de última hora](ES.md) · [Imprimir el ejercicio de una página](Dos-tandas-ES.pdf)

**Working with several coffees?** [Print the four-lot exercise](Four-lot-check.pdf). The order stays at 20 bags and 17 kg. A customer switches one small bag to a different coffee. Fold back the answer and see if each lot can still cover its orders.

The workbook has no macros or external data connections. The PDFs work on paper. All quantities in these exercises are fictional.

## What does “500 g” mean on the order?

Use the net weight of the **roasted coffee to pack**. A shop might instead sell the roast from 500 g of green coffee. Copying that number into the order column applies roast loss twice.

Assume a fixed 500 g green load, 15% loss, no stock and no packing losses.

| What the customer bought | Roasted weight to enter | Full loads |
| --- | ---: | ---: |
| The output of 500 g of green coffee | 425 g in this example | 1 |
| A bag containing 500 g of roasted coffee | 500 g | 2 |

Weigh the output for a real green-weight sale. If the customer wants five drip bags and the rest whole, set aside the coffee for those five portions, allow for actual processing losses, then weigh what remains. An approximate count of drip bags for the whole roast cannot tell you the fill weight of one bag.

**分装前先核对重量。** 生豆 500 克按假设失重 15% 只出约 425 克熟豆。若订单按生豆计价，先确认实际出豆量和各袋净重。若承诺的是 500 克熟豆，按同样假设一锅还差 75 克。

**Try a case in your browser.** Each link starts with fictional orders. No sign-in or file upload. Open a fresh tab for each case.

| Packing question | What to try |
| --- | --- |
| [Can I fit a fourth 250 g bag?](https://bag-to-batch.garden-mite-6103.chatgpt.site/#fourth-bag) | Try 200 g of ready coffee against a 1 kg green load. |
| [How does 17 kg turn into five batches?](https://bag-to-batch.garden-mite-6103.chatgpt.site/#coffee-switch) | Switch one 250 g bag to a different coffee, then check stock. |
| [Why do 20 bags and 42 pieces weigh the same?](https://bag-to-batch.garden-mite-6103.chatgpt.site/#repack) | Take out two drip bags. Check the 10 g margin. |
| [Does one refill tin equal four bags?](https://bag-to-batch.garden-mite-6103.chatgpt.site/#refill) | Compare the packing lists, then add two small bags. |

## Try one change

1. Open the workbook. Set **D8** to **0** to see the initial order. Eight whole-bean and four filter-ground 12 oz bags plus two 5 lb bags weigh 19 lb.
2. Leave **C12** at 2 lb of usable loose roast, **C13** at 15% expected loss and **C14** at 10 lb green per full batch. Two batches yield the 17 lb you need.
3. Change **D8** to **1** for one late 5 lb bag. The twelve retail bags stay the same. You now need three wholesale bags and three full batches.

| One coffee | Before | After |
| --- | ---: | ---: |
| Bags to fill | 14 | 15 |
| Total ordered | 19 lb | 24 lb |
| Roasted weight still needed | 17 lb | 22 lb |
| Minimum green weight, approximately | 20 lb | 25.8824 lb |
| Green weight in full batches | 20 lb | 30 lb |
| Extra roast from those batches | 0 lb | 3.5 lb |

The sheet is deliberately small. Edit the yellow cells for these three packing lines only. Enter loss as a percentage, for example **15%**. Keep separate coffees and delivery windows on separate copies. Count stock only once.

## Test the decision on a past order

The initial plan has no margin. Try changing the expected loss to **16%**. Two 10 lb batches yield 16.8 lb. Even before the call, the plan is 0.2 lb short. The extra bag no longer changes the number of full batches. Restore 15% after the check.

If you work in grams, take the [A4 handout](Shared-roaster-EN-FR.pdf) to the packing bench. Four 250 g bags and three 1 kg bags, less 600 g available, require 3,400 g. At 15% loss two full 2 kg loads cover that exactly. If 100 g of that stock was already promised, you needed a third load all along.

**En français** — [Imprimez la fiche](Shared-roaster-EN-FR.pdf). Reprenez une commande passée. Vérifiez la quantité de café déjà disponible et le nombre de broches avant de confirmer le créneau. Les chiffres servent uniquement à illustrer le calcul.

For either example, check actual yield, existing commitments, time between batches and rest requirements before agreeing to a dispatch date. Full loads are a planning assumption. Follow your own equipment limits and operating procedures.

## Check one coffee at a time

For the four-lot exercise, imagine you have 5 kg of green coffee each of A, B, C and D, with a 15% loss and no loose roasted stock. Each coffee starts with four 1 kg bags and one 250 g bag to fill. Then switch the 250 g bag of D to A. You still have the right **total** weight. A is 250 g short while D has 250 g left.

Check the green supply of each coffee separately. The planner shows how much green coffee the order needs. It does not know what green coffee you have on hand. If you can only run full 5 kg loads you would need five loads, including two of A. Only one load of A is available in this example. Finding 250 g of uncommitted roasted A would bring the plan back to four loads.

## Coffee packing worksheet · English and 繁體中文

[Get the editable packing worksheet and two printable PDFs](https://github.com/chuangyuchen94/coffee-roast-planning-sheet/releases/tag/packing-v1). Compare **20 × 227 g bags** with **40 × 113 g bags and two 10 g drip bags**. Both total 4,540 g. Keep the grind and packing lines separate even if the weight matches.

[Open the prepared order](https://bag-to-batch.garden-mite-6103.chatgpt.site/#repack) and click **Leave out drip bags**. One batch now covers the order by just 10 g. Try the same check on a past order using your usual batch size and loss.

<details>
<summary>Rebuild this example by entering two rows</summary>

Open the [standard planner](https://bag-to-batch.garden-mite-6103.chatgpt.site/#guide) in a new tab, then choose **Use my orders**. Paste just these two fictional lines in place of the sample.

```csv
Lot A,40,113,g,Whole bean,Shop
Lot A,2,10,g,Filter,Drip bag
```

1. Select **Check rows**, then **Use these orders**. Switch the results to **kg**.
2. Open **Check settings**. Set **Full green load** to **5** and its **Weight unit** to **kg**. Changing the result display alone leaves the batch size as it was. Set **Default roast loss** to **15** and apply.
3. In the Lot A row, choose **Adjust**. Enter **280** with **Stock unit** set to **g** and select **Update plan**.
4. Check the two views. **Roast plan** shows a need for 4.26 kg after stock, 10 g more than a full batch yields. **Pack list** separates the 40 whole-bean bags from the two filter portions. The source label “Drip bag” identifies the second line.

</details>

If the drip bags are already packed, leave that line out and keep their stock separate. Check real yields, fill weights and grinding losses before changing a production schedule.

**分裝練習**　[直接試算](https://bag-to-batch.garden-mite-6103.chatgpt.site/#repack)，按 **Leave out drip bags** 後，這一鍋就夠了，還剩 10 公克。也可以下載上方的繁體中文 PDF，或開啟試算表的「繁體中文」分頁。大包改小包，再另加兩包濾掛，總重不變卻要多裝 22 件。所有數量都是模擬範例。若濾掛已有獨立的成品庫存，請分開計算。

## Reproduce the numbers

Use the same weight unit throughout. Subtract ready, uncommitted stock from the order and stop at zero. Divide the shortfall by the expected roasted yield of one full load, then round up to a whole number of loads. Surplus here counts only extra coffee from new batches.

The optional Python 3 script uses exact fractions for the calculation. It has no dependencies. Running it with no arguments checks seven examples, including the two cases above. With five arguments it compares a plan before and after an extra order. Supply ordered weight, available roast, green per batch, loss in percent and added weight in that order.

```sh
python3 check.py
python3 check.py 19 2 10 15 5
python3 check.py 4000 600 2000 15 1000
```

## About this project

I maintain Bag to Batch. The [companion browser exercise](https://bag-to-batch.garden-mite-6103.chatgpt.site/#guide) handles several coffees and splits the packing list by grind. It also presents a proposed paid offline edition. Everything in this repository works independently, without signing up or making a payment.

If this disagrees with a production sheet, an issue with made-up weights and your expected batch count is useful. Please keep customer details, original exports and private order data out of public issues.
