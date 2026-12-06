def solution(number: int, word: str) -> str:
    if number <= 0 or not word:
        return ""

    word = word[:number]
    result = []

    for ch in word:
        if not result or ch != result[-1]:
            result.append(ch)

    return "".join(result)


def main():
    number = int(input().strip())
    word = input().strip()
    print(solution(number, word))


if __name__ == "__main__":
    main()
