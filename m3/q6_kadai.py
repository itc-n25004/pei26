# 関数定義
def puts(text_list, mold): return lambda num: [
    mold(input(text_list[i])) for i in range(num)]


def display(text_list, num): return [
    print(text_list[i]) for i in range(num)]


def identity(i): return i
def is_passed(point): return "合格" if point > 60 else "不合格"
def is_absence(absence): return "出席OK" if absence <= 3 else "出席不足"
def is_assigment(assigment): return "提出済" if assigment == "y" else "未提出"


# 入力定義
ask = ["学籍番号:", "点数:", "欠席数:", "課題の提出(y/n):"]

result = puts(ask[:3], int)(3)
assigment = puts([ask[3]], str)(1)
data = [*result, *assigment]
def_list = [identity, is_passed, is_absence, is_assigment]

# 出力
list_result = [f"{ask} {df(dt)}" for ask, dt, df in zip(ask, data, def_list)]
display(list_result, 4)
