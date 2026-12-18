# 1. == と is の違い（リストでの比較）
a = [1, 2, 3]
b = [1, 2, 3]  # aと同じ値を持つが、別のオブジェクトとして作成
c = a          # aと同じオブジェクトを参照

print("a == b:", a == b)  # 値が同じなので True
print("a is b:", a is b)  # メモリ上の別物なので False
print("a is c:", a is c)  # 同じオブジェクトを指しているので True

# 2. None との比較推奨される書き方）
x = None
print("x is None:", x is None)          # True
print("x is not None:", x is not None)  # False
