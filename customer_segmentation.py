import csv

with open('marketing_campaign.csv', mode='r', encoding='utf-8') as infile:
    reader = csv.DictReader(infile, delimiter='\t')
    fieldnames = reader.fieldnames + ['Age', 'Total_Spent', 'Customer_Segment']
    
    with open('cleaned_customer_data.csv', mode='w', newline='', encoding='utf-8') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for row in reader:
            if not row['Income'].strip():
                continue
            
            row['Age'] = 2026 - int(row['Year_Birth'])
            
            spend = (float(row['MntWines']) + float(row['MntFruits']) + 
                     float(row['MntMeatProducts']) + float(row['MntFishProducts']) + 
                     float(row['MntSweetProducts']) + float(row['MntGoldProds']))
            row['Total_Spent'] = spend
            
            if spend >= 1000:
                row['Customer_Segment'] = 'High-Value'
            elif spend >= 300:
                row['Customer_Segment'] = 'Medium-Value'
            else:
                row['Customer_Segment'] = 'Low-Value'
                
            writer.writerow(row)

print("Success! 'cleaned_customer_data.csv' file ban gayi hai!")