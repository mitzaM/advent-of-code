START = 50
LIMIT = 100
OPS = {
    'L': lambda x, y: x - y,
    'R': lambda x, y: x + y,
}

def process_move(move, password, current_nr):
    rot = int(move[1:])
    password = password + rot // LIMIT
    rot = rot % LIMIT
    new_nr = OPS[move[0]](current_nr, rot)
    if current_nr != 0 and (new_nr < 0 or new_nr > LIMIT):
        password += 1
    current_nr = new_nr % LIMIT
    if current_nr == 0:
        password += 1
    return password, current_nr

def password():
    pwd, nr = 0, START
    with open('puzzle', 'r') as f:
        while move := f.readline().strip():
            pwd, nr = process_move(move, pwd, nr)
    return pwd

if __name__ == "__main__":
    print(password())

