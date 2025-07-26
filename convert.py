import json
from datetime import datetime
# Load the single_row.json data
with open('single_row.json', 'r', encoding='utf-8') as f:
    single_row_data = json.load(f)

# Convert to jsonl format
jsonl_data = []
for item in single_row_data:
    instruction = item["instruction"]
    output = item["output"]
    jsonl_data.append({"instruction": instruction, "output": output})
# Save as jsonl file
with open('微调数据集_列车信息.jsonl', 'w', encoding='utf-8') as f:
    for item in jsonl_data:
        f.write(json.dumps(item, ensure_ascii=False) + '\n')
    
print("转换完成，已保存为 '微调数据集_列车信息.jsonl'")