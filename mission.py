class Mission:
    def __init__(self, name: str, xp_reward: int):
        self.name = name
        self.xp_reward = xp_reward
        self.completed = False

    def complete(self, player):
        if self.completed:
            print(f"❌ '{self.name}' já foi concluída hoje!")
            return
        
        self.completed = True
        print(f"✅ Missão concluída: {self.name}")
        player.add_xp(self.xp_reward)