with open("input", "r") as file: 
    barcodes = [line.strip() for line in file]

def calculate_instructions(barcodes):
    total = 0
    for barcode in barcodes: 
        total += min_instructions_required(barcode)
    return total

def min_instructions_required(barcode):
    for num_instructions in range(1,len(barcode) + 1):
        gridski = construct_gridski(num_instructions, barcode)
        if is_valid_gridski(gridski):
            return num_instructions
    return -999999999999999999999

def construct_gridski(num_instructions, barcode):
    i = 0
    gridski = [] 
    while i < len(barcode):
        row = barcode[i:i+num_instructions]
        i += num_instructions
        gridski.append(row)
    while len(gridski[len(gridski)-1]) < num_instructions:
        gridski[len(gridski)-1] += '?'
    return gridski

def is_valid_gridski(gridski):
    for i in range(len(gridski[0])): 
        seen = set()
        for j in range(len(gridski)): 
            if gridski[j][i] != '?':
                seen.add(gridski[j][i])
        if len(seen) > 1:
            return False
    return True

def part2(barcodes):
    megacode = ""
    for code in barcodes: 
        megacode += code
    return calculate_instructions([megacode])

print(calculate_instructions(barcodes))
print(part2(barcodes))
