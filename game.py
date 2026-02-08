import random

PLAYER_STAT = {
    "hp": 100,
    "base_attack_range": (2, 4),
    "current_weapon": None,
    "inventory": [],
    "gold": 99,
}

WEAPONS = {
    "old_knife":{
        "name": "Старый нож",
        "attack_range": (3, 5),
        "price": None,
        "rarity": "обычный",
        "id": 0,
        "description": "старый кухонный нож годится как временная замена"
    },

    "old_dagger": {
        "name": "Старый кинжал",
        "attack_range": (5, 7),
        "price": 10,
        "rarity": "необычный",
        "id": 1,
        "description": "короткий потрепанный кинжал в целом еще хорош"
    },
    "long_sword": {
        "name": "длинный меч",
        "attack_range": (15, 18),
        "price": 30,
        "rarity": "редкий",
        "id": 2,
        "description": "длинный хороший меч довольно острый"
    },
    "mithril_sword": {
        "name": "мифриловый меч",
        "attack_range": (25, 26),
        "price": 100,
        "rarity": "легендарный",
        "id": 3,
        "description": "очень хороший меч даже не видно что старый"
    },
    "sword_hades": {
        "name": "меч аида",
        "attack_range": (35, 37),
        "price": None,
        "rarity": "мифический",
        "id": 4,
        "description": "меч который считают мифом и не верят в его существование"
    },
    "hand_axe": {
        "name": "Ручной топор",
        "attack_range": (8, 12),
        "price": 15,
        "rarity": "необычный",
        "id": 11,
        "description": "Небольшой, но тяжелый топор, подходящий для рубящих ударов."
    },
    "war_hammer": {
        "name": "Боевой молот",
        "attack_range": (18, 22),
        "price": 40,
        "rarity": "редкий",
        "id": 12,
        "description": "Мощное дробящее оружие, пробивающее доспехи."
    },
    "battle_axe": {
        "name": "Секира",
        "attack_range": (22, 28),
        "price": 60,
        "rarity": "редкий",
        "id": 13,
        "description": "Двуручный топор огромной разрушительной силы."
    },
    "halberd": {
        "name": "Алебарда",
        "attack_range": (20, 25),
        "price": 50,
        "rarity": "редкий",
        "id": 14,
        "description": "Длинное древко с наконечником, сочетающим копье и топор."
    },
    "iron_mace": {
        "name": "Железная булава",
        "attack_range": (12, 16),
        "price": 25,
        "rarity": "необычный",
        "id": 15,
        "description": "Простая и надежная булава с шипастой головкой."
    },
    "short_spear": {
        "name": "Короткое копье",
        "attack_range": (7, 11),
        "price": 12,
        "rarity": "обычный",
        "id": 16,
        "description": "Колющее оружие, позволяющее держать врага на дистанции."
    },
    "executioner_axe": {
        "name": "Палаческий топор",
        "attack_range": (30, 35),
        "price": 150,
        "rarity": "легендарный",
        "id": 17,
        "description": "Массивный топор с широким лезвием, наводящий ужас одним видом."
    },
    "spiked_club": {
        "name": "Шипастая дубина",
        "attack_range": (4, 8),
        "price": 3,
        "rarity": "обычный",
        "id": 18,
        "description": "Грубое, но эффективное оружие, сделанное из корня дерева и гвоздей."
    },
}


POTIONS = {
    "small_potion": {
        "name": "Малое зелье здоровья",
        "heal_range": (10, 20),
        "price": 5,
        "rarity": "обычный",
        "id": 5,
        "description": "Восстанавливает немного здоровья"
    },
    "medium_potion": {
        "name": "Среднее зелье здоровья",
        "heal_range": (25, 40),
        "price": 15,
        "rarity": "необычный",
        "id": 6,
        "description": "Хорошее восстановление"
    },
    "large_potion": {
        "name": "Большое зелье здоровья",
        "heal_range": (50, 70),
        "price": 30,
        "rarity": "редкий",
        "id": 7,
        "description": "Сильное исцеление"
    },
    "weak_potion": {
        "name": "Слабое зелье здоровья",
        "heal_range": (5, 15),
        "price": 2,
        "rarity": "обычный",
        "id": 19,
        "description": "Дешевое и слабое снадобье, которое лучше, чем ничего."
    },
    "greater_potion": {
        "name": "Великое зелье здоровья",
        "heal_range": (75, 100),
        "price": 50,
        "rarity": "легендарный",
        "id": 20,
        "description": "Чудодейственный эликсир, заживляющий самые тяжелые раны."
    },
    "vitality_elixir": {
        "name": "Эликсир жизненных сил",
        "heal_range": (40, 50),
        "price": 25,
        "rarity": "редкий",
        "id": 21,
        "description": "Насыщенный отвар, возвращающий бодрость телу и духу."
    },
}

MONSTERS = {
    "goblin": {
        "name": "гоблин",
        "hp_range": (25, 35),
        "atack_range": (5, 10),
        "id": 8,
    },
    "orc": {
        "name": "орк",
        "hp_range": (45, 55),
        "atack_range": (10, 20),
        "id": 9,
    },
    "reptile": {
        "name": "рептилия",
        "hp_range": (65, 75),
        "atack_range": (20, 40),
        "id": 10,
    },
"giant_rat": {
        "name": "гигантская крыса",
        "hp_range": (15, 25),
        "atack_range": (3, 8),
        "id": 22,
    },
    "skeleton": {
        "name": "скелет",
        "hp_range": (30, 40),
        "atack_range": (8, 15),
        "id": 23,
    },
    "wolf": {
        "name": "волк",
        "hp_range": (35, 45),
        "atack_range": (10, 18),
        "id": 24,
    },
    "troll": {
        "name": "тролль",
        "hp_range": (80, 100),
        "atack_range": (25, 35),
        "id": 25,
    },
    "armored_orc": {
        "name": "орк в доспехах",
        "hp_range": (60, 75),
        "atack_range": (15, 25),
        "id": 26,
    },
    "cave_beast": {
        "name": "пещерный зверь",
        "hp_range": (55, 65),
        "atack_range": (20, 30),
        "id": 27,
    },
    "bandit": {
        "name": "бандит",
        "hp_range": (40, 50),
        "atack_range": (12, 22),
        "id": 28,
    },
    "minotaur": {
        "name": "минотавр",
        "hp_range": (120, 150),
        "atack_range": (35, 50),
        "id": 29,
    },
}


def find_item_by_id(item_id):
    all_items = {**WEAPONS, **POTIONS}

    for key, item in all_items.items():
        if item.get("id") == item_id:
            return key, item

    return None, None


def shop():
    print("Магазин:")
    for key, item in {**WEAPONS, **POTIONS}.items():
        if item.get('price'):
            print(f"ID: {item['id']} | {item['name']} | {item['price']} золота")

    try:
        item_id = int(input("\nВведите ID предмета: "))

        item_key, item_data = find_item_by_id(item_id)

        if item_data:
            if PLAYER_STAT['gold'] >= item_data["price"]:
                PLAYER_STAT['gold'] -= item_data["price"]
                PLAYER_STAT["inventory"].append(item_key)
                print(f'Куплено: {item_data["name"]}')
            else:
                print('Недостаточно золота!')
        else:
            print('Предмет не найден!')

    except ValueError:
        print("Введите число!")

def damage_calculator():
    base_damage_min, base_damage_max = PLAYER_STAT["base_attack_range"]

    if PLAYER_STAT['current_weapon']:
        weapon = WEAPONS[PLAYER_STAT['current_weapon']]
        weapon_min, weapon_max = weapon['attack_range']

        total_min = base_damage_min + weapon_min
        total_max = weapon_max + base_damage_max
        return total_min, total_max
    else:
        return base_damage_min, base_damage_max

def use_potion(potion_type):
    if potion_type in PLAYER_STAT['inventory']:
        potion = POTIONS[potion_type]
        healed_hp = random.randint(*potion["heal_range"])
        PLAYER_STAT['hp'] += healed_hp

        print(f'вы использовали {potion_type} и восстановили {healed_hp} здоровья')

def equip_weapon(weapon_type):
    if weapon_type in PLAYER_STAT['inventory']:
        PLAYER_STAT['current_weapon'] = weapon_type
        weapon = WEAPONS[weapon_type]
        print(f'вы надели {weapon["name"]}')
        return True
    else:
        print('у вас нет этого оружия')
        return False

def inventory_show():
    if PLAYER_STAT['current_weapon']:
        weapon = WEAPONS[PLAYER_STAT['current_weapon']]
        print(f'у вас {weapon["name"]}')
    else:
        print('у вас нет оружия')
    if PLAYER_STAT['inventory']:
        print('ваши предметы')
        for item in PLAYER_STAT['inventory']:
            if item in WEAPONS:
                weapon = WEAPONS[item]
                print(f'у вас {weapon["name"]} - {weapon["description"]}')
            if item in POTIONS:
                potion = POTIONS[item]
                print(f'у вас {potion["name"]} - {potion["description"]}')

def monsters_in_the_room(room):
    if room <= 4:
        return "goblin"

    elif room <= 8:
        return random.choice(["orc", "goblin", "skeleton", "giant_rat"])

    elif room <= 12:
        return random.choice(["reptile", "goblin", "orc", "wolf", "bandit"])

    elif room <= 16:
        return random.choice(["reptile", "cave_beast", "armored_orc", "skeleton", "orc"])

    elif room <= 20:
        return random.choice(["troll", "reptile", "cave_beast", "armored_orc", "minotaur"])

    else:
        return random.choice(["minotaur", "troll", "reptile", "cave_beast", "armored_orc", "orc", "wolf"])

def fight(player_hp, monster_type):
    monsters_data = MONSTERS[monster_type]

    monster_hp = random.randint(*monsters_data["hp_range"])
    monster_atack_min, monster_atack_max = monsters_data["atack_range"]
    monster_name = monsters_data["name"]

    print(f'вы встретили {monster_name}')
    print(f'его здоровье {monster_hp}')
    print('=' * 30)

    player_dmg_min, player_dmg_max = damage_calculator()

    while monster_hp > 0 and player_hp > 0:
        print('выберете действие')
        print('1 - удар')
        print('2 - выпить зелье')
        print('=' * 30)

        input_user_fight = int(input('Ваш выбор: '))
        print('=' * 30)
        if input_user_fight == 1:
            atack = random.randint(player_dmg_min, player_dmg_max)
            monster_hp -= atack
            print(f'вы нанесли монстру {atack} урона')
            print(f'у монстра осталось {monster_hp}')

        if input_user_fight == 2:
            potions_in_inventory = [item for item in PLAYER_STAT['inventory'] if item in POTIONS]

            if not potions_in_inventory:
                print('У вас нет зелий!')
                monster_atack = random.randint(monster_atack_min, monster_atack_max)
                player_hp -= monster_atack
                print(f'монстр нанес вам {monster_atack} урона')
            else:
                print('Ваши зелья:')
                for i, potion_type in enumerate(potions_in_inventory, 1):
                    potion = POTIONS[potion_type]
                    print(
                        f'{i}. {potion["name"]} (восстанавливает {potion["heal_range"][0]}-{potion["heal_range"][1]} HP)')

                try:
                    potion_choice = int(input('Выберите зелье (номер): '))
                    if 1 <= potion_choice <= len(potions_in_inventory):
                        selected_potion = potions_in_inventory[potion_choice - 1]
                        potion = POTIONS[selected_potion]

                        healed_amount = random.randint(*potion["heal_range"])
                        player_hp += healed_amount
                        print(f'Вы выпили {potion["name"]} и восстановили {healed_amount} HP')
                        print(f'Теперь у вас {player_hp} здоровья')

                        PLAYER_STAT['inventory'].remove(selected_potion)
                    else:
                        print('Неверный выбор')
                        monster_atack = random.randint(monster_atack_min, monster_atack_max)
                        player_hp -= monster_atack
                        print(f'монстр нанес вам {monster_atack} урона')
                except:
                    print('Ошибка ввода')
                    monster_atack = random.randint(monster_atack_min, monster_atack_max)
                    player_hp -= monster_atack
                    print(f'монстр нанес вам {monster_atack} урона')

            if player_hp <= 0:
                return 0, 0, False

            continue

        if monster_hp <= 0:
            print(f'вы победили монстра {monster_name}')
            gold_reward = random.randint(1, 2) if monster_type == "goblin" else \
                random.randint(2, 3) if monster_type == "orc" else \
                    random.randint(8, 15)

            PLAYER_STAT["gold"] += gold_reward
            print(f'Вы получили {gold_reward} золота')

            if random.randint(1, 100) <= 55:
                found_item = random.choice(["old_knife", "short_spear", "spiked_club"])
                PLAYER_STAT["inventory"].append(found_item)
                item_name = WEAPONS[found_item]["name"]
                print(f'Вы нашли: {item_name}!')

            elif random.randint(1, 100) <= 35:
                found_item = random.choice(["old_dagger", "hand_axe", "iron_mace"])
                PLAYER_STAT["inventory"].append(found_item)
                item_name = WEAPONS[found_item]["name"]
                print(f'Вы нашли: {item_name}!')

            elif random.randint(1, 100) <= 28:
                found_item = random.choice(["long_sword", "war_hammer", "battle_axe", "halberd"])
                PLAYER_STAT["inventory"].append(found_item)
                item_name = WEAPONS[found_item]["name"]
                print(f'Вы нашли: {item_name}!')

            elif random.randint(1, 100) <= 12:
                found_item = random.choice(["mithril_sword", "executioner_axe"])
                PLAYER_STAT["inventory"].append(found_item)
                item_name = WEAPONS[found_item]["name"]
                print(f'Вы нашли: {item_name}!')

            elif random.randint(1, 100) <= 2:
                found_item = "sword_hades"
                PLAYER_STAT["inventory"].append(found_item)
                item_name = WEAPONS["sword_hades"]["name"]
                print(f'Вы нашли: {item_name}!')

            # Для зелий:
            if random.randint(1, 100) <= 58:
                found_item = random.choice(["small_potion", "weak_potion"])
                PLAYER_STAT["inventory"].append(found_item)
                item_name = POTIONS[found_item]["name"]
                print(f'Вы нашли: {item_name}!')

            elif random.randint(1, 100) <= 32:
                found_item = "medium_potion"
                PLAYER_STAT["inventory"].append(found_item)
                item_name = POTIONS["medium_potion"]["name"]
                print(f'Вы нашли: {item_name}!')

            elif random.randint(1, 100) <= 27:
                found_item = random.choice(["large_potion", "vitality_elixir"])
                PLAYER_STAT["inventory"].append(found_item)
                item_name = POTIONS[found_item]["name"]
                print(f'Вы нашли: {item_name}!')

            elif random.randint(1, 100) <= 11:
                found_item = "greater_potion"
                PLAYER_STAT["inventory"].append(found_item)
                item_name = POTIONS["greater_potion"]["name"]
                print(f'Вы нашли: {item_name}!')

            return player_hp, gold_reward, True

        monster_atack = random.randint(monster_atack_min, monster_atack_max)
        player_hp -= monster_atack
        print(f'монстр нанес вам {monster_atack} урона')
        print('=' * 30)

        if player_hp <= 0:
            return 0, 0, False

    return player_hp, 0, False

room_number = 1

PLAYER_STAT['inventory'].append('old_knife')
PLAYER_STAT['inventory'].append('small_potion')

while PLAYER_STAT['hp'] > 0:
    print(f'золото {PLAYER_STAT["gold"]}')
    print(f'здоровье {PLAYER_STAT["hp"]}')
    print(f'ваша комната {room_number}')
    print('='*30)
    print('1 - идти дальше')
    print('2 - Отдохнуть')
    print('3 - выбрать оружие')
    print('4 - выпить зелье')
    print('5 - магазин')
    print('6 - выход')
    print(' ' * 1)
    try:
        input_user = int(input('Ваш выбор: '))
        print('=' * 30)
    except:
        print("Пожалуйста, введите число!")
        continue

    if input_user == 1:
        room_number += 1
        if random.randint(1, 100) <= 30:
            monster_type = monsters_in_the_room(room_number)
            PLAYER_STAT['hp'], gold_gained, won = fight(PLAYER_STAT['hp'], monster_type)
            PLAYER_STAT["gold"] += gold_gained

            if not won:
                print('вы проиграли')
                break
            else:
                if PLAYER_STAT['hp'] < 10:
                    healed_hp = random.randint(5, 10)
                    PLAYER_STAT['hp'] += healed_hp
                    print(f'востановленно {healed_hp} здоровья')
        else:
            found_gold = random.randint(0, 1)
            PLAYER_STAT["gold"] += found_gold
            print('комната пустая')
            if found_gold > 0:
                print(f'вы нашли {found_gold} золота')
                print('=' * 30)
            else:
                print('вы ничего не нашли')
                print('=' * 30)

    elif input_user == 2:
        healed_hp = random.randint(4, 9)
        PLAYER_STAT['hp'] += healed_hp
        if PLAYER_STAT['hp'] > 100:
            PLAYER_STAT['hp'] = 100
        print(f'вы отдохнули и востановили {healed_hp}')

        if PLAYER_STAT['hp'] == 100:
            print('у вас максимум здоровья')
            print('=' * 30)
            continue

        if random.randint(1, 100) <= 25:
            monster_type = monsters_in_the_room(room_number)
            won = fight(PLAYER_STAT['hp'], monster_type)

    elif input_user == 3:
        weapons = [item for item in PLAYER_STAT['inventory'] if item in WEAPONS]
        if weapons:
            print("ваше оружие:")
            for i, weapon_type in enumerate(weapons, 1):
                weapon = WEAPONS[weapon_type]
                print(f"{i}. {weapon['name']}")
                print('=' * 30)
            try:
                choice = int(input("выберите оружие (номер): "))
                print('=' * 30)
                if 1 <= choice <= len(weapons):
                    equip_weapon(weapons[choice - 1])
                else:
                    print("неверный выбор")
                    print('=' * 30)
            except:
                print("ошибка ввода")
                print('=' * 30)
        else:
            print("у вас нет оружия")
            print('=' * 30)

    elif input_user == 4:
        potions = [item for item in PLAYER_STAT['inventory'] if item in POTIONS]
        if potions:
            print("ваши зелья:")
            for i, potion_type in enumerate(potions, 1):
                potions = POTIONS[potion_type]
                print(f"{i}. {potions['name']}")
                print('=' * 30)
            try:
                choice = int(input("выберите зелье (номер): "))
                print('=' * 30)
                if 1 <= choice <= len(POTIONS):
                    use_potion(potions[choice - 1])
                else:
                    print("неверный выбор")
                    print('=' * 30)
            except:
                print("ошибка ввода")
                print('=' * 30)
        else:
            print("у вас нет зелий")
            print('=' * 30)

    elif input_user == 5:
        shop()

    elif input_user == 6:
        print('пока')
        exit()