import random, datetime
def sales(n, seed, start=datetime.date(2026,1,2), days=180):
    R = random.Random(seed)
    cities = ["София", "Пловдив", "Варна", "Плевен", "Бургас"]
    prods = [("Лаптоп", 1200, "Компютри"), ("Таблет", 400, "Компютри"), ("Монитор", 300, "Периферия"), ("Мишка", 25, "Периферия"), ("Клавиатура", 45, "Периферия"), ("Слушалки", 80, "Аксесоари")]
    sellers = ["Иво", "Ема", "Петя", "Калин", "Мира"]
    out = []
    for i in range(n):
        d = start + datetime.timedelta(days=R.randrange(days))
        c = R.choices(cities, [5, 3, 3, 2, 2])[0]
        p, pr, cat = R.choices(prods, [2, 3, 3, 5, 4, 4])[0]
        q = R.randint(1, 3) if pr >= 300 else R.randint(1, 12)
        out.append([d, c, p, cat, R.choice(sellers), q, pr, q * pr])
    out.sort(key=lambda r: r[0])
    return out
