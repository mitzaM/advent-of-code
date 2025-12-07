START = 50
LIMIT = 100
OPS = {
    'L': lambda x, y: (x - y) % LIMIT,
    'R': lambda x, y: (x + y) % LIMIT,
}

def password():
    pwd, nr = 0, START
    with open('input', 'r') as f:
        while move := f.readline().strip():
            nr = OPS[move[0]](nr, int(move[1:]))
            if nr == 0:
                pwd += 1
    return pwd

if __name__ == "__main__":
    print(password())

