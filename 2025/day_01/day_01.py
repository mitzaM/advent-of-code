START = 50
LIMIT = 100
OPS = {
    'L': lambda x, y: x - y,
    'R': lambda x, y: x + y,
}

def password():
    pwd, nr = 0, START
    with open('puzzle', 'r') as f:
        while move := f.readline().strip():
            rot = int(move[1:])
            pwd, rot = pwd + rot // LIMIT, rot % LIMIT
            new_nr = OPS[move[0]](nr, rot)
            if nr != 0 and (new_nr < 0 or new_nr > LIMIT):
                pwd += 1
            nr = new_nr % LIMIT
            if nr == 0:
                pwd += 1
    return pwd

if __name__ == "__main__":
    print(password())

