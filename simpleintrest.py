import sys
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100
def main():
    principal = 50000
    rate = 5
    time = 3
    if len(sys.argv) == 4:
        principal = float(sys.argv[1])
        rate = float(sys.argv[2])
        time = float(sys.argv[3])
    interest = simple_interest(principal, rate, time)
    print(f"Simple Interest for Principal: {principal}, Rate: {rate}%, Time: {time} years is: {interest}")
if __name__ == "__main__":
    main()