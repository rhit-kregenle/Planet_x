
import random


AllPoss = set(())
cPoss = [2, 3, 5, 7, 11, 13, 17]
dPoss = ['DGEDDD', 'DDDD', 'DDDAAD', 'DDDCCD', 'DDDCED', 'DDDCD', 'DDDGED', 'DDDECD', 'DDDEGD', 'DDDEED', 'DDDED',
         'DDAADD', 'DDCCDD', 'DDCEDD', 'DDCDD', 'DDCDED', 'DDCDCD', 'DDGEDD', 'DDEDD', 'DDEDCD', 'DDEDED', 'DDECDD',
         'DDEGDD', 'DDEEDD', 'DEGDDD', 'DEDDD', 'DEDDCD', 'DEDDED', 'DEDCDD', 'DEDEDD', 'DECDDD', 'DEEDDD', 'DAADDD',
         'DCDDD', 'DCDDCD', 'DCDDED', 'DCDCDD', 'DCDEDD', 'DCCDDD', 'DCEDDD']

dict = {"A": 4, "C": 2, "D": 4, "E": 3, "G": 2, "P": 3}
num = dict["A"] + dict["C"] + dict["D"] + dict["E"] + dict["G"] + dict["P"]


# "A": 2, "C" : 2, "D" : 4, "E" : 2, "G" : 2, "P" : 2
# 8246

# "A": 4, "C" : 2, "D" : 4, "E" : 2, "G" : 2, "P" : 3
# 95755

# "A": 4, "C" : 2, "D" : 4, "E" : 3, "G" : 2, "P" : 2
# 124018

# "A": 2, "C" : 2, "D" : 4, "E" : 3, "G" : 2, "P" : 3
# 44774

# "A": 4, "C" : 2, "D" : 4, "E" : 3, "G" : 2, "P" : 3
# set 273634
# list 1238371

def arrangements(dict, result, next):
    if len(result) == num:
        for i in range(1, num + 1):
            if result.index("C") + 1 not in cPoss or result.rfind("C") + 1 not in cPoss:
                result = result[-1] + result[:num - 1]
                continue
            AllPoss.add(result)
            result = result[-1] + result[:num - 1]

    else:
        resultBefore = result
        for i in next:
            if len(result) + len(i) > num:
                continue
            if i[0] not in dict:
                continue
            specificNext = ""
            if len(i) > 1:
                specificNext = i[1:]
                i = i[0]

            if i == "A":
                result += "AA"
                dict["A"] -= 2
                if dict["A"] == 0:
                    dict.pop("A")
                arrangements(dict, result, ["A", "C", "D", "E", "G", "P"])
                if "A" in dict:
                    dict["A"] += 2
                else:
                    dict["A"] = 2

            elif i == "D":
                if "A" in dict:
                    aValue = dict["A"]
                else:
                    aValue = 0.5
                if "C" in dict:
                    cValue = dict["C"]
                else:
                    cValue = 0.5
                if "E" in dict:
                    eValue = dict["E"]
                else:
                    eValue = 0.5
                if "G" in dict:
                    gValue = dict["G"]
                else:
                    gValue = 0.5
                for j in dPoss:
                    aCount = j.count("A")
                    cCount = j.count("C")
                    eCount = j.count("E")
                    gCount = j.count("G")
                    if aValue >= aCount and cValue >= cCount and eValue >= eCount and gValue >= gCount:
                        result += j
                        if aValue != 0.5:
                            dict["A"] -= aCount
                            if dict["A"] == 0:
                                dict.pop("A")
                        if cValue != 0.5:
                            dict["C"] -= cCount
                            if dict["C"] == 0:
                                dict.pop("C")
                        dict.pop("D")
                        if eValue != 0.5:
                            dict["E"] -= eCount
                            if dict["E"] == 0:
                                dict.pop("E")
                        if gValue != 0.5:
                            dict["G"] -= gCount
                            if dict["G"] == 0:
                                dict.pop("G")
                        arrangements(dict, result, ["A", "C", "D", "E", "G"])
                        if aCount != 0:
                            if "A" in dict:
                                dict["A"] += aCount
                            else:
                                dict["A"] = aCount
                        if cCount != 0:
                            if "C" in dict:
                                dict["C"] += cCount
                            else:
                                dict["C"] = cCount
                        dict["D"] = 4
                        if eCount != 0:
                            if "E" in dict:
                                dict["E"] += eCount
                            else:
                                dict["E"] = eCount
                        if gCount != 0:
                            if "G" in dict:
                                dict["G"] += gCount
                            else:
                                dict["G"] = gCount
                        result = resultBefore

            elif i == "E":
                result += "E"
                dict["E"] -= 1
                if dict["E"] == 0:
                    dict.pop("E")
                if specificNext != "":
                    arrangements(dict, result, [specificNext])
                elif result[-2] == "D" or result[-2] == "G":
                    arrangements(dict, result, ["A", "C", "D", "E", "G", "P", "GP"])
                else:
                    if len(result) == num and result[0] not in ["D", "G"]:
                        if "E" in dict:
                            dict["E"] += 1
                        else:
                            dict["E"] = 1
                        continue
                    arrangements(dict, result, ["D", "G"])
                if "E" in dict:
                    dict["E"] += 1
                else:
                    dict["E"] = 1

            elif i == "P":
                result += "P"
                dict["P"] -= 1
                if dict["P"] == 0:
                    dict.pop("P")
                if len(result) == num and result[0] == "D":
                    if "P" in dict:
                        dict["P"] += 1
                    else:
                        dict["P"] = 1
                    continue
                arrangements(dict, result, ["A", "C", "E", "G", "P"])
                if "P" in dict:
                    dict["P"] += 1
                else:
                    dict["P"] = 1

            elif i == "C":
                result += "C"
                dict["C"] -= 1
                if dict["C"] == 0:
                    dict.pop("C")
                arrangements(dict, result, ["A", "C", "D", "E", "G", "P"])
                if "C" in dict:
                    dict["C"] += 1
                else:
                    dict["C"] = 1

            elif i == "G":
                result += "G"
                dict["G"] -= 1
                if dict["G"] == 0:
                    dict.pop("G")
                if specificNext != "":
                    arrangements(dict, result, [specificNext])
                elif result[-2] == "A" or result[-2] == "C" or result[-2] == "D" or result[-2] == "G":
                    if len(result) == num and result[0] != "E":
                        if "G" in dict:
                            dict["G"] += 1
                        else:
                            dict["G"] = 1
                        continue
                    arrangements(dict, result, ["E"])
                elif result[-2] == "E":
                    if len(result) == num and result[0] not in ["A", "C", "D", "G"]:
                        if "G" in dict:
                            dict["G"] += 1
                        else:
                            dict["G"] = 1
                        continue
                    arrangements(dict, result, ["A", "C", "D", "G"])
                else:
                    if len(result) == num and result[0] != "P" and result[:2] not in ["EG", "ED"]:
                        if "G" in dict:
                            dict["G"] += 1
                        else:
                            dict["G"] = 1
                        continue
                    arrangements(dict, result, ["P", "EG", "ED"])
                if "G" in dict:
                    dict["G"] += 1
                else:
                    dict["G"] = 1

            result = resultBefore

def create_conference(board):
    for i in range(3):
        index = board.index("P")
        board = board[0:index] + str(i) + board[index+1:]

    # [p num, opp, adj, with in 2, with in 3, with in 4, with in 5]
    neg_hints = []
    pos_hints = [[0,[],[],[],[],[],[]],[1,[],[],[],[],[],[]],[2,[],[],[],[],[],[]]]
    for i in range(3):
        index = board.index(str(i))
        opp = board[index - 9]
        if opp.isdigit():
            opp = "E"
        clue = [i, [opp]]
        within = []

        for i in range(1, 6):
            left = board[index - i]
            if left.isdigit():
                left = "E"
            right = board[index - 18 + i]
            if right.isdigit():
                right = "E"
            if within.count(left) == 0:
                within.append(left)
            if within.count(right) == 0:
                within.append(right)
            clue.append(within.copy())
        neg_hints.append(clue)

    letters = ["A", "C", "D", "E", "G"]
    for i in range(1, 7):
        for j in letters:
            count0 = neg_hints[0][i].count(j) == 1
            count1 = neg_hints[1][i].count(j) == 1
            count2 = neg_hints[2][i].count(j) == 1
            if count0 and count1 and count2:
                neg_hints[0][i].remove(j)
                neg_hints[1][i].remove(j)
                neg_hints[2][i].remove(j)
            elif count0 and count1:
                pos_hints[0][i].append(j)
                pos_hints[1][i].append(j)
                neg_hints[0][i].remove(j)
                neg_hints[1][i].remove(j)
            elif count0 and count2:
                pos_hints[0][i].append(j)
                pos_hints[2][i].append(j)
                neg_hints[0][i].remove(j)
                neg_hints[2][i].remove(j)
            elif count1 and count2:
                pos_hints[1][i].append(j)
                pos_hints[2][i].append(j)
                neg_hints[1][i].remove(j)
                neg_hints[2][i].remove(j)


    return [board, neg_hints, pos_hints]

def get_x_location():
    x_location = -1
    no_hints = []
    no_neg_hints = []
    for i in board[1]:
        if i.count([]) == 6:
            no_hints.append(board[1].index(i))
            no_neg_hints.append(board[1].index(i))
    for i in board[2]:
        if i.count([]) == 6:
            no_hints.append(board[2].index(i))

    for i in range(3):
        if no_hints.count(i) == 2:
            x_location = i
    if x_location == -1 and len(no_neg_hints) != 0:
        x_location = random.choice(no_neg_hints)
    elif x_location == -1:
        x_location = random.randint(0, 2)

    return x_location

def finalize_board(board):
    for i in range(3):
        index = board.index(str(i))
        if i == x_location:
            board =board[:index] + "X" + board[index + 1:]
        else:
            board = board[:index] + "E" + board[index + 1:]
    return board

def get_conference():
    options = []

    for i in range(3):
        temp_options = []
        if i == x_location:
            options.append(temp_options)
            continue
        for j in range(1, 7):
            if j == 1:
                keyword = " opposite "
                keyword2 = " to "
            elif j == 2:
                keyword = " adjacent "
                keyword2 = " to "
            else:
                keyword = " within "
                keyword2 = str(j - 1) + " spaces of "
            for k in board[1][i][j]:
                temp_options.append("Planet x is not" + keyword + keyword2 + k)
        options.append(temp_options)

    for i in range(1, 7):
        if i == 1:
            keyword = " opposite "
            keyword2 = " to "
        elif i == 2:
            keyword = " adjacent "
            keyword2 = " to "
        else:
            keyword = " within "
            keyword2 = str(i - 1) + " spaces of "
        for j in board[2][x_location][i]:
            if board[2][x_location - 1][i].count(j) == 1:
                options[x_location - 2].append("Planet x is" + keyword + keyword2 + j)
            else:
                options[x_location - 1].append("Planet x is" + keyword + keyword2 + j)
    final_options = []
    list = [0,1,2]
    while len(list) > 0:
        i = random.choice(list)
        list.remove(i)
        if options[i] == []:
            continue
        final_options.append(random.choice(options[i]))
    return final_options

def get_research(board):
    research_list = []
    while len(research_list) < 6:
        potential_research = [random.choice(["A","C","D","G"]), random.choice(["A","C","D","G","E"])]
        if potential_research != ["D", "D"] and potential_research != ["A", "A"] and research_list.count(potential_research) == 0:
            research_list.append(potential_research)
    num_research = []
    for i in research_list:
        options = [0,0,0,0,0,0]
        temp_board = board
        for j in range(18):
            if temp_board[j] == i[1]:
                if temp_board[j - 9] == i[0] or temp_board[j - 9] == 0:
                    options[0] += 1
        if i[0] == i[1]:
            for k in range(1, 6):
                for j in range(18):
                    if temp_board[j] == i[1]:
                        if temp_board[j - k] == i[0]:
                            for n in range(k, 6):
                                options[n] += 1
                        if temp_board[j - 18 + k] == i[0]:
                            for n in range(k, 6):
                                options[n] += 1
        else:
            for k in range(1, 6):
                for j in range(18):
                    if temp_board[j] == i[1]:
                        if temp_board[j - k] == i[0]:
                            temp_board = temp_board[:j - k] + "0" + temp_board[j - k + 1:]
                            temp_board = temp_board[0:18]
                            for n in range(k, 6):
                                options[n] += 1
                        if temp_board[j - 18 + k] == i[0]:
                            temp_board = temp_board[:j - 18 + k] + "0" + temp_board[j - 17 + k:]
                            temp_board = temp_board[0:18]
                            for n in range(k, 6):
                                options[n] += 1
        num_research.append(options)

    word_research = [[],[],[],[],[],[]]
    for i in range(6):
        for j in range(6):
            if j == 0:
                if num_research[i][j] == 0:
                    word_research[i].append(["No " + research_list[i][0] + "'s are opposite "+ research_list[i][1],research_list[i][0],research_list[i][1]])
                elif num_research[i][j] == board.count(research_list[i][0]):
                    word_research[i].append(["All " + research_list[i][0] + "'s are opposite " + research_list[i][1],research_list[i][0],research_list[i][1]])
                else:
                    word_research[i].append(["At least one " + research_list[i][0] + " is opposite " + research_list[i][1],research_list[i][0],research_list[i][1]])
            elif j == 1:
                if num_research[i][j] == 0:
                    word_research[i].append(
                        ["No " + research_list[i][0] + "'s are adjacent to " + research_list[i][1], research_list[i][0],
                         research_list[i][1]])
                elif num_research[i][j] == board.count(research_list[i][0]):
                    word_research[i].append(
                        ["All " + research_list[i][0] + "'s are adjacent to ", research_list[i][1], research_list[i][0],
                         research_list[i][1]])
                else:
                    word_research[i].append(
                        ["At least one " + research_list[i][0] + " is adjacent to " + research_list[i][1], research_list[i][0],
                         research_list[i][1]])
            else:
                if num_research[i][j] == 0:
                    word_research[i].append(
                        ["No " + research_list[i][0] + "'s are within " + str(j) + " of " + research_list[i][1],research_list[i][0],research_list[i][1]])
                elif num_research[i][j] == board.count(research_list[i][0]):
                    word_research[i].append(
                        ["All " + research_list[i][0] + "'s are within " + str(j) + " of " + research_list[i][1],research_list[i][0],research_list[i][1]])
                else:
                    word_research[i].append(
                        ["At least one " + research_list[i][0] + " is within " + str(j) + " of " + research_list[i][1], research_list[i][0],research_list[i][1]])
    return [random.choice(word_research[0]), random.choice(word_research[1]), random.choice(word_research[2]), random.choice(word_research[3]), random.choice(word_research[4]), random.choice(word_research[5]),]

def print_board(colors):
    dict_colors = {"Red" : '\033[91m', "Blue" : '\033[34m', "Yellow" : '\033[93m', "Purple" : '\033[35m',"Gray" : '\033[37m', "White" : '\033[0m'}

    sector_to_line = {1:[5,1],2:[4,1],3:[3,1],4:[2,1],5:[1,1],6:[1,2],7:[2,2],8:[3,2],9:[4,2],10:[5,2],11:[6,2],12:[7,2],13:[8,2],14:[9,2],15:[9,1],16:[8,1],17:[7,1],18:[6,1]}

    spaces = [[8,"0","0","0","5",1,"P","0","0","6"],[4,"0","0","0","4",9,"X","0","0","7"],[2,"P","0","0","3",13,"0","0","0","8"],[1,"0","0","0","2",15,"P","0","0","9"],[0,"0","0","0","1",17,"0","0","1","0"],[1,"P","0","1","8",15,"0","0","1","1"],[2,"0","0","1","7",13,"P","0","1","2"],[4,"X","0","1","6",9,"0","0","1","3"],[8,"P","0","1","5",1,"0","0","1","4"]]

    print()


    farthest_back = sector_to_line[colors[who_is_last(colors)][1]]

    dark_sectors = []
    if farthest_back[1] == 1:
        for i in range(farthest_back[0] + 1,10):
            dark_sectors.append([i,1])
        for i in range(9,9 - farthest_back[0], -1):
            dark_sectors.append([i,2])
    if farthest_back[1] == 2:
        for i in range(1,11 - farthest_back[0]):
            dark_sectors.append([i,1])
        for i in range(farthest_back[0] - 1,0, -1):
            dark_sectors.append([i,2])

    for i in spaces:
        color_index = []
        for j in dark_sectors:
            if j[0] == spaces.index(i) + 1:
                if j[1] == 1:
                    for k in range(4):
                        color_index.append(-2)
                elif j[1] == 2 and len(color_index) == 0:
                    for k in range(4):
                        color_index.append(-1)
                    for k in range(4):
                        color_index.append(-2)
                elif j[1] == 2:
                    for k in range(4):
                        color_index.append(-2)
        while len(color_index) < 8:
            color_index.append(-1)

        for j in range(len(colors) - 2):
            if sector_to_line[colors[j][1]][0] == spaces.index(i) + 1:
                if sector_to_line[colors[j][1]][1] == 1:
                    color_index.pop(3 - colors[j][2])
                    color_index.insert(3 - colors[j][2], j)
                else:
                    color_index.pop(7 - colors[j][2])
                    color_index.insert(7 - colors[j][2], j)

        print(" " * i[0] + f"{dict_colors[colors[color_index[0]][0]]}" + i[1] + f"{dict_colors[colors[color_index[1]][0]]}" + i[2] + f"{dict_colors[colors[color_index[2]][0]]}" + i[3] + f"{dict_colors[colors[color_index[3]][0]]}" + i[4] + " " * i[5] + f"{dict_colors[colors[color_index[4]][0]]}" + i[6] + f"{dict_colors[colors[color_index[5]][0]]}" + i[7] + f"{dict_colors[colors[color_index[6]][0]]}" + i[8] + f"{dict_colors[colors[color_index[7]][0]]}" + i[9])
    print(dict_colors["White"])

def game_start():
    players = ["player 1", "player 2", "player 3", "player 4"]
    colors = ["Red", "Yellow", "Purple", "Blue"]
    final_colors = ["", "", "", "", ]
    number_of_players = int(input("How many people are playing? (2-4): "))
    players = players[:number_of_players]
    final_colors = final_colors[:number_of_players]

    for i in range(number_of_players):
        color_str = ""
        for j in colors:
            if colors.index(j) == len(colors) - 1:
                if len(colors) == 1:
                    color_str += j
                else:
                    color_str += "or " + j
            else:
                color_str += j + ", "
        final_colors[i] = [input("What color does " + players[i] + " want? (" + color_str + "): "), 1, i, 0, [[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""],[0,""]],[[4,"A"],[2,"C"],[4,"D"],[2,"G"]]]
        colors.remove(final_colors[i][0])
    final_colors.append(["Gray"])
    final_colors.append(["White"])
    return final_colors

def starting_info(Planet_x_conference, research_options):
    for i in range(6):
        print(chr(65 + i) + ": " + research_options[i][1] + " and " +  research_options[i][2])
    print("X1: X and", Planet_x_conference[0][-1])
    print("X2: X and", Planet_x_conference[1][-1])

def who_is_last(colors):
    farthest_back = []
    for i in range(len(colors) - 2):
        farthest_back.append(colors[i][1])
    farthest_back.sort()
    sector = 18
    if farthest_back[-1] - farthest_back[0] > 6:
        for i in farthest_back:
            if i < sector and i > 13:
                sector = i
    else:
        for i in farthest_back:
            if i < sector:
                sector = i
    if farthest_back.count(sector) == 1:
        for i in range(len(colors) - 2):
            if colors[i][1] == sector:
                return i
    else:
        pos = 0
        for i in range(len(colors) - 2):
            if sector == colors[i][1] and colors[i][2] > pos:
                pos = colors[i][2]
        for i in range(len(colors) - 2):
            if sector == colors[i][1] and colors[i][2] == pos:
                return i

def survey(board):
    object = input("Enter object (A, C, D, E, G): ")
    if object == "C":
        s1 = int(input("From where(2,3,5,7,11,13,17): "))
        s2 = int(input("To where(2,3,5,7,11,13,17): "))
    else:
        s1 = int(input("From where: "))
        s2 = int(input("To where: "))

    if s1 > s2:
        search = board[0:s2] + board[s2 - 1:]
    else:
        search = board[s1 - 1: s2]

    num = search.count(object)
    if object == "E":
        num += search.count("X")
    print("There are", num, object + "'s between", s1, "and", s2)

    if s1 > s2:
        length = 19 - s2 + s1
    else:
        length = s2 - s1

    if length >= 7 and length <= 9:
        return 2
    elif length >= 4 and length <= 6:
        return 3
    elif length >= 1 and length <= 2:
        return 4

def research(research_options):
    for i in range(6):
        print(chr(65 + i) + ": " + research_options[i][1] + " and " + research_options[i][2])
    print(research_options[ord(input("A, B, C, D, E, or F: ")) - 65][0])

def target(board):
    sector = input("Pick a sector: ")
    if board[int(sector) - 1] == "X":
        print("Sector", sector, "contains a E")
    else:
        print("Sector", sector, "contains a", board[int(sector) - 1])

def locate(board):
    x_guess = int(input("Where do you think planet x is: "))
    if x_guess == 1:
        x_lower =  input("What is in sector 18: ")
    else:
        x_lower = input("What is in sector " + str(x_guess - 1) + ": ")
    if x_guess == 18:
        x_higher =  input("What is in sector 1: ")
    else:
        x_higher = input("What is in sector " + str(x_guess + 1) + ": ")
    x_index = board.index("X")
    if x_lower == board[x_index - 1] and x_guess == x_index + 1 and x_higher == board[x_index - 17]:
        return True

    print("At least one of those is incorrect")
    return False

def move(colors, move, last_player):
    if colors[last_player][1] + move > 18:
        colors[last_player][1] += move - 18
    else:
        colors[last_player][1] += move
    counter = 0
    for i in colors[:len(colors) - 2]:
        if i == colors[last_player]:
            continue
        elif i[1] == colors[last_player][1]:
            counter += 1
    colors[last_player][2] = counter
    return colors

def conference(colors, last_player, move_len, Planet_x_conference):
    if colors[last_player][1] > 7 and colors[last_player][1] - move_len <= 7 and colors[who_is_last(colors)][1] > 7:
        print()
        print(Planet_x_conference[0])
        print()
    if colors[last_player][1] > 16 and colors[last_player][1] - move_len <= 16 and colors[who_is_last(colors)][1] > 16:
        print()
        print(Planet_x_conference[1])
        print()

def end_game(board,colors,last_player):
    winner = colors[last_player]
    for i in range(len(colors) - 3):
        print_board(colors)
        print("The " + winner[0] + " player found planet X")
        last_player = who_is_last(colors)
        choice = ""
        while choice != "Locate" and choice != "Peer review":
            choice = input("Would " + colors[last_player][0] + " like to Locate or Peer review: ")
        if choice == "Locate":
            if locate(board):
                colors[last_player][3] += 2 * (winner[1] - colors[last_player][1] - 1)
                print("You found planet x!")
        else:
            peer_review(colors, last_player)
        move(colors, 6, last_player)
    colors = peer_review_count_down(colors, 4, board)
    for i in range(len(colors) - 2):
        print(colors[i][0] + ": " + str(colors[i][3]))

def peer_review_available(colors, last_player, move_len, i):
    if colors[last_player][1] > i and colors[last_player][1] - move_len <= i and colors[who_is_last(colors)][1] > i:
        return True
    return False

def peer_review(colors, j):
    while True:
        amount = input("How many would " + colors[j][0] + " like to publish (0, 1, or 2): ")
        if amount == "0" or amount == "1" or amount == "2":
            amount = int(amount)
            break
    for i in range(amount):
        loop = True
        while loop:
            object = input("Enter object (A, C, D, G): ")
            for k in range(4):
                if colors[j][5][k][1] == object and colors[j][5][k][0] > 0:
                    colors[j][5][k][0] -= 1
                    loop = False
        loop = True
        while loop:
            sector = int(input("Pick a sector: "))
            if colors[j][4][sector - 1][1] == "":
                loop = False
        colors[j][4][sector - 1] = [4,object]
    print_board(colors)
    return colors

def peer_review_count_down(colors, n, board):
    for i in range(n):
        for j in range(len(colors) - 2):
            for k in range(18):
                colors[j][4][k][0] -= 1
                if colors[j][4][k][0] == 1:
                    if colors[j][4][k][1] == board[k]:
                        print("Sector " + str(k + 1) +" is " + board[k])
                        if board[k] == "A" or board[k] == "D":
                            colors[j][3] += 2
                        elif board[k] == "C":
                            colors[j][3] += 3
                        elif board[k] == "G":
                            colors[j][3] += 4
                    else:
                        print("Sector " + str(k + 1) + " is not " + colors[j][4][k][1])
                        move(colors, 1, j)
    return colors


if __name__ == '__main__':
    arrangements(dict, "", ["A", "C", "D"])
    board = []
    for i in AllPoss:
        board = create_conference(i)
        break

    x_location = get_x_location()

    board[0] = finalize_board(board[0])

    research_options = get_research(board[0])

    Planet_x_conference = get_conference()

    colors = game_start()

    starting_info(Planet_x_conference , research_options)
    input("Ready? ")

    print_board(colors)

    game_end = False

    while not game_end:
        last_player = who_is_last(colors)
        print("It is " + colors[last_player][0] + "'s turn.")
        action = input("Survey, Research, Target, or Locate? ")
        if action == "Survey":
            move_len = survey(board[0])
        elif action == "Research":
            move_len = 1
            research(research_options)
        elif action == "Target":
            move_len = 4
            target(board[0])
        elif action == "Locate":
            move_len = 5
            if locate(board[0]):
                colors[last_player][3] += 11
                colors = move(colors, 6, last_player)
                end_game(board[0], colors, last_player)
                break
        else:
            print("Invalid input. Try again.")
            continue
        print(board[0])
        colors = move(colors, move_len, last_player)
        print_board(colors)
        for i in range(3, 21, 3):
            if peer_review_available(colors, last_player, move_len, i):
                for j in range(len(colors) - 2):
                    colors = peer_review(colors, j)
                colors = peer_review_count_down(colors, 1, board[0])
        conference(colors, last_player, move_len, Planet_x_conference)








def test_boards():
    aCounter = 0
    cCounter = 0
    dCounter = 0
    eCounter = 0
    gCounter = 0
    pCounter = 0
    for i in AllPoss:
        bandOfD = False
        string = i + i
        for j in range(len(i)):
            if i[j] == "A":
                if string[j-1] != "A" and string[j + 1] != "A":
                    aCounter += 1
            elif i[j] == "C":
                if i.index("C") + 1 not in cPoss or i.rfind("C") + 1 not in cPoss:
                    cCounter += 1
            elif i[j] == "D":
                if not bandOfD:
                    if string[j:j + 6].count("D") == 4:
                        bandOfD = True
            elif i[j] == "E":
                if string[j-1] != "D" and string[j-1] != "G" and string[j + 1] != "D" and string[j + 1] != "G":
                    eCounter += 1
            elif i[j] == "G":
                if string[j-1] != "E" and string[j + 1] != "E" and (string[j-1] != "P" or string[j + 1] != "P"):
                    gCounter += 1
            else:
                if string[j-1] == "D" or string[j + 1] == "D" or (string[j - 1] == "G" and (string[num + j - 3:num + j - 1] != "DE" and string[num + j - 3:num + j - 1] != "GE" and string[j - 2] != "P")) or (string[j + 1] == "G" and (string[j + 2:j + 4] != "ED" and string[j + 2:j + 4] != "EG" and string[j + 2] != "P")):
                    pCounter += 1
                    print(i)
        if not bandOfD:
            dCounter += 1



    print(aCounter)
    print(cCounter)
    print(dCounter)
    print(eCounter)
    print(gCounter)
    print(pCounter)





