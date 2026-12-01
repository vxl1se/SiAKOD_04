import unittest

from command_processor import (Command, CommandProcessor, APPLIED, DUPLICATE,
                               CONFLICT, INVALID)

quiet = lambda msg: None


class ProcessorTests(unittest.TestCase):
    def setUp(self):
        self.p = CommandProcessor(log=quiet)

    def test_first_application(self):
        self.assertEqual(self.p.process(Command("c1", "a", 10)), (APPLIED, 10))

    def test_repeat_after_other_credits(self):
        self.p.process(Command("c1", "a", 10))
        self.p.process(Command("c2", "a", 5))
        self.assertEqual(self.p.process(Command("c1", "a", 10)), (DUPLICATE, 10))
        self.assertEqual(self.p.accounts["a"], 15)

    def test_conflict_player(self):
        self.p.process(Command("c1", "a", 10))
        self.assertEqual(self.p.process(Command("c1", "b", 10)), (CONFLICT, None))
        self.assertNotIn("b", self.p.accounts)
        self.assertEqual(self.p.accounts["a"], 10)
        self.assertEqual(len(self.p.history), 1)

    def test_conflict_amount(self):
        self.p.process(Command("c1", "a", 10))
        self.assertEqual(self.p.process(Command("c1", "a", 11)), (CONFLICT, None))
        self.assertEqual(self.p.accounts["a"], 10)
        self.assertEqual(self.p.history.get("c1").amount, 10)  # история не изменилась

    def test_invalid_amount(self):
        for bad in (0, -5):
            self.assertEqual(self.p.process(Command("x", "a", bad)), (INVALID, None))
        self.assertEqual(len(self.p.history), 0)
        self.assertEqual(self.p.accounts, {})

    def test_many_commands_with_resize(self):
        for i in range(300):
            self.assertEqual(self.p.process(Command(f"c{i}", "a", 1)), (APPLIED, i + 1))
        self.assertEqual(self.p.process(Command("c0", "a", 1)), (DUPLICATE, 1))
        self.assertEqual(self.p.accounts["a"], 300)


if __name__ == "__main__":
    unittest.main()
