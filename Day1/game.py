'''
角色： 生命值 魔力 ATK 等級 名字
怪物： 等級 生命值 ATK 名字
關卡： 第幾關 難度
'''
import random
import time

class Player:
    def __init__(self, name, lv=1):
        self.name = name
        self.lv = lv
        self.hp = 120 + self.lv*3 + random.randint(-20, 100)
        self.mp = 120 + self.lv*3 + random.randint(-20, 100)
        self.atk = 20 + self.lv*2 + random.randint(-3, 14)
        self.exp = 0
        self.bag = []
        self.money = 0

    def hurt(self, dmg):
        self.hp -= dmg
    def level_up(self):
        if self.exp >= self.lv * 10:
            self.lv += 1
            self.hp += 10
            self.atk += 5
            print(f'{self.name}升級了！現在等級：{self.lv}, HP: {self.hp}, ATK: {self.atk}')
    def recover(self):
        self.hp += 20
        if self.hp > 120 + self.lv*3 + 100:
            self.hp = 120 + self.lv*3 + 100
        print(f'{self.name}恢復了20點HP，現在HP: {self.hp}')
    def use_potion(self, potion):
        self.hp += potion.hp_restore
        if self.hp > 120 + self.lv*3 + 100:
            self.hp = 120 + self.lv*3 + 100
        print(f'{self.name}使用了{potion.name}，恢復了{potion.hp_restore}點HP，現在HP: {self.hp}')

class Monster:
    def __init__(self, lv, dif):
        #怪物等級
        self.lv = max(1, lv + random.randint(-2, 2) + random.randint(0, dif))
        self.hp = 100 + self.lv*3 + random.randint(-50, 100)
        self.atk = 10 + self.lv*2 + random.randint(-5, 10)
        self.name = [
                        "碎岩野豬 (Crag-tusk Boar)",
                        "影縛夜蝠 (Shadow-bound Bat)",
                        "燼火餘燼 (Cinder Remnant)",
                        "霜脈巨像 (Frost-vein Colossus)",
                        "霓虹液體怪 (Neon Slime)",
                        "荒骨收割者 (Barren-bone Reaper)",
                        "泣面樹精 (Weeping-face Treant)",
                        "虛空編織者 (Void Weaver)",
                        "翡翠鱗龍 (Emerald-scale Drake)",
                        "默示錄之眼 (Eye of Apocalypse)"
                    ][random.randint(0, 9)]
    def hurt(self, dmg):
        self.hp -= dmg
    
class Level:#關卡
    def __init__(self, lv, dif):
        self.lv = lv #第幾關
        self.dif = dif #難度
    def gen_monster(self): #關卡產生怪物的功能
        monster_list = [Monster(self.lv, self.dif) for _ in range(random.randint(1,3))]
        return monster_list
    
class Potion:
    def __init__(self, name, hp_restore):
        self.name = name
        self.hp_restore = hp_restore

class Shop:
    def __init__(self):
        self.items = [Potion("小型治療藥水", 20), Potion("中型治療藥水", 50), Potion("大型治療藥水", 100)]
    def buy(self, player, item_index):
        if item_index < len(self.items):
            price = {'0': 10, '1': 25, '2': 50}
            item = self.items[int(item_index)]
            player.bag.append(item)
            player.money -= price[item_index]
            print(f'{player.name}購買了{item.name}！')
        else:
            print('無效的物品索引！')
    
# l = Level(3, 2)
# ml = l.gen_monster()
# for m in ml:
#     print(f'name:{m.name}, lv:{m.lv}, hp:{m.hp}, atk:{m.atk}')

# p = Player('kevin')
# print(f'name:{p.name}, lv:{p.lv}, hp:{p.hp}, mp:{p.mp}, atk:{p.atk}')

story = '''
    ### 世界觀：織網者的隕落 
    # 在「艾索里亞」（Aethoria）的世界裡，
    # 萬物並非由物質組成，
    # 而是由一種名為**「原始絲線」 (Primal Threads)** 的魔力能量交織而成。
    # 維持這個世界運行的，是高懸於天際的虛空編織者。
    # 它們像是神明般的建築師，在虛空中不斷修復與優化現實的邏輯。
    #  然而，在一百年前，一場被稱為**「大崩潰」（The Great Null）**的災難發生了。
    
    ### 衝突：代碼的污染 不知名的「外源性病毒」侵蝕了虛空。
    # 原本負責維持秩序的編織者們陷入了瘋狂，它們開始將錯誤的邏輯編入現實： 
    # • 土地的異變： 森林裡的樹木長出了痛苦的人臉（泣面樹精），堅硬的岩石自我增殖，附著在生物身上（碎岩野豬）。
    # • 秩序的崩潰： 負責維持溫度的系統出錯，產生了永不消融的霜脈巨像。甚至連廢棄的魔力垃圾也產生了自我意識，演化成難以捉摸的霓虹液體怪。 
    # 最嚴重的威脅來自於**「默示錄之眼」——它是虛空編織者留下的最終安全協定，
    # 如今卻被判定為：「若世界無法修復，則徹底刪除。」
    
    ### 玩家的角色：覺醒者 (The Awakeners) 你是少數在崩潰中存活下來，並意外獲得了**「編織權限」**的凡人。 
    # 你發現自己能夠看見世界背後的「絲線」，並能透過戰鬥與擊敗這些「錯誤實體」來收集被污染的能量。
    # 你的使命是穿越荒骨收割者鎮守的死亡地帶，攀登至虛空之巔，在默示錄之眼徹底「重設」世界之前，重新編寫艾索里亞的命運。
'''

story = story.split('\n')

def ShowInfo(player):
    print(f'name:{player.name}, lv:{player.lv}, hp:{player.hp}, mp:{player.mp}, atk:{player.atk}')

def ShowMonsterInfo(monster):
    print(f'name:{monster.name}, lv:{monster.lv}, hp:{monster.hp}, atk:{monster.atk}')

def Description():
    print('歡迎來到「虛空編織：覺醒 (Voidweave: Awakening)」')
    print('請先建立您的角色')
    player = Player(input('請輸入角色名稱:\n'))
    print('以下是您的角色資訊：')
    ShowInfo(player)
    for i in story:
        print(i)
        time.sleep(1)
    return player

def PlayerAction(player:Player, monster:Monster):
    player_action = input('請輸入要採取的行動：\n 1.攻擊, 2.藥水')
    if player_action == '1':
        if random.randint(1, 100) <= 80:
            monster.hurt(player.atk)
            if monster.hp <= 0:
                monster.hp = 0
                player.recover()
                player.exp += monster.lv * 10
                player.money += monster.lv * 5
                print(f'{player.name}擊敗了{monster.name}！獲得了{monster.lv * 10}經驗值和{monster.lv * 5}金幣！')
            else:
                print(f'{monster.name}受到{player.atk}的傷害，血量剩餘：{monster.hp}')
        else:
            print(f'{player.name}的攻擊未命中！')
    elif player_action == '2':
        if player.bag:
            print('你有以下藥水：')
            for idx, item in enumerate(player.bag):
                print(f'{idx}. {item.name} (恢復{item.hp_restore} HP)')
            potion_choice = input('請輸入要使用的藥水索引，或輸入其他鍵取消：\n')
            if potion_choice.isdigit() and int(potion_choice) < len(player.bag):
                player.use_potion(player.bag[int(potion_choice)])
                del player.bag[int(potion_choice)]
            else:
                print('取消使用藥水。')
        else:
            print('你的背包裡沒有藥水！')
    return player, monster

def MonsterAction(player:Player, monster:Monster):
    monster_action = random.randint(1,1)
    if monster_action == 1:
        if random.randint(1, 100) <= 70:
            #命中
            player.hurt(monster.atk)
            if player.hp <= 0:
                print(f'{player.name}被{monster.name}擊敗了！遊戲結束。')
            else:
                print(f'{player.name}受到{monster.atk}的傷害，血量剩餘：{player.hp}')
        else:
            print(f'{monster.name}的攻擊未命中！')
    return player, monster

def main():
    #創角色
    player = Description()
    dif = 2
    #開始戰鬥
    for i in range(3):
        level = Level(i+1, dif)
        ml = level.gen_monster()
        for monster in ml:
            ShowMonsterInfo(monster)     
            while (player.hp > 0) and (monster.hp > 0):
                #player round
                player, monster = PlayerAction(player, monster)
                #monster round
                player, monster = MonsterAction(player, monster)
                player.level_up()
                Shop.buy(player, input('是否要購買藥水？輸入0, 1, 2購買對應的藥水，或輸入其他鍵跳過購買：\n'))
main()