from focar import blink_led, move_forward, stop, turn_right


def main():
   
    segments = [1.5, 1.0, 1.5, 1.0]
    turn_duration = 0.6

    for index, side_duration in enumerate(segments):
        move_forward(duration=side_duration)
        stop(duration=1)

        if index < len(segments) - 1:
            blink_led(times=3, interval=0.3)
            turn_right(duration=turn_duration)


if __name__ == "__main__":
    main()