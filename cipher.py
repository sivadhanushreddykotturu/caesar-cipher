"""Caesar shift cipher."""
import sys


def shift(text, n):
    out = []
    for ch in text:
        if ch.isupper():
            out.append(chr((ord(ch) - 65 + n) % 26 + 65))
        elif ch.islower():
            out.append(chr((ord(ch) - 97 + n) % 26 + 97))
        else:
            out.append(ch)
    return "".join(out)


def main():
    try:
        mode, n, text = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    except (IndexError, ValueError):
        print('Usage: python cipher.py <encrypt|decrypt> <shift> "text"')
        return
    print(shift(text, n if mode == "encrypt" else -n))


if __name__ == "__main__":
    main()
