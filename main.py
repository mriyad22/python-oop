
# def print_hi(name):
#
#     print(f'Hi, {name}')
#
#
#
# if __name__ == '__main__':
#     print_hi('Riyad')




"""
PROJECT***
9. Document Exporter (PDF, CSV, JSON)
    Create a tool to export the same data into different formats.

        Classes: PdfExporter, CsvExporter, JsonExporter
        Common Method: export(data, filename)
        Challenge:
            1. Each class should take data (in the form of a dictionary or list) and generate an output format (or string) specific to its own style.
            2. Create a function named 'download_report(exporter, data, filename)' that can accept any exporter object.

        Practice Tip:
            Focus on calling the common method directly, rather than checking the object type (e.g., using 'isinstance').
            Try adding at least one new class to each project later on, and verify that it works without requiring any changes to the core functions or loops.
"""


# class PdfExporter:
#     def export(self, data, filename):
#         lines = [f"==== PDF EXPORTER {filename} ===="]
#         for row in data:
#             formatted_row = ' | '.join(f"{k}: {v}" for k, v in row.items())
#             lines.append(formatted_row)
#         lines.append(f"====END PDF EXPORTER====")
#         return '\n'.join(lines)
#
#
#
#
#
# def download_report(exporter, data, filename):
#     print(f"Report is being created ({filename})")
#     exported_output = exporter.export(data, filename)
#     print(exported_output)
#     print('-' * 40)
#
# sales_data = [
#     {'item':'laptop', 'qty': 2, 'price': 10000},
#     {'item':'keyboard', 'qty': 3, 'price': 1500},
#     {'item':'mouse', 'qty':1, 'price': 2000}
# ]
# download_report(PdfExporter(), sales_data, 'sales_report.pdf')







"""
*********** JSON in python
"""


import json


# # Json data
# x = '{"name":"Json", "age":30, "city":"new York"}'
#
# y = json.loads(x)   #---> convert json data to python using json.loads()
#
#
# print(y)



#------> Convert Python to Json

# dic = {
#     "name" : "Json",
#     "age" : 30,
#     "city" : "new York"
# }
#
# #---> Convert python to Json
# y = json.dumps(dic)
# print(y)




x = {
  "name": "রিয়াদ",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

y = json.dumps(x, indent=4, separators=(',', ' = '), ensure_ascii=False)
print(y)