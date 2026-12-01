from command_processor import Command, Record, APPLIED, DUPLICATE, CONFLICT, INVALID


class BaselineProcessor:
    def __init__(self):
        self.history = []
        self.accounts = {}

    def process(self, cmd: Command):
        if not isinstance(cmd.amount, int) or isinstance(cmd.amount, bool) or cmd.amount <= 0:
            return INVALID, None
        for cid, rec in self.history:
            if cid == cmd.command_id:
                if rec.player_id == cmd.player_id and rec.amount == cmd.amount:
                    return DUPLICATE, rec.balance
                return CONFLICT, None
        balance = self.accounts.get(cmd.player_id, 0) + cmd.amount
        self.accounts[cmd.player_id] = balance
        self.history.append((cmd.command_id, Record(cmd.player_id, cmd.amount, balance)))
        return APPLIED, balance
