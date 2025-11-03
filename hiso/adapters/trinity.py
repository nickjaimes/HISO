class TrinityAdapter:
    def propose(self, ctx, policies, k=3):
        res = []
        for p in policies:
            res.append({'policy': p, 'ctx_digest': hash(str(ctx))%100000})
        return res[:k]
