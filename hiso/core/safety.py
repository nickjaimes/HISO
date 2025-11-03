class Safety:
    def __init__(self, allowlist=None, logger=print):
        self.allowlist = set(allowlist or [])
        self.log = logger
        self.violations = 0
    def pass_check(self, candidate):
        # Minimal: allow all for demo
        return True
    def kill_switch(self, reason, metrics):
        self.violations += 1
        self.log(f"[HIG] Kill-switch: {reason} :: metrics={metrics}")
