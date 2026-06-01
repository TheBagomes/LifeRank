class Player:
    def __init__(self, name: str):
        self.name = name
        self.xp = 0
        self.level = 1

    def add_xp(self, amount: int):
        self.xp += amount
        self._check_level_up()
        print(f"+{amount} XP! Total: {self.xp} XP")

    def _check_level_up(self):
        xp_needed = self.level * 1000
        if self.xp >= xp_needed:
            self.level += 1
            print(f"🎉 LEVEL UP! Você agora é nível {self.level}!")

    def status(self):
        xp_needed = self.level * 1000
        print(f"\n👤 {self.name} | Nível {self.level} | {self.xp}/{xp_needed} XP\n")
        