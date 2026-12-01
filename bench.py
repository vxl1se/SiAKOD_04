import random
import time

from baseline import BaselineProcessor
from command_processor import Command, CommandProcessor


def make_commands(n, seed=0):
    rnd = random.Random(seed)
    cmds = [Command(f"cmd-{i}", f"p{rnd.randint(0, 99)}", rnd.randint(1, 100)) for i in range(n)]
    repeats = [rnd.choice(cmds) for _ in range(n // 4)]  # ~20% повторов
    out = cmds + repeats
    rnd.shuffle(out)
    return out


def run(proc, cmds):
    t = time.perf_counter()
    for c in cmds:
        proc.process(c)
    return time.perf_counter() - t


if __name__ == "__main__":
    print(f"{'n':>7} {'эталон, с':>11} {'таблица, с':>11} {'проб/операцию':>14}")
    for n in (1000, 2000, 4000, 8000):
        cmds = make_commands(n)
        base, mine = BaselineProcessor(), CommandProcessor(log=lambda m: None)
        tb, tm = run(base, cmds), run(mine, cmds)
        assert base.accounts == mine.accounts
        print(f"{n:>7} {tb:>11.4f} {tm:>11.4f} {mine.history.probes / len(cmds):>14.2f}")
