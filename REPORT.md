# AskMate: my report

My live app: https://askmate-karthikhgowdas27.onrender.com

## What AskMate does
AskMate is a chat assistant for HomeShine, a shop that sells toilets, basins, sinks, bathtubs and taps. Customers ask in plain words, even with typing mistakes, and it gives the right product, price and branch stock. If the shop does not sell something, it should say no honestly, and it sends discount questions to the owner.

## My numbers
On the 30 basic questions (python eval.py): right answers (X)%, honest no (X)%, confident mistakes (X).
On the 40 questions about the whole catalogue (python eval_full.py): right answers 88%, honest no 38%, confident mistakes 1.
Speed (python speedtest.py): p50 is (X) ms and p95 is (X) ms.


## What was hardest, and how I solved it
The hardest part was turning the PDF catalogue into clean products. Letters were missing, some codes were only in the card's text, and two basins shared the code TCB 103. I fixed the text first, then read the code, price and name step by step, and kept a list of every rejected card with its reason. That gave 224 clean products, and the list showed me the shared code, which only the owner can correct.

## What I would build next
I would fix the honest no first, because 38% is too low. When a customer asked for mirrors, AskMate answered with a kitchen sink that has a mirror finish. I would make it say no when the customer's main word does not match a product's name or category.