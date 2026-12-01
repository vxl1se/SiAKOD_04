from dataclasses import dataclass

from double_hash_table import DoubleHashTable, fnv1a, djb2

APPLIED = "applied"
DUPLICATE = "duplicate"
CONFLICT = "conflict"
INVALID = "invalid"


@dataclass(frozen=True)
class Command:
    command_id: str
    player_id: str
    amount: int


@dataclass(frozen=True)
class Record:
    player_id: str
    amount: int
    balance: int


class CommandProcessor:
    def __init__(self, log=print):
        self._log = log
        self.history = DoubleHashTable(fnv1a, djb2, on_event=log)
        self.accounts = {}

    def process(self, cmd: Command):
        """Возвращает (статус, баланс или None)."""
        if not isinstance(cmd.amount, int) or isinstance(cmd.amount, bool) or cmd.amount <= 0:
            self._log(f"[{cmd.command_id}] отклонена: сумма должна быть положительной")
            return INVALID, None

        rec = self.history.get(cmd.command_id)
        if rec is None:
            balance = self.accounts.get(cmd.player_id, 0) + cmd.amount
            self.accounts[cmd.player_id] = balance
            self.history.put(cmd.command_id, Record(cmd.player_id, cmd.amount, balance))
            self._log(f"[{cmd.command_id}] применена: {cmd.player_id} +{cmd.amount}, баланс {balance}")
            return APPLIED, balance

        if rec.player_id == cmd.player_id and rec.amount == cmd.amount:
            self._log(f"[{cmd.command_id}] повтор: возвращён сохранённый баланс {rec.balance}")
            return DUPLICATE, rec.balance

        self._log(f"[{cmd.command_id}] конфликт: ID уже использован с другими полями")
        return CONFLICT, None
