def circuit_output(A, B, C):
    return (A & B) | (B & C)


for A in [0, 1]:
    for B in [0, 1]:
        for C in [0, 1]:
            print(A, B, C, "->", circuit_output(A, B, C))