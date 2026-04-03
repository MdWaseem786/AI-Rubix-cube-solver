def move_R(state):

    s = state.copy()

    state[9] = s[15]
    state[10] = s[12]
    state[11] = s[9]
    state[12] = s[16]
    state[14] = s[10]
    state[15] = s[17]
    state[16] = s[14]
    state[17] = s[11]

    state[2],state[5],state[8] = s[47],s[50],s[53]
    state[20],state[23],state[26] = s[2],s[5],s[8]
    state[29],state[32],state[35] = s[20],s[23],s[26]
    state[47],state[50],state[53] = s[29],s[32],s[35]

    return state


def move_R_prime(state):

    for _ in range(3):
        state = move_R(state)

    return state


def move_U(state):

    s = state.copy()

    state[0] = s[6]
    state[1] = s[3]
    state[2] = s[0]
    state[3] = s[7]
    state[5] = s[1]
    state[6] = s[8]
    state[7] = s[5]
    state[8] = s[2]

    state[9],state[10],state[11] = s[18],s[19],s[20]
    state[18],state[19],state[20] = s[36],s[37],s[38]
    state[36],state[37],state[38] = s[45],s[46],s[47]
    state[45],state[46],state[47] = s[9],s[10],s[11]

    return state


def move_U_prime(state):

    for _ in range(3):
        state = move_U(state)

    return state


def move_F(state):

    s = state.copy()

    state[18] = s[24]
    state[19] = s[21]
    state[20] = s[18]
    state[21] = s[25]
    state[23] = s[19]
    state[24] = s[26]
    state[25] = s[23]
    state[26] = s[20]

    state[6],state[7],state[8] = s[36],s[39],s[42]
    state[9],state[12],state[15] = s[6],s[7],s[8]
    state[27],state[28],state[29] = s[9],s[12],s[15]
    state[36],state[39],state[42] = s[27],s[28],s[29]

    return state


def move_F_prime(state):

    for _ in range(3):
        state = move_F(state)

    return state


def move_L(state):

    s = state.copy()

    state[36] = s[42]
    state[37] = s[39]
    state[38] = s[36]
    state[39] = s[43]
    state[41] = s[37]
    state[42] = s[44]
    state[43] = s[41]
    state[44] = s[38]

    state[0],state[3],state[6] = s[45],s[48],s[51]
    state[18],state[21],state[24] = s[0],s[3],s[6]
    state[27],state[30],state[33] = s[18],s[21],s[24]
    state[45],state[48],state[51] = s[27],s[30],s[33]

    return state


def move_L_prime(state):

    for _ in range(3):
        state = move_L(state)

    return state


def move_D(state):

    s = state.copy()

    state[27] = s[33]
    state[28] = s[30]
    state[29] = s[27]
    state[30] = s[34]
    state[32] = s[28]
    state[33] = s[35]
    state[34] = s[32]
    state[35] = s[29]

    state[15],state[16],state[17] = s[24],s[25],s[26]
    state[24],state[25],state[26] = s[42],s[43],s[44]
    state[42],state[43],state[44] = s[51],s[52],s[53]
    state[51],state[52],state[53] = s[15],s[16],s[17]

    return state


def move_D_prime(state):

    for _ in range(3):
        state = move_D(state)

    return state


def move_B(state):

    s = state.copy()

    state[45] = s[51]
    state[46] = s[48]
    state[47] = s[45]
    state[48] = s[52]
    state[50] = s[46]
    state[51] = s[53]
    state[52] = s[50]
    state[53] = s[47]

    state[0],state[1],state[2] = s[11],s[14],s[17]
    state[11],state[14],state[17] = s[33],s[34],s[35]
    state[33],state[34],state[35] = s[36],s[39],s[42]
    state[36],state[39],state[42] = s[0],s[1],s[2]

    return state


def move_B_prime(state):

    for _ in range(3):
        state = move_B(state)

    return state