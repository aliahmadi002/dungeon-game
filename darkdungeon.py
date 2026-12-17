import time
import random


class Character:
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense

    def is_alive(self):
        return self.hp > 0

    def attack_damage(self, enemy):
        damage = self.attack - enemy.defense
        return max(1, damage)

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0


class Player(Character):
    def __init__(self, name, hp=100, max_hp=100, attack=70, defense=30,
                 gold=0, level=1, xp=0):
        super().__init__(name, hp, attack, defense)
        self.max_hp = max_hp
        self.gold = gold
        self.level = level
        self.xp = xp
        self.inventory = Inventory()
        self.base_attack = attack
        self.equipped_weapon = None

    def heal(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def gain_xp(self, amount):
        self.xp += amount
        while self.xp >= 100:
            self.level_up()

    def equip_weapon(self, weapon):
        self.attack = self.base_attack + weapon.damage_bonus
        self.equipped_weapon = weapon
        print('you have equipped your weapon')

    def use_potion(self, item):
        if not isinstance(item, Potion):
            print('this item is not a potion')
            return False
        if item not in self.inventory.items:
            print('this item is not in your inventory')
            return False
        self.heal(item.healing)
        self.inventory.remove(item)
        print('you have been healed')
        return True

    def level_up(self):
        print('YOU HAVE LEVELED UP!!')
        self.level += 1
        self.max_hp += 20
        self.hp = self.max_hp
        self.base_attack += 20
        self.attack += 20
        self.defense += 10
        self.xp -= 100

    def show_stats(self):
        print(f'player name: {self.name}')
        print(f'hp: {self.hp}/{self.max_hp}')
        print(f'level: {self.level}')
        print(f'xp: {self.xp}')
        print(f'attack: {self.attack}')
        print(f'defense: {self.defense}')
        print(f'gold: {self.gold}')


class Enemy(Character):
    def __init__(self, name, attack, hp, defense, gold_reward, exp_reward):
        super().__init__(name, hp, attack, defense)
        self.gold_reward = gold_reward
        self.exp_reward = exp_reward


class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f'{self.name} price:{self.price}'


class Weapon(Item):
    def __init__(self, name, price, damage_bonus):
        super().__init__(name, price)
        self.damage_bonus = damage_bonus


class Armor(Item):
    def __init__(self, name, price, defense_bonus):
        super().__init__(name, price)
        self.defense_bonus = defense_bonus


class Potion(Item):
    def __init__(self, name, price, healing):
        super().__init__(name, price)
        self.healing = healing


class ExpOrb(Item):
    def __init__(self, name, price, bonus_exp):
        super().__init__(name, price)
        self.bonus_exp = bonus_exp


class Inventory:
    def __init__(self, capacity=10):
        self.items = []
        self.capacity = capacity

    def add(self, item):
        if len(self.items) >= self.capacity:
            print('your inventory is full')
            return False
        self.items.append(item)
        return True

    def remove(self, item):
        if item in self.items:
            self.items.remove(item)
            return True
        return False

    def show_items(self):
        if not self.items:
            print('your inventory is empty')
        else:
            for item in self.items:
                print(item)


class Shop:
    def __init__(self, name, buy_multiplier=1.0, sell_multiplier=0.5):
        self.name = name
        self.buy_multiplier = buy_multiplier
        self.sell_multiplier = sell_multiplier
        self.items = []

    def show_items(self):
        if not self.items:
            print('the store is empty')
        else:
            for item in self.items:
                print(item)

    def buy_item(self, player, item):
        if item not in self.items:
            print('this item is not in the shop')
            return False
        full_price = item.price * self.buy_multiplier
        if player.gold < full_price:
            print('not enough gold')
            return False
        if not player.inventory.add(item):
            print('not enough storage')
            return False
        player.gold -= full_price
        self.items.remove(item)
        print('item purchased')
        return True

    def sell_item(self, player, item):
        if item not in player.inventory.items:
            print('item is not in your inventory')
            return False
        if player.equipped_weapon is item:
            player.equipped_weapon = None
            player.attack = player.base_attack
        sell_price = item.price * self.sell_multiplier
        player.gold += sell_price
        player.inventory.remove(item)
        self.items.append(item)
        print(f'item sold for {sell_price} gold')
        return True


class Room:
    def __init__(self, name, enemy=None, item=None, trap=None):
        self.name = name
        self.enemy = enemy
        self.item = item
        self.trap = trap

    def enter(self, player):
        if self.enemy is not None:
            print(f'you have encountered {self.enemy.name}')
            time.sleep(1)
            return self.enemy
        elif self.item is not None:
            print('you have encountered treasure')
            if not player.inventory.add(self.item):
                print('not enough storage')
                return None
            print(f'{self.item.name} added to your inventory')
            if isinstance(self.item, Weapon):
                if player.equipped_weapon is None:
                    player.equip_weapon(self.item)
                    print(f'you have equipped {self.item.name}')
                elif self.item.damage_bonus > player.equipped_weapon.damage_bonus:
                    player.equip_weapon(self.item)
                    print(f'you found a better weapon and equipped {self.item.name}')
                else:
                    print(f'your current weapon is better than {self.item.name}')
            return None
        elif self.trap is not None:
            player.take_damage(self.trap)
            print(f'you have encountered a trap (your hp: {player.hp})')
            time.sleep(1)
            return None
        else:
            print('this room is empty')
            time.sleep(1)
            return None


class Dungeon:
    def __init__(self, name):
        self.name = name
        self.rooms = []
        self.current_room_index = 0

    def add_room(self, room):
        self.rooms.append(room)

    def combat(self, player, enemy):
        print(f'\n--- combat started: {player.name} vs {enemy.name} ---')
        while player.is_alive() and enemy.is_alive():
            damage = player.attack_damage(enemy)
            enemy.take_damage(damage)
            print(f'you have dealt {damage} to {enemy.name} (enemy hp: {enemy.hp})')
            time.sleep(1)
            if not enemy.is_alive():
                print(f'you have defeated {enemy.name}')
                player.gold += enemy.gold_reward
                player.gain_xp(enemy.exp_reward)
                print(f'you have gained {enemy.gold_reward} gold and {enemy.exp_reward} xp!')
                break
            enemy_damage = enemy.attack_damage(player)
            player.take_damage(enemy_damage)
            print(f'you have taken {enemy_damage} damage from {enemy.name} (your hp: {player.hp})')
            time.sleep(1)
            if not player.is_alive():
                print('\nyou have been defeated ... game over')
                break

    def explore(self, player, shop, game):
        print(f'welcome to the {self.name}')
        while player.is_alive() and self.current_room_index < len(self.rooms):
            current_room = self.rooms[self.current_room_index]
            print(f'\n--- room {self.current_room_index + 1}: {current_room.name} ---')
            enemy = current_room.enter(player)
            if enemy is not None:
                self.combat(player, enemy)
                if not player.is_alive():
                    break
            if self.current_room_index % 10 == 0 and self.current_room_index != 0:
                print('you have found a safe room, here is the shop')
                game.shop_menu()
            time.sleep(1.5)
            self.current_room_index += 1
        if player.is_alive():
            print('\nyou have cleared the dungeon! victory')
        else:
            print('\ngame over')


class Game:
    def __init__(self):
        player_name = input('enter your name: ')
        self.player = Player(player_name)
        self.dungeon = Dungeon('the dark catacombs')
        self.shop = Shop('merchant')
        self.shop.items.extend([
            Weapon('sword', price=100, damage_bonus=20),
            Weapon('axe', price=120, damage_bonus=35),
            Weapon('bow', price=90, damage_bonus=20),
            Weapon('dagger', price=100, damage_bonus=25),
            Armor('wooden armor', price=60, defense_bonus=20),
            Armor('steel armor', price=100, defense_bonus=40),
            Armor('mythirel armor', price=150, defense_bonus=60),
            Potion('common potion', price=20, healing=20),
            Potion('rare potion', price=50, healing=50),
            Potion('mythic potion', price=100, healing=100),
            ExpOrb('common exp orb', price=20, bonus_exp=20),
            ExpOrb('rare exp orb', price=50, bonus_exp=50),
            ExpOrb('mythic exp orb', price=100, bonus_exp=100)
        ])

    def main_menu(self):
        while True:
            print('\nMAIN MENU')
            print('type start to enter the dungeon')
            print('type shop to open the shop')
            print('type exit to exit the game')
            command = input('> ').lower()
            if command == 'start':
                self.play_game()
            elif command == 'shop':
                self.shop_menu()
            elif command == 'exit':
                print('goodbye...')
                break
            else:
                print('invalid command!!!')

    def shop_menu(self):
        while True:
            print('\nSHOP MENU')
            print('type buy to buy items')
            print('type sell to sell items')
            print('type exit to exit shop')
            command = input('> ').lower()
            if command == 'buy':
                if not self.shop.items:
                    print('the shop is empty')
                    continue
                for index, item in enumerate(self.shop.items):
                    print(f'{index + 1}. {item.name} {item.price} gold')
                try:
                    choice = int(input('enter the number of item (0 to cancel): '))
                    if 1 <= choice <= len(self.shop.items):
                        selected_item = self.shop.items[choice - 1]
                        self.shop.buy_item(self.player, selected_item)
                    elif choice != 0:
                        print('invalid number')
                except ValueError:
                    print('please enter a valid number')
            elif command == 'sell':
                if len(self.player.inventory.items) == 0:
                    print('your inventory is empty')
                    continue
                for index, item in enumerate(self.player.inventory.items):
                    sell_price = item.price * self.shop.sell_multiplier
                    print(f'{index + 1}. {item.name} sells for {sell_price} gold')
                try:
                    choice = int(input('enter the number of item (0 to cancel): '))
                    if 1 <= choice <= len(self.player.inventory.items):
                        selected_item = self.player.inventory.items[choice - 1]
                        self.shop.sell_item(self.player, selected_item)
                    elif choice != 0:
                        print('invalid number')
                except ValueError:
                    print('please enter a valid number')
            elif command == 'exit':
                break
            else:
                print('invalid command')

    def play_game(self):
        self.dungeon.rooms.clear()
        self.dungeon.current_room_index = 0

        enemy_factories = [
            lambda: Enemy('goblin', hp=50, attack=20, defense=20, gold_reward=10, exp_reward=20),
            lambda: Enemy('zombie', hp=100, attack=30, defense=10, gold_reward=15, exp_reward=30),
            lambda: Enemy('golem', hp=200, attack=50, defense=40, gold_reward=30, exp_reward=50),
            lambda: Enemy('spirit', hp=100, attack=25, defense=50, gold_reward=25, exp_reward=35),
            lambda: Enemy('rat', hp=25, attack=10, defense=5, gold_reward=5, exp_reward=10)
        ]

        item_factories = [
            lambda: Weapon('sword', price=100, damage_bonus=20),
            lambda: Weapon('axe', price=120, damage_bonus=35),
            lambda: Weapon('bow', price=90, damage_bonus=20),
            lambda: Weapon('dagger', price=100, damage_bonus=25),
            lambda: Armor('wooden armor', price=60, defense_bonus=20),
            lambda: Armor('steel armor', price=100, defense_bonus=40),
            lambda: Armor('mythirel armor', price=150, defense_bonus=60),
            lambda: Potion('common potion', price=20, healing=20),
            lambda: Potion('rare potion', price=50, healing=50),
            lambda: Potion('mythic potion', price=100, healing=100),
            lambda: ExpOrb('common exp orb', price=20, bonus_exp=20),
            lambda: ExpOrb('rare exp orb', price=50, bonus_exp=50),
            lambda: ExpOrb('mythic exp orb', price=100, bonus_exp=100)
        ]

        selected_rooms = []

        for _ in range(50):
            random_num = random.choice(range(1, 5))

            if random_num == 1:
                enemy = random.choice(enemy_factories)()
                selected_rooms.append(Room('Dark corridor', enemy=enemy))
            elif random_num == 2:
                item = random.choice(item_factories)()
                selected_rooms.append(Room('Treasure vault', item=item))
            elif random_num == 3:
                selected_rooms.append(Room('Spike Trap', trap=25))
            else:
                selected_rooms.append(Room('Empty hall'))

        boss = Enemy(
            'The Dark Dragon',
            hp=550,
            attack=150,
            defense=100,
            gold_reward=1000,
            exp_reward=1000
        )
        selected_rooms.append(Room('BOSS ROOM', enemy=boss))

        for room in selected_rooms:
            self.dungeon.add_room(room)

        self.dungeon.explore(self.player, self.shop, self)


if __name__ == '__main__':
    my_game = Game()
    my_game.main_menu()