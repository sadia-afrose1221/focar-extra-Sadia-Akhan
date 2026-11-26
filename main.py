from focar import move_forward, stop, turn_right


def main()
    length_duration = 1.5
    width_duration = 1.0
    turn_duration = 0.6

    
    move_forward(duration=length_duration)
    stop(duration=1)
    turn_right(duration=turn_duration)
   
    move_forward(duration=width_duration)
    stop(duration=1)
    turn_right(duration=turn_duration)

   
    move_forward(duration=length_duration)
    stop(duration=1)
    turn_right(duration=turn_duration)

   
    move_forward(duration=width_duration)
    stop(duration=1)


if __name__ == "__main__":
    main()