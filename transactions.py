#\bin\bash\python3
import xml.etree.ElementTree as PyEt
import re

tree = PyEt.parse("modified_sms_v2.xml")
root = tree.getroot()
transaction_count = 0
transactions_sent_count = 0

received_rgx = re.compile(r'You have received (\d+) RWF')
sent_rgx = re.compile(r'Your payment of ([\d,]+) RWF')

received_amt = 0
sent_amt = 0

for sms in root.findall("sms"):
    body = sms.get("body")

    received = received_rgx.search(body)
    if received:
        amount = int(received.group(1))
        received_amt += amount
        transaction_count = transaction_count + 1
        
        

    sent = sent_rgx.search(body)
    if sent:
        amount = int(sent.group(1).replace(",", ""))
        sent_amt += amount
        transactions_sent_count = transactions_sent_count + 1




print("\n", "-" * 5, "INCOME", "-" * 5, "\n")
print(f"You Have Received {received_amt:,} RWF  \nTotal Received Transactions: {transaction_count}" )
print("\n")

print(f"You have sent:     {sent_amt:,} RWF \nTotal Sent Transactions: {transactions_sent_count}")
print("\n")

