import pandas as pd
import json

df = pd.read_excel('Baik_Arabia_Menu_Image_Prompts.xlsx', sheet_name='Menu Image Prompts')
print("Columns:", df.columns.tolist())
records = df.to_dict(orient='records')
with open('menu_data.json', 'w') as f:
    json.dump(records, f, indent=2)
print(f"Exported {len(records)} records.")
