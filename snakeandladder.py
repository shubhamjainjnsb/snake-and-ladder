import random
n=int(input("Enter the board size"))
player1 = 0
player2 = 0
player3 = 0
player4 = 0
target=n*n

def dice_role():
    return random.randint(1,6)


#datastructure used is Dictionary{player:["dice roll history","position history",win status]}
d1={"player1" : ["","",0]}
d2={"player2" : ["","",0]}
d3={"player3" : ["","",0]}
d4={"player4" : ["","",0]}

while True:
    #------------------------------------- player1 turn --------------------------------
    x=dice_role()
    player1+=x
    if player1==target:
        d1['player1'][0] += str(x) + " "
        d1['player1'][1] += str(player1) + " "
        d1['player1'][2]=1
        print("Player 1 is Winner")
        break
    elif player1>target:
        player1-=x
        d1['player1'][0] += str(x) + " "
        d1['player1'][1] += str(player1) + " "
    else:
        d1['player1'][0]+=str(x) + " "
        d1['player1'][1]+=str(player1) + " "

    # ------------------------------------- player2 turn --------------------------------
    x = dice_role()
    player2 += x
    if player2 == target:
        d2['player2'][0] += str(x) + " "
        d2['player2'][1] += str(player2) + " "
        d2['player2'][2] = 1
        print("Player 2 is Winner")
        break
    elif player2 > target:
        player2 -= x
        d2['player2'][0] += str(x) + " "
        d2['player2'][1] += str(player2) + " "
    else:
        d2['player2'][0] += str(x) + " "
        d2['player2'][1] += str(player2) + " "


    # ------------------------------------- player3 turn --------------------------------
    x = dice_role()
    player3 += x
    if player3 == target:
        d3['player3'][0] += str(x) + " "
        d3['player3'][1] += str(player3) + " "
        d3['player3'][2] = 1
        print("Player 3 is Winner")
        break
    elif player3 > target:
        player3 -= x
        d3['player3'][0] += str(x) + " "
        d3['player3'][1] += str(player3) + " "
    else:
        d3['player3'][0] += str(x) + " "
        d3['player3'][1] += str(player3) + " "

    # ------------------------------------- player4 turn --------------------------------
    x = dice_role()
    player4 += x
    if player4 == target:
        d4['player4'][0] += str(x) + " "
        d4['player4'][1] += str(player4) + " "
        d4['player4'][2] = 1
        print("Player 4 is Winner")
        break
    elif player4 > target:
        player4 -= x
        d4['player4'][0] += str(x) + " "
        d4['player4'][1] += str(player4) + " "
    else:
        d4['player4'][0] += str(x) + " "
        d4['player4'][1] += str(player4) + " "

print(d1,"\n",d2,"\n",d3,"\n",d4)
