import json
import sys

from command_processor import Command, CommandProcessor


def load_commands(path):
    with open(path, encoding="utf-8") as f:
        return [Command(d["command_id"], d["player_id"], d["amount"]) for d in json.load(f)]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/commands.json"
    proc = CommandProcessor()
    for cmd in load_commands(path):
        proc.process(cmd)
    print(f"\nОбработано уникальных команд: {len(proc.history)}, "
          f"ёмкость таблицы: {proc.history.capacity}")
    for player, balance in sorted(proc.accounts.items()):
        print(f"  счёт {player}: {balance}")


if __name__ == "__main__":
    main()
