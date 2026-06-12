def formatarr(arr) -> str:
    return '\n'.join(''.join('#' if x else '.' for x in row) for row in arr)
