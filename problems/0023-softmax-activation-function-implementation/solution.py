import math
from decimal import Decimal
def softmax(scores: list[float]) -> list[float]:
    # Your code here
    minima = min(scores)
    summ = sum([Decimal(str(math.e))**Decimal(str(i-minima)) for i in scores])
    return ([float(Decimal(str(math.e))**Decimal(str(i-minima))/summ) for i in scores])