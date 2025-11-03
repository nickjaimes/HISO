class HIMSAdapter:
    def __init__(self):
        self.memory = []
    def update(self, ctx, best):
        self.memory.append({'ctx': ctx, 'best': best})
