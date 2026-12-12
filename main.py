# Wallet-after-payday one-liner: rent, root canal, Costco, $6.42 left.
import os

ENTRY = "Payday me held $1,962.42 and felt invincible; rent grabbed $1,150, Dr. Patel's root canal drilled out $420, and a 'quick' Costco trip carted off $386 \u2014 I now babysit $6.42 and a car-wash coupon."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
