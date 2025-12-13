def process_range(range_str, total):
    start, end = range_str.split('-')
    for i in range(int(start), int(end) + 1):
        s = str(i)
        if s[:len(s)//2] == s[len(s)//2:]:
            total += i
    return total
        
def id_total():
    t = 0
    with open('puzzle', 'r') as f:
        for r in f.readline().strip().split(','):
            t = process_range(r, t)
    return t

if __name__ == "__main__":
    print(id_total())

