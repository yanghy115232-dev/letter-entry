import os
os.makedirs("/output",exist_ok=True)
text="Company: Pocket Postcards, AI-made postcards from your photos, $4 each. Letter: Dear Mrs. Chen, your Tuesday market photo deserved better than a phone screen, so I printed the persimmons exactly as orange as you laughed. First card is $4, reply YES and I mail it Friday. Human pick: not yet recorded. Postman: pending."
open("/output/entry.txt","w",encoding="utf-8").write(text)
