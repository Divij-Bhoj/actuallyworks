def wait(n):
    return min(2 ** n, 45)


def should_retry(code):
    return code in (429, 502, 503)
