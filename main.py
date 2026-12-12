def main():
    line = (
        "At 1%, my phone survives for hours — until I open Maps, "
        "then it dies like, 'You're lost in life too, bro.'"
    )
    print(line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
