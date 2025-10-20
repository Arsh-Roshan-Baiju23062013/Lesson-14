def tc(billamount, tippercent):
    total=billamount*(1+0.1*tippercent)
    total = round(total, 2)    
    print(f"Please pay: ${total}")
tc(150, 20)