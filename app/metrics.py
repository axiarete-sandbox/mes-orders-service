# pool saturation gauge (demo)
def pool_saturation(pool):
    s = pool.get_stats()
    return s['pool_size'] / max(s['pool_max'], 1)
