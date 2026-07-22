from random import randint as ri

def number_guesser() -> None:
    while True:
        try:
            min_num: int = int(input("Enter the minimum value of the interval: "))
            max_num: int = int(input("Enter the maximum value of the interval: "))

            if min_num >= max_num:
                raise ValueError('Interval is not valid')
            rand_num = ri(min_num, max_num)
            attempts = 0

            while True:
                try:
                    inp = input("Enter the number to guess (q to quit): ").strip().lower()
                    if inp in ('q','quit','exit','stop'):
                        print(f'Thanks for playing! Current attempts: {attempts}')
                        return

                    num: int = int(inp)
                    attempts += 1

                    if num < min_num or num > max_num:
                        raise ValueError('Value does not belong to the interval')

                    if num == rand_num:
                        print(f'Congratulations! You guessed the number in {attempts} attempts!')
                        break
                    elif num < rand_num:
                        print(f'Number is too low! Current attempts {attempts}.')
                    else:
                        print(f'Number is too high! Current attempts {attempts}.')

                except ValueError as err:
                    print(f'\n[Error] {err}. Entered number must be a valid integer between the interval.\n')
            break
        except ValueError as err:
            print(f'\n[Error] {err}. You must enter a valid integer value.\n')
        except (KeyboardInterrupt, EOFError):
            print("\nGame interrupted. Exiting gracefully...")
            return

if __name__ == '__main__':
    number_guesser()