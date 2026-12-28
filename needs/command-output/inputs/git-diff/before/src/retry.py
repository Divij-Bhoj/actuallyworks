def wait(n):
    return min(2 ** n, 30)


def should_retry(code):
    return code in (502, 503)
