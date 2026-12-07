from pathlib import Path
import csv, json
base=Path(__file__).resolve().parents[1]; data=base/"data"
with open(data/"customers.csv",newline="",encoding="utf-8") as f: customers=list(csv.DictReader(f))
with open(data/"transactions.json",encoding="utf-8") as f: transactions=json.load(f)
with open(data/"reviews.txt",encoding="utf-8") as f: reviews=[x.strip() for x in f if x.strip()]
print("ONLINE SHOPPING WEBSITE DATA ANALYSIS")
print("CSV customer records:",len(customers),"-> STRUCTURED (fixed rows and columns)")
print("JSON transaction records:",len(transactions),"-> SEMI-STRUCTURED (key-value fields and nested objects)")
print("Text reviews:",len(reviews),"-> UNSTRUCTURED (free-form natural language)")
print("\nSTORAGE COMPARISON")
print("CSV: compact plain text with predictable columns; efficient for tabular records.")
print("JSON: field names and nested structures add some metadata overhead, but provide flexibility.")
print("TXT: simple plain-text storage; record lengths vary and search/indexing may need extra processing.")
print("\nEASE OF ANALYSIS")
print("CSV is generally easiest for tabular analysis because it has a consistent schema.")
print("JSON is machine-readable but nested fields may need parsing.")
print("Free-text reviews are harder because sentiment/topics often require NLP.")
