from selenium import webdriver
from selenium.webdriver.common.by import By
import json
import os
import time

driver = webdriver.Chrome()

file_path = os.path.abspath('table.html')

driver.get(file_path)

header = driver.find_elements(By.XPATH,"//table/thead/tr/th")
print(header)
headers_name = [i.text.strip() for i in header ]
print("Table_Column_Name :-",headers_name)

find_row = driver.find_elements(By.XPATH,"//table/tbody/tr")

all_data = []

for row in find_row:
    cells = row.find_elements(By.TAG_NAME,'td')
    row_data = [cell.text.strip() for cell in cells]
    # if row_data and len(row_data) < len(headers_name):
    data_dict = dict(zip(headers_name, row_data))
        # data_dict = dict(zip(headers_name, row_data[:len(headers_name)]))
    all_data.append(data_dict)


json_file = "extract_data_from_table.json"
with open(json_file, "w", encoding="utf-8") as f:
    # json.dump(all_data, f)
    json.dump(all_data, f, indent=4)

print(f" Data saved to {json_file}")
time.sleep(8)


driver.quit()