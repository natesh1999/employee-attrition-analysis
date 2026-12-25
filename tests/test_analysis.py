import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import analysis


class PipelineTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = analysis.load_and_validate(ROOT / "employees.csv")
        cls.con = analysis.build_database(cls.df)
        cls.results = analysis.run_queries(cls.con)

    @classmethod
    def tearDownClass(cls):
        cls.con.close()

    def test_star_schema_keeps_every_employee(self):
        count = self.con.execute("SELECT COUNT(*) FROM employee_view").fetchone()[0]
        self.assertEqual(count, len(self.df))

    def test_leavers_add_up(self):
        self.assertEqual(self.results["department_scorecard"].leavers.sum(), (self.df.attrition == "Yes").sum())

    def test_four_income_quartiles(self):
        self.assertEqual(len(self.results["income_quartiles"]), 4)


if __name__ == "__main__":
    unittest.main()
