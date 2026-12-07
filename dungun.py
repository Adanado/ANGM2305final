import random
import os
helmet = ["cool hat"
          ]
chestplate = ["leather armor"
              ]
leggings = ["friendly pants"
            ]
boots = ["sturdy boots"
         ]
weapons = ['wicked scimitar',
           'rusty dagger'
           ]
classSpell = {"Jack":["card trick","of all trades"],
              "Rogue":["sneak attack","overkill"],
              "Bard":["vicious mockery","friends"],
              "Ranger":["magic infused","ensnaring strike"],
              "Pacifist":["disarming","offering"],
              "Wizard":["firebolt", "magic missile"],
              "Fighter":['the best defence','second wind']
              }
tprogMod = {"friendly pants":12
            }
armorMod = {"leather armor":2,
            "sturdy boots":1
            }
weaponMod = {"wicked scimitar":3,
            'rusty dagger':1,
            "giant's locket":6
            }
itemCost = {'leather armor': 15,
            'cool hat':50,
            'wicked scimitar':20,
            'friendly pants':25,
            'healing potion':15,
            'sturdy boots':30,
            'rusty dagger':8,
            "giant's locket":100
            }
itemDesc = {'leather armor':'Roughly made light armor. Reduces incoming damage by 2.',
            'cool hat':'Imagine the coolest hat you can think of.\nThis is pretty close to that, if it spent an indeterminate amount of time in a\nvery large cave system. Just looks cool.',
            'pity':'For the unlucky folk. Instantly defeats an opponent.',
            'wicked scimitar':'Wicked does technically mean "capable of harming someone or somthing",\nand this sword is definitely capable.\nIncreases damage by 3',
            'friendly pants':'Pants that just make you go,\n"Wow! That guy really means no harm".\nThere are like, heart shapes on the knees.\nIncreases social progress by 12% at the start of combat',
            'healing potion':'Classic healing concoction. Heals 15 HP',
            'rusty dagger':'A real bad dagger. Increases damage by 1',
            'sturdy boots':'Some "sturdy" boots.\nLets you survive a lethal hit once leaving you at one HP, then breaking.\nGet it? "Sturdy"? Also reduces damage by 1.',
            "giant's locket":'A locket so large it can be used as a weapon. Figures.\nIncreases attack by 6.'}
abilityDesc = {"card trick":"card trick: This cantrip increases social progress\nand could distract the opponent.",
               "sneak attack":"sneak attack: This passive ability increases attack damage from social progress.",
               "overkill":"overkill: This passive ability grants extra GP at the end of battle dependent on\nhow much damage is dealt over the monster's maximum HP.",
               "vicious mockery":"vicious mockery: This cantrip deals damage, and could distract the opponent,\nbut makes the monster mad and deal more damage.",
               "friends":"friends: This spell increases the effectivness of talking and tricking,\nbut wears off in two turns, making the monster mad and reseting progress.",
               "magic infused":"magic infused: This passive ability increases attack damage by mental skill.",
               "ensnaring strike":"ensnaring strike: This spell tries to wrap the monster in vines,\nstopping the monster from attacking untill it breaks free.",
               "firebolt":"firebolt: This cantrip just deals damage.",
               "magic missile":"magic missile: This spell deals exactly the same damage every time.",
               "the best defence":"the best defence: This passive ability slightly decreases incoming damage\nwhen attacking.",
               "second wind":"second wind: This active ability regains hit points during battle once,\nbut is regained on a rest.",
               "disarming":"disarming: This passive ability lets you take half damage the first attack of\ncombat.",
               "offering":"offering: This active ability offers the monster to leave now, at the cost\nof some GP."}
def begin():
    global exp
    global plevel
    global start
    global big
    global isNamed
    global ability
    ability = 1
    exp = 0
    plevel = 1
    start = False
    big = 0
    isNamed = False
    global typo
    typo = 0
    global firstFight
    firstFight = True
    global HP
    HP = 0
    global alive
    alive = True
    global clear
    clear = lambda: os.system('cls')
    global progress
    progress = 0
    global gp
    gp = 0
    global equipment
    equipment = ['','','','','']
    global items
    items = ["healing potion"]
    global kshop
    kshop = False
    global peace
    peace = 0
    global war
    war = 0
    global attacks
    attacks = 1
    global  monster1
    monster1 = 0
    global cast
    cast = 0
    global OAT
    OAT = False
    global SW
    SW = False
    global maxHP
    maxHP = 0
    global kwears
    kwears = ["leather armor",'cool hat','wicked scimitar', "friendly pants",'sturdy boots','healing potion','healing potion']
    global firstArmor
    firstArmor = True
    global boss1
    boss1 = False
print("Dungun\tby Eta Engel")
begin()
def monster(lvl):
    global alive
    global HP
    global firstFight
    global exp
    global plevel
    global gp
    global progress
    global peace
    global war
    global attacks
    global monster1
    global cast
    global expToNext
    global SW
    global maxHP
    global ability
    global OAT
    global phys
    global ment
    global soci
    tmod = 2
    tprogress = 0
    monsterTurn = False
    mad = 0
    if lvl == 1:
        if monster1 < 17:
            choose = random.randint(1,21)
            if choose <= 10:
                monster = "slime"
                mHP = random.randint(1,10) + 15
                mphys = 4
                mattacks = 1
                mexp = 1
                msoci = 8
                reward = random.randint(0,4) + 1
                drops = {}
            elif choose <= 20:
                monster = "goblin"
                mHP = random.randint(1,10) + 8
                mphys = 6
                mattacks = 1
                mexp = 1
                msoci = 6
                reward = random.randint(1,4) + 3
                drops = {20:"rusty dagger"}
            elif choose == 21:
                mHP = 25 + random.randint(1,10)
                monster = "golden slime"
                mphys = 4
                mattacks = 1
                mexp = 1
                msoci = 8
                reward = (4 * random.randint(1,5)) + 20
                drops = {}
            monster1 += 1
        else:
            print("The cave is empty.")
            return
    if lvl == 10:
                monster = "giant"
                mHP = 60
                mphys = 12
                mattacks = 1
                mexp = 13
                msoci = 40
                reward = 50
                drops = {}
    print("A", monster,"attacked!\n")
    run = False
    disarming = False
    ensnared = False
    friends = 0
    print(name,"has",'{0:.1f}'.format(HP),"HP remaining\n")
    if "disarming" in spell:
        disarming = True
    for t in equipment:
        if t in tprogMod:
            tprogress += tprogMod[t]
    armor = 0
    while alive == True:
        dist = False
        defence = False      
        if firstFight == True:
            print("For your first combat, here are the commands:\nattack - Uses physical skill to hurt your opponent\nrun - Get away from the combat, but you take an attack from the monster first\nspell - Gives you a list of your spells if you can cast any.\n Cantrips can be cast at will, while spells need to be cast using spell slots.\ntalk - Tries to reason with the monster using social skill.\n Reduces incoming damamge the closer you get to stoping the fight.\ntrick -  A riskier move, attempting to trick the opponent into not fighting\n using social skill. Is faster than talking, but if it fails it increases\n the enemies attack.\nuse - Use an item from your inventory.\n\nAfter battle,",name,"can *rest*, regaining full HP and spell slots\nbut losing some GP\n")
            firstFight = False
        damage = 0
        if cast > 0:
            if plevel - cast == 1:
                print(name,"can cast 1 more spell")
            else:
                print(name,"can cast",plevel-cast,"more spells")
        if run:
            print(name,"ran from the fight")
            progress -= 1
            monster1 -= 1
            break
        fightCommand = input("What do you do? ")
        #items
        fightCommandList = fightCommand.split(" ", 1)
        if fightCommandList[0] == "use" and fightCommandList[len(fightCommandList)-1] in items:
            print(name,"used",fightCommandList[1])
            if fightCommandList[1] == "pity":
                tprogress = 100
            if fightCommandList[1] == 'healing potion':
                HP += 12               
                if HP > maxHP:
                    HP = maxHP
                print(name,"now has",'{0:.1f}'.format(HP),'HP')
            items.remove(fightCommandList[1])
            monsterTurn = True
        #commands
        if equipment[4] != '':
            amod = weaponMod[equipment[4]]
        else:
            amod = 0
        if fightCommand == "attack":
           damage = (random.randint(1,6))*attacks+((phys-10)//2)
           if "magic infused" in spell:
               damage += ((ment-10)//2)
           if "sneak attack" in spell:
               damage = damage + (damage*(tprogress/100))*3
           if "the best defence" in spell:
               defence = True
           if damage < 1:
               damage = 1
           print(name,"attacked the",monster,"dealing",'{0:.1f}'.format(damage))
           monsterTurn = True
        if fightCommand == "run":
            run = True
            print(name,"tried to run from the",monster)
            monsterTurn = True
        if fightCommand == "spell":
            for x in abilityDesc:
                    if x in spell:
                        print(abilityDesc[x])                
                        print() 
        if fightCommand == "firebolt" and "firebolt" in spell:
            damage = random.randint(4,8) + ((ment - 10)//2)
            print(name,"cast firebolt at the",monster,"dealing",'{0:.1f}'.format(damage))
            monsterTurn = True
        if fightCommand == "magic missile" and "magic missile" in spell and cast < plevel:
            damage = 10 + ((ment - 10)//2)
            print(name,"cast magic missile at the",monster,"dealing",'{0:.1f}'.format(damage))
            cast += 1
            monsterTurn = True
        if fightCommand == "vicious mockery" and "vicious mockery" in spell:
            damage = random.randint(2,12) + ((ment - 10)//2)
            mad += 1
            dist = True
            print(name,"cast vicious mockery at the",monster,"dealing",'{0:.1f}'.format(damage), end = "")
            if mad > 1:
                print("\nand making it madder!")
            else:
                print("\nand making it mad!")
            monsterTurn = True
        if fightCommand == "ensnaring strike" and "ensnaring strike" in spell and cast < plevel:
            damage = random.randint(1,4)*2 + ((phys - 10)//2)
            print(name,"cast ensnaring strike at the",monster,"dealing",'{0:.1f}'.format(damage))
            ensnared = True
            cast += 1
            monsterTurn = True
        if fightCommand == "friends" and "friends" in spell and cast < plevel:
            friends = 1
            tmod = 4
            cast += 1
            print(name,"cast friends at the",monster)
            monsterTurn = True
        if fightCommand == "card trick" and "card trick" in spell:
            dist = True
            tprogress += soci*2 - msoci
            monsterTurn = True
        if fightCommand == "talk":
            tprogress += soci*tmod - msoci
            print(name,"tried to reason with the",monster)
            monsterTurn = True
        if fightCommand == "trick":
            tprogress += int((soci*(tmod) - msoci)*1.5)
            atkChance = random.randint(1,50)
            if atkChance <= msoci:
                tprogress = 0
                mad += 1
                print(name,"made the",monster,"mad!")
            else:
                print(name,"tried to trick the",monster)
            monsterTurn = True
        if fightCommand == "offering" and "offering" in spell:
            if lvl < 9:    
                want = msoci + random.randint(1,msoci)
                print("The",monster,"wants",want,"GP")
                print(name,"has",gp,"GP")
                if want <= gp:
                    yes = input("Type *yes* to accept ")
                    if yes == "yes":
                        gp -= want
                        reward = 0
                        mexp = 0
                        tprogress = 100
            else: 
                print("The",monster,"doesn't want your gold")
            monsterTurn = True
        if fightCommand == "second wind" and "second wind" in spell and SW == True:
            regain = phys
            print(name,"regained",regain,"hit points")
            HP += regain
            if HP > maxHP:
                HP = maxHP
            SW = False
            monsterTurn = True
        mHP -= damage
        if damage > 0:
            tprogress = 0
        if mHP <= 0 or tprogress >= 100:
               if tprogress >= 100:
                   peace += 1
               if mHP <= 0:
                   war += 1
                   if "overkill" in spell:
                       reward += int((abs(mHP)))
               if lvl == 10:
                   boss1 = True
               print(name,"defeated",str(monster)+", gaining",str(mexp)+"exp and",str(reward)+"gp\n")
               for x in drops:
                dropChance = random.randint(1,100)
                if dropChance < x:
                    print("The",monster,"dropped a",drops[x],)
                    items.append(drops[x])
               exp += mexp
               gp += reward
               if exp == expToNext:     
                    if cl4ss == 'Jack':
                        phys += 1
                        ment += 1
                        soci += 1
                    if cl4ss == 'Rogue':
                        phys += 1
                        soci += 1
                    if cl4ss == 'Bard':
                        ment += 1
                        soci += 1
                    if cl4ss == 'Ranger':
                        phys += 1
                        ment += 1
                    if cl4ss == 'Fighter':
                        phys += 2
                    if cl4ss == 'Wizard':
                        ment += 2
                    if cl4ss == 'Pacifist':
                        soci += 2
                    exp = 0
                    plevel += 1
                    expToNext += 3
                    maxHP += phys//2
                    HP = maxHP
                    print(name,"is now level",plevel,"gaining",phys//2,"max HP")
                   
                    if plevel % 2 == 1:
                        print(name,"gained ability:",classSpell[cl4ss][ability],)
                        spell.append(classSpell[cl4ss][ability])
                        ability += 1
                    if "of all trades" in spell and not OAT:
                        for x in itemCost:
                            itemCost[x] = int(itemCost[x]*.7)
                        OAT = True
                    if "second wind" in spell and plevel == 2:
                        SW = True
               break
        if tprogress > 0:
            print("Social progress is", str(tprogress) +"%")
           #Where commands end
        if monsterTurn == True:
            for x in equipment:
                if x in armorMod:
                    armor += armorMod[x]
            mdamage = (float((random.randint(1,3)+(mphys//2))+(mad*2))*mattacks)
            if tprogress > 0:
                mdamage -= mdamage*((100-tprogress)/100)
            if mdamage < 1:
               mdamage = 1
            mdamage -= armor*mattacks
            if friends > 0 and friends < 5:
                friends += 1
            if friends == 5:
                mad += 1
                tprogress = 0
                friends = 0
                tmod = 2
                print("Friends wore off on the",monster,"and now it's mad!")
            if defence == True:
                mdamage = (mdamage)*.8
            if disarming == True:
                mdamage /= 2
                print(monster,"was distracted and only dealt",'{0:.1f}'.format(mdamage))
                disarming = False
            elif dist == True:
                distChance = random.randint(1,10)
                if distChance > 5:
                    mdamage = 0
                    print(monster,"was distracted and missed its attack!")
                else:
                    print(monster,"attacked, dealing",'{0:.1f}'.format(mdamage))
            elif ensnared == True:
                if random.randint(1,ment) < mphys:
                    print("But the",monster,"broke free!")
                    print(monster,"attacked, dealing",'{0:.1f}'.format(mdamage))
                    ensnared = False
                else:
                    mdamage = 0
                    print("The",monster,"was ensnared")
                    monsterTurn = False
            else:
                print(monster,"attacked, dealing",'{0:.1f}'.format(mdamage))
            if damage > 0:
                print("The",monster,"has",'{0:.1f}'.format(mHP),"HP remaining\n")
            HP -= mdamage
            if HP <= 0:
                if "sturdy boots" in equipment:
                    HP = 1
                    equipment[3] = ""
                else:
                    alive = False               
                    break
            print(name,"has",'{0:.1f}'.format(HP),"HP remaining\n")
            monsterTurn = False
cl4ss = "Something screwed up, restart"
def shop(keep,wears):
    global gp
    global itemCost
    global itemDesc
    global items
    global firstArmor
    looking = True
    while looking:
                print("\nHere is what",keep,"has:")
                for x in wears:
                   print(x)
                browse = input("\nYou can look at an item he has, you can *sell* items, or you can *leave* ")
                browseList = browse.split(" ", 1)
                if browse == "leave":
                    looking = False
                    print("You can *browse*",keep+"'s shop, *sell items* or *leave*.\n")
                if browseList[0] == "sell" and browseList[len(browseList)-1] in items:
                    sell4 = int(itemCost[browseList[1]]*.6)
                    print(keep,"will give you",sell4,"GP for the",browseList[1])
                    sell = input("Type yes to sell ")
                    if sell == 'yes':
                       items.remove(browseList[1])
                       wears.append(browseList[1])
                       gp += sell4
                       print(name,"now has",gp,"GP")
                if browse in wears:
                   print(itemDesc[browse])
                   print("Cost -",itemCost[browse],"GP")
                   print(name,"has",str(gp)+"GP")
                   buy = input("Type yes to buy ")
                   if buy == "yes":
                       if browse in itemDesc and itemCost[browse] <= gp:
                            items.append(browse)
                            gp -= itemCost[browse]
                            print(name,"bought",browse)
                            wears.remove(browse)
                            if firstArmor:
                                 print("You need to *equip* armor and weapons")
                                 firstArmor = False
                       else:
                             print(name,"doesn't have enough GP")
def character():
    global phys
    global ment
    global soci
    global spell
    global HP
    global maxHP
    spell = []
    phys = random.randint(2,5)+random.randint(1,4)+random.randint(1,4)+5
    ment = random.randint(2,5)+random.randint(1,4)+random.randint(1,4)+5
    soci = random.randint(2,5)+random.randint(1,4)+random.randint(1,4)+5
    big = max(phys, soci, ment)
    print("-----------------")
    print("     Skills      ")
    print("Physical:", phys)
    print("Mental:", ment)
    print("Social:", soci)
    print("-----------------")
    if abs(phys - soci) <= 1 and abs(ment - soci) <= 1 and abs(phys - ment) <= 1:
        cl4ss = "Jack"
    elif (big == soci or big == phys) and abs(phys - soci) <= 1:
        cl4ss = "Rogue"
    elif (big == soci or big == ment) and abs(ment - soci) <= 1:
        cl4ss = "Bard"
    elif (big == ment or big == phys) and abs(phys - ment) <= 1:
        cl4ss = "Ranger"
    elif big == phys:
        cl4ss = "Fighter"
    elif big == ment:
        cl4ss = "Wizard"
    elif big == soci:
        cl4ss = "Pacifist"
    spell.append(classSpell[cl4ss][0])
    if big < 13:
        items.append("pity")
    maxHP = phys + phys//2
    HP = maxHP
    print("Class:", cl4ss,"\nHit points:",HP)
    print("\nAbilities:\n",end='')
    for x in abilityDesc:
                    if x in spell:
                        print(abilityDesc[x])                
                        print()  
    print('')
    print("\nCommands:\nstats\nstart\nrestart\n")
character()
expToNext = 3
while True:
    while alive:
        command = input("")
        commandList = command.split(" ",1)
        if command == "die":
            alive = False
        if command == "start" and start == False:
            start = True
            while isNamed == False:
                name = str(input("Name your character: "))
                ok = input("If you want to be named "+ name +" type yes: ")
                if ok == "yes":
                    start = True
                    print("\n\t"+name,"has begun their adventure in the Caves of Kil'Dal!\n\n"+name,"stands at the entrance of these cursed caves,\nwondering what treasure may lie in it's depths, and when they should *enter*:\n")
                    break
        if command == "restart" and start == False:
            clear()
            character()
        if command == "quit":
            quit()
        if command == "rest":
            oldgp = gp
            gp = int(gp*(random.randint(4,8)/10))
            HP = maxHP
            cast = 0
            if "second wind" in spell:
                SW = True
            print(name,'wakes up fully healed and spells restored, but',str(oldgp - gp)+'gp was stolen')
        if command == "stats":
                print("     Skills      ")
                print("Physical:", phys)
                print("Mental:", ment)
                print("Social:", soci)
                print("-----------------")
                print("Class:", cl4ss,"\nCurrent hit points:",str('{0:.1f}'.format(HP))+"/",maxHP)
                print("\nAbilities:\n")
                for x in abilityDesc:
                    if x in spell:
                        print(abilityDesc[x])                
                        print() 
                print('\nLevel',str(plevel)+'\t',str(exp)+'exp''\t',str(gp)+'gp')
                print("\nEquipped:\n")
                for e in equipment:
                    if e != '':
                        print(e,"-",itemDesc[e])
                print("\nItems:\n")
                for i in items:
                    if i != '':
                        print(i,"-",itemDesc[i])
        if commandList[0] == "unequip" and commandList[len(commandList)-1]in equipment:
            if commandList[1] in helmet:
                items.append(equipment[0])   
                equipment[0] = ''
                print("Unequipped",commandList[1])
            elif commandList[1] in chestplate:
                items.append(equipment[1])   
                equipment[1] = ''
                print("Unequipped",commandList[1])
            elif commandList[1] in leggings:
                items.append(equipment[2])   
                equipment[2] = ''
                print("Unequipped",commandList[1])
            elif commandList[1] in boots:
                items.append(equipment[3])   
                equipment[3] = ''
                print("Unequipped",commandList[1])
            elif commandList[1] in weapons:
                items.append(equipment[4])   
                equipment[4] = ''
                print("Unequipped",commandList[1])
        if commandList[0] == "equip" and commandList[len(commandList)-1]in items:
            if commandList[1] in helmet:
                if equipment[0] != '':
                     items.append(equipment[0])   
                equipment[0] = commandList[1]
                items.remove(commandList[1])
                print("Equipped",commandList[1])
            elif commandList[1] in chestplate:
                if equipment[1] != '':
                     items.append(equipment[1])   
                equipment[1] = commandList[1]
                print("Equipped",commandList[1])
                items.remove(commandList[1])
            elif commandList[1] in leggings:
                if equipment[2] != '':
                     items.append(equipment[2])   
                equipment[2] = commandList[1]
                print("Equipped",commandList[1])
                items.remove(commandList[1])
            elif commandList[1] in boots:
                if equipment[3] != '':
                     items.append(equipment[3])   
                equipment[3] = commandList[1]
                print("Equipped",commandList[1])
                items.remove(commandList[1])
            elif commandList[1] in weapons:
                if equipment[4] != '':
                     items.append(equipment[4])   
                equipment[4] = commandList[1]
                print("Equipped",commandList[1])
                items.remove(commandList[1])
        if command == ("its" or command == "it's") and start == True and progress == 0:
            print("Oh, sorry for the typo. Here's the corrected version:\n")
            print(name,"stands at the entance of these cursed caves,\nwondering what treasure may lie in its depths.\n")
            typo = 1
        if (command == "entance" or command == "entrance") and start == True and typo == 1 and progress == 0:
            print("Listen, nobody's perfect alright? Jeez, just play the game already.\nYou're just wasting your own time, you know:\n")
            print(name,"stands at the entrance of these cursed caves,\nwondering what treasures may lie in its depths.\n")
            typo = 2
        if (command == "treasures" or command == "treasure") and start == True and typo == 2 and progress == 0:
            print("Yeah, I changed it. It isn't incorrect, it's just a creative choice.")
        if (command == "enter" or command == "" or command == "forward") and progress == 0 and start == True:
            if command == "":
                print("Very clever")
            print(name,"steps into the dank caves, the darkness starting to obscure their vison\nas they trek deeper into the cave.\nSuddenly,")
            monster(1)
            if alive:
                print("\nAfter that fight",name,"can continue *forward* into the caverns\n")
            progress += 1
        if (command == "forward") and progress < 8 and progress != 0:
            monster(1)
            if alive:
                print(name,"sees that the only way is *forward* and carries on")
            progress += 1
        elif command == "forward" and progress == 8 and kshop == False:
            print(name,"has finally come to a door. Outside of said door is a small shop\nfilled with nick-nacks.The shop is headed, to",name+"'s suprise, by a goblin.\nAs",name,"walks over to the stand, the goblin looks up at",name+".")
            print('The goblin thinks for a moment.\n')
            print('"Me... name... Kaarn"\n"Me... trade for shinies."')
            print("You can *browse* Kaarn's shop, go *back*, or go through the *door*.\n")
            kshop = True
        if command == "browse" and progress == 8 and kshop == True:
                shop("Kaarn",kwears)
                print("You can *browse* Kaarn's shop, go *back*, or go through the *door*.\n")
        if command == "back" and progress == 10 and kshop == True:
            print(name,"walks away from the door")
            monster(1)
            if alive:
                print("You can *browse* Kaarn's shop, go *back*, or go through the *door*.")
        if command == "door" and progress == 8 and kshop == True and not boss1:
            print(name,"pushes through the large stone door. Behind it, towering above you even while seated on a massive stone thone, is a giant.\n")
            if peace > 0:
                if war == 0:
                    print('"You must be a very noble soul to have made it here without killing."\n"That, or you belived if you fought you could not win."\n"It is a matter of which I care not."\n"I wish you safe passage in the lower levels,',cl4ss.lower()+'"\n')
                elif peace > 0:
                    print('"I do not know who you think you are to decide who lives or dies down here, but I ask"\n"you keep your antics to a minimum."\n')
                print("\nThe giant gestures to a path behind his chair, leading deeper into the caves.\nBut as you look around, you glance at something shiny at the throne's foot.\n"+ name,"remembers what they were told before traveling here, about treasure\nlying in the most dangerous places.\n")
                while True:
                    gkill = input("You can *attack* the giant, try to *distract him*,\nor *leave* deeper into the caves ")
                    if gkill == "leave":
                        print("And with this, the giant turns and watches",name,"as they push deeper into the caves.\n")
                        print("End of whatever this was. Thanks for playing. Type die to restart.")
                        break
                    if gkill == "distract":
                        if war < 3 and soci > 14:
                            print(name,"starts telling the giant of your story so far.\nHe seems slow to respond, but as",name,"tells him more and more of your journey traveling here,\nhe responds more and more. As he bursts into laughter at a well timed pun\n(this is a fantasy game),",name,"runs and reaches for whatever that glint was.\nAs",name,"reaches past eyeshot of the giant through the path, they look at the item.\n")
                            print("Acquired Giant's Locket")
                            items.append("giant's locket")
                            print("End of whatever this was. Thanks for playing. Type die to restart.")
                            break
                        else:
                            print(name,"tries to think of something to say, but can't think of anything.")
                    if gkill == "attack":
                        print(name,"runs at the giant, weapons drawn. The giant just sighs,\nand rises out of his chair.")
                        monster(10)
                        if alive:
                            print("With the giant felled,",name,"reaches and takes the treasure.")
                            print("Acquired Giant's Locket")
                            items.append("giant's locket")
                            print("End of whatever this was. Thanks for playing. Type die to restart.")
                        break
            else:
                    print('"You were a fool to come to this place."')
                    monster(10)
                    if alive and boss1 == True:
                        print("With the giant felled,",name,"reaches and takes the treasure.")
                        print("Acquired Giant's Locket")
                        items.append("giant's locket")
                        print("End of whatever this was. Thanks for playing. Type die to restart.")
    if alive == False:
        print(name,"has fallen.\ntype restart to restart")
        while True: 
            restart = input('')
            if restart == "restart":
                clear()
                begin()
                character()
                break
