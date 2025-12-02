from config import load_input

def p1(input_data: list[str], start_pos = 50):
    curr = start_pos
    pw_count = 0
    for row in input_data:
        mult = 2 * (row[0] == 'R') - 1
        steps = int(row[1:])
        curr += mult * steps
        while curr > 99:
            curr -= 100
        while curr < 0:
            curr += 100

        pw_count += (curr == 0)
    return pw_count

def p2(input_data: list[str], start_pos = 50):
    curr = start_pos
    pw_count = 0
    for row in input_data:
        mult = 2 * (row[0] == 'R') - 1
        steps = int(row[1:])
        prev = curr
        curr += mult * steps
        pw_count += (curr == 0)
        if curr > 99:
            pw_count += curr//100
        if curr < 0:
            pw_count+=(curr//-100) + (prev != 0)
        curr %= 100
    return pw_count

if __name__ == '__main__':
    input_data = load_input(day=1).strip().split('\n')
    print(p1(input_data))
    print(p2(input_data))

