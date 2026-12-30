import csv
import json
import tempfile
import unittest
from pathlib import Path
from openpyxl import load_workbook
from collector.exporters import export

class LiteralTextTest(unittest.TestCase):
    def test_exports(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)
            rows=[{"title":"=1+1","amount":-4}]
            cols=["title","amount"]
            export(rows,path/"data.xlsx",cols)
            workbook=load_workbook(path/"data.xlsx")
            self.assertEqual(workbook["Data"]["A2"].value,"=1+1")
            self.assertEqual(workbook["Data"]["A2"].data_type,"s")
            self.assertEqual(workbook["Data"]["B2"].value,-4)
            export(rows,path/"data.csv",cols)
            with (path/"data.csv").open(encoding="utf-8-sig") as handle:
                row=next(csv.DictReader(handle))
                self.assertEqual(row["title"],"'=1+1")
                self.assertEqual(row["amount"],"-4")
            export(rows,path/"data.json",cols)
            self.assertEqual(json.loads((path/"data.json").read_text())[0]["title"],"=1+1")
