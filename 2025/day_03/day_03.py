def process_bank(bank):
    batteries = list(map(int, bank))
    bat1 = max(batteries[:len(batteries)-1])
    bat2 = max(batteries[batteries.index(bat1)+1:])
    return int(f"{bat1}{bat2}")

def joltage():
    total = 0
    with open('puzzle', 'r') as f:
        while bank := f.readline().strip():
            total += process_bank(bank)
    return total

if __name__ == "__main__":
    print(joltage())

