# Dark Dungeon

A text-based RPG written in Python. Enter the dungeon, fight monsters, collect items, level up, and buy or sell items in the shop.

## Features

- Character system with HP, Attack, Defense, Gold, Level, and XP
- Turn-based combat against enemies
- Level-up system with stat increases
- Items:
  - Weapons
  - Armor
  - Potions
  - Experience Orbs
- Inventory system with limited capacity
- Shop system for buying and selling items
- Random dungeon with 50 rooms and a final Boss Room
- Room types: enemy, treasure, trap, and empty room
- Safe room with a shop every 10 rooms

## Requirements

- Python 3.8 or higher
- No external libraries required
- Uses only standard library modules: `time`, `random`

## How to Run

~~~bash
python darkdungeon.py
~~~

Or on some systems:

~~~bash
python3 darkdungeon.py
~~~

## How to Play

After starting the game, enter your name. Then use the following commands in the main menu:

| Command | Action |
|---------|--------|
| `start` | Enter the dungeon |
| `shop` | Open the shop |
| `exit` | Exit the game |

Inside the shop:

| Command | Action |
|---------|--------|
| `buy` | Buy an item |
| `sell` | Sell an item |
| `exit` | Leave the shop |

## Enemies

| Enemy | HP | Attack | Defense | Gold | XP |
|-------|----|--------|---------|------|----|
| Rat | 25 | 10 | 5 | 5 | 10 |
| Goblin | 50 | 20 | 20 | 10 | 20 |
| Zombie | 100 | 30 | 10 | 15 | 30 |
| Spirit | 100 | 25 | 50 | 25 | 35 |
| Golem | 200 | 50 | 40 | 30 | 50 |
| The Dark Dragon (Boss) | 550 | 150 | 100 | 1000 | 1000 |

## Shop Items

### Weapons

| Name | Price | Damage Bonus |
|------|-------|--------------|
| Bow | 90 | 20 |
| Dagger | 100 | 25 |
| Sword | 100 | 20 |
| Axe | 120 | 35 |

### Armor

| Name | Price | Defense Bonus |
|------|-------|---------------|
| Wooden Armor | 60 | 20 |
| Steel Armor | 100 | 40 |
| Mythril Armor | 150 | 60 |

### Potions

| Name | Price | Healing |
|------|-------|---------|
| Common Potion | 20 | 20 |
| Rare Potion | 50 | 50 |
| Mythic Potion | 100 | 100 |

### Experience Orbs

| Name | Price | Bonus XP |
|------|-------|----------|
| Common Exp Orb | 20 | 20 |
| Rare Exp Orb | 50 | 50 |
| Mythic Exp Orb | 100 | 100 |

## Game Mechanics

- **Combat:** Every attack deals at least 1 damage, even if the enemy's defense is higher
- **Level Up:** Requires 100 XP
- **Level Up Rewards:** +20 Max HP, +20 Attack, +10 Defense, and full HP restore
- **Inventory:** Default capacity is 10 items
- **Selling:** Items sell for 50% of their original price
- **Rooms:** 50 random rooms + final Boss Room
- **Dungeon Shop:** Appears every 10 rooms

## Project Structure

~~~text
dark-dungeon/
├── darkdungeon.py
├── README.md
└── .gitignore
~~~

## Technologies

- Python 3
- Standard library: `time`, `random`

## License

This project is licensed under the MIT License.

## Author

- GitHub: [ali ahmadi](https://github.com/aliahmadi002)