import pandas as pd
df = pd.read_csv("raw-ledger.csv")

#Filter unused data
#Remove unnecessary columns, remove rows where Description is not associated to an electricity bill
df = df.drop(columns=["Date","Paid By","Payment","Balance"])
df = df[df.Description.str.startswith("Electricity")]