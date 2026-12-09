"""Модуль с реализацией базовых алгоритмов по блок-схемам."""

def reverse_number(n):
    rev = 0
    while True:
        if n > 0:
            digit = n % 10
            rev = rev * 10 + digit
            n = n // 10
        else:
            return rev


def gcd(a, b):
    while True:
        if b != 0:
            temp = b
            b = a % b
            a = temp
        else:
            return a


def is_prime(n):
    if n <= 1:
        return False
    else:
        d = 2
        while True:
            if d*d <= n:
                if n % d == 0:
                    return False
                else:
                    d = d + 1
            else:
                return True


def fibonacci(n):
    if n == 0:
        return 0
    prev = 0
    curr = 1
    i = 1
    while i < n:
        nxt = prev + curr
        prev = curr
        curr = nxt
        i = i + 1
        
    return curr


def max_increasing_len(arr):
    if len(arr) == 0:
        return 0
    else:
        cur = 1
        best = 1
        i = 1
        while True:
            if i < len(arr):
                if arr[i] > arr[i - 1]:
                    cur += 1
                    best = max(best, cur)
                    i += 1
                else:
                    cur = 1
                    best = max(best, cur)
                    i += 1
            else:
                return best


def sqrt_newton(n, eps=1e-6):
    if n == 0:
        return 0.0
    else:
        x = n / 2
        while True:
            if abs(x*x - n) > eps:
                x = 0.5 * (x + n / x)
            else:
                return x


def second_max(arr):
    if len(arr) < 2:
        return None
    else:
        m1 = -10**9
        m2 = -10**9
        i = 0
        while True:
            if i < len(arr):
                if arr[i] > m1:
                    m2 = m1
                    m1 = arr[i]
                    i += 1
                elif m2 < arr[i] < m1:
                    m2 = arr[i]
                else:
                    i += 1
            else:
                return m2


def count_primes_up_to(n):
    cnt = 0
    num = 2
    while num <= n:
        is_p = True
        d = 2
        while d * d <= num and is_p:
            if num % d == 0:
                is_p = False
            d += 1
        if is_p:
            cnt += 1
        num += 1
    return cnt


if __name__ == "__main__":
    print("+++++++")
    