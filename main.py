from focar import move_forward, stop


def main():
    # Stage 1
    move_forward(duration=1.5)
    stop(duration=1)


if __name__ == "__main__":
    main()