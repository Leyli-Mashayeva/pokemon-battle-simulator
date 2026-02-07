"""
Leyli Mashayeva 61230019 EEE

Content:
    0. importing
    1. class Pokemon
    2. class PokemonDataLoader
    3. class PokemonGUI
    4. class BattleGUI
    5. class Battle
    6. class StatisticsAnylizer
    7. main

Uses clean data, in which hp is already multiplied by 5

"""

import matplotlib.pyplot as plt
from tkinter import messagebox
from tkinter.ttk import *
from tkinter import *
import pandas as pd
import random
import csv
from PIL import Image, ImageTk

class Pokemon:
    def __init__(self, name, element, hp, attack):
        self.name = name
        self.element = element
        self.hp = hp
        self.attack = attack
    
    def __str__(self):
        return f"{self.name} ({self.element}) - HP: {self.hp}, Attack: {self.attack}"

class PokemonDataLoader:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.pokemon_data = self.load_pokemon_data()
        self.pokemon_data2 = self.load_pokemon_data2()
        self.organized_data = self.organized_pokemon_data()
        self.battle_data = [] # it is initialized in this class so that it is not reinitialized back to empty 
        
    # loader for pokemon class
    def load_pokemon_data(self):
        pokemon_data = []
        with open(self.csv_file, 'r') as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                _, name, element, hp, attack = row
                hp = int(hp)
                attack = int(attack)
                pokemon_data.append(Pokemon(name, element, hp, attack))
        return pokemon_data

    # loader for further formating data 
    def load_pokemon_data2(self):
        pokemon_data2 = {}
        with open(self.csv_file, 'r', newline='') as file:
            reader = csv.reader(file)
            next(reader) 
            for row in reader:
                index, name, element, hp, attack = row
                index = int(index)
                if index % 3 == 0:
                    if name not in pokemon_data2:
                        pokemon_data2[name] = []
                hp = int(hp)
                attack = int(attack)
                if name not in pokemon_data2:
                    pokemon_data2[name] = []
                pokemon_data2[name].append([name, element, hp, attack])
        return pokemon_data2

    # this data is formatted for evolution method. It is represented at the bottom of this file (commented)
    def organized_pokemon_data(self):
        organized_data = {}
        pokemon_names = list(self.pokemon_data2.keys())
        i = 0
        while i < len(pokemon_names):
            group_key = pokemon_names[i]
            organized_data[group_key] = {}
            for j in range(3):
                if i + j < len(pokemon_names):
                    pokemon_key = pokemon_names[i + j]
                    organized_data[group_key][j + 1] = self.pokemon_data2[pokemon_key][0]
            i += 3
        return organized_data
    
class PokemonGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Pokemon")

        self.loader = PokemonDataLoader('cleanPokemon.csv')
        self.pokemon_data = self.loader.load_pokemon_data()
        self.pokemon_images = {}
        for pokemon in self.pokemon_data:
            image_path = f"images\\{pokemon.name}.png"
            self.pokemon_images[pokemon.name] = image_path
        
        self.player1_pokemon = None
        self.player2_pokemon = None
        self.current_player = 1

        self.player1_score = 0
        self.player2_score = 0
        self.max_score = 3
        
        self.create_player_window()

    def create_player_window(self):
        self.clear_all()
        
        self.choose_label = Label(self.master, text= f"Player {self.current_player} chooses Pokemon!")
        self.choose_label.grid(row=0, column=0, columnspan=2, pady=5)

        placeholder_image = Image.open("images\\none.png")
        placeholder_image = placeholder_image.resize((200, 200), Image.LANCZOS)
        self.placeholder_photo = ImageTk.PhotoImage(placeholder_image)

        self.character_label = Label(self.master, image=self.placeholder_photo)
        self.pokemon_list = Listbox(self.master)
        for pokemon_group in self.loader.organized_data:
            self.pokemon_list.insert(END, pokemon_group)

        self.pokemon_list.bind("<<ListboxSelect>>", self.show_pokemon_image)
        self.choose_button = Button(self.master, text="Choose!", command=self.choose_pokemon)
        
        if self.current_player == 1:
            self.character_label.grid(row=1, column=1, padx=10, pady=10)
            self.pokemon_list.grid(row=1, column=0, padx=10, pady=10)
            self.choose_button.grid(row=2, column=1, pady=10)
        else:
            self.character_label.grid(row=1, column=0, padx=10, pady=10)
            self.pokemon_list.grid(row=1, column=1, padx=10, pady=10)
            self.choose_button.grid(row=2, column=0, pady=10)

       
    def show_pokemon_image(self, event):
        selected_index = self.pokemon_list.curselection()
        if selected_index:
            selected_pokemon_name = self.pokemon_list.get(selected_index)
            selected_pokemon = [pokemon for pokemon in self.pokemon_data if pokemon.name == selected_pokemon_name][0]
            if self.current_player == 1:
                self.player1_pokemon = selected_pokemon
            else:
                self.player2_pokemon = selected_pokemon
            image_path = self.pokemon_images.get(selected_pokemon_name)
            if image_path:
                image = Image.open(image_path)
                image = image.resize((200, 200), Image.LANCZOS)
                photo = ImageTk.PhotoImage(image)
                self.character_label.config(image=photo)
                self.character_label.image = photo
    
    def choose_pokemon(self):
        if self.player1_pokemon and self.player2_pokemon:
            self.start_battle()
        else:
            self.current_player = 2 if self.current_player == 1 else 1
            self.create_player_window()

    def clear_all(self):
        for widget in self.master.winfo_children():
            widget.destroy()

    def start_battle(self):
        self.clear_all()
        battle_frame = Frame(self.master)
        battle_frame.pack()
        analyzer = StatisticsAnylizer(self.loader.battle_data)
        battle = Battle(self.player1_pokemon, self.player2_pokemon, None, self.loader)
        battle_gui = BattleGUI(battle_frame, battle, self.player1_pokemon, self.player2_pokemon, self, analyzer)
        battle.battle_gui = battle_gui
        
        


class BattleGUI:
    def __init__(self, master, battle, player1_pokemon, player2_pokemon, pokemon_gui, analyzer):
        self.master = master
        self.battle = battle
        self.player1_pokemon = player1_pokemon
        self.player2_pokemon = player2_pokemon
        self.pokemon_gui = pokemon_gui
        self.analyzer = analyzer
        self.create_battle_window()

    def create_battle_window(self):

        self.label_player1 = Label(self.master, text="Player 1")
        self.label_player1.grid(row=0, column=0, columnspan=2, padx=5)
        self.label_player2 = Label(self.master, text="Player 2")
        self.label_player2.grid(row=0, column=4, columnspan=2, padx=5)

        self.label_score1 = Label(self.master, text=f"Score: {self.pokemon_gui.player1_score}")
        self.label_score1.grid(row=1, column=0, columnspan=2, padx=5)

        self.label_score2 = Label(self.master, text=f"Score: {self.pokemon_gui.player2_score}")
        self.label_score2.grid(row=1, column=4, columnspan=2, padx=5)

        self.progressbar_player1 = Progressbar(self.master, style="Green.Horizontal.TProgressbar", orient=HORIZONTAL, length=200, mode='determinate', maximum=self.player1_pokemon.hp, value=self.player1_pokemon.hp)
        self.progressbar_player1.grid(row=2, column=0, columnspan=2, padx=5, pady=10, sticky=E)

        self.progressbar_player2 = Progressbar(self.master, style="Green.Horizontal.TProgressbar", orient=HORIZONTAL, length=200, mode='determinate',  maximum=self.player2_pokemon.hp, value=self.player2_pokemon.hp)
        self.progressbar_player2.grid(row=2, column=4, columnspan=2, pady=10, sticky=E)

        self.hp_player1_label = Label(self.master, text=f"{self.player1_pokemon.hp}/{self.player1_pokemon.hp}")
        self.hp_player1_label.grid(row=2, column=2, padx=5, sticky=W)

        self.hp_player2_label = Label(self.master, text=f"{self.player2_pokemon.hp}/{self.player2_pokemon.hp}")
        self.hp_player2_label.grid(row=2, column=6, padx=10, sticky=W)

        img_player1 = Image.open(f"images\\{self.player1_pokemon.name}.png")
        img_player1 = img_player1.resize((200, 200), Image.LANCZOS)
        photo_player1 = ImageTk.PhotoImage(img_player1)
        label_img_player1 = Label(self.master, image=photo_player1)
        label_img_player1.image = photo_player1
        label_img_player1.grid(row=3, column=0, columnspan=3, padx=20, pady=10)

        img_player2 = Image.open(f"images\\{self.player2_pokemon.name}.png")
        img_player2 = img_player2.resize((200, 200), Image.LANCZOS)
        photo_player2 = ImageTk.PhotoImage(img_player2)
        label_img_player2 = Label(self.master, image=photo_player2)
        label_img_player2.image = photo_player2
        label_img_player2.grid(row=3, column=4, columnspan=3, padx=20, pady=10)

        self.physical_button_player1 = Button(self.master, text="physical", command=lambda:self.attack("Physical", self.player1_pokemon))
        self.physical_button_player1.grid(row=4, column=0, sticky=E, pady=10)
        self.elemental_button_player1 = Button(self.master, text="elemental", command=lambda:self.attack("Elemental",self.player1_pokemon))
        self.elemental_button_player1.grid(row=4, column=1, sticky=W, pady=10)

        self.physical_button_player2 = Button(self.master, text="physical", command=lambda:self.attack("Physical", self.player2_pokemon), state=DISABLED)
        self.physical_button_player2.grid(row=4, column=4, sticky=E, pady=10)
        self.elemental_button_player2 = Button(self.master, text="elemental", command=lambda:self.attack("Elemental", self.player2_pokemon), state=DISABLED)
        self.elemental_button_player2.grid(row=4, column=5, sticky=W, pady=10)

        self.space_label = Label(self.master, text="       ")
        self.space_label.grid(row=0, column=3, padx=10, rowspan=5)

    def update_hp(self, player1_hp, player2_hp):
        self.hp_player1_label.config(text=f"{player1_hp}/{self.player1_pokemon.hp}")
        self.hp_player2_label.config(text=f"{player2_hp}/{self.player2_pokemon.hp}")
        
    def update_progressbar(self, player1_hp, player2_hp):
        self.progressbar_player1['value'] = player1_hp
        self.progressbar_player2['value'] = player2_hp

    def update_revived_progressbar(self, pokemon, revived_hp):
        if pokemon == self.player1_pokemon:
            self.progressbar_player1.config(maximum=pokemon.hp, value=revived_hp)
        elif pokemon == self.player2_pokemon:
            self.progressbar_player2.config(maximum=pokemon.hp, value=revived_hp)
     
    def attack(self, move_type, attacker):
        if attacker == self.player1_pokemon:
            defender = self.player2_pokemon
        else:
            defender = self.player1_pokemon
        self.battle.perform_attack(move_type, attacker, defender)
        self.disable_buttons(attacker)

    def disable_buttons(self, attacker):
        if attacker == self.player1_pokemon:
            if self.physical_button_player1.winfo_exists() and self.elemental_button_player1.winfo_exists():
                self.physical_button_player1.config(state=DISABLED)
                self.elemental_button_player1.config(state=DISABLED)
            if self.physical_button_player2.winfo_exists() and self.elemental_button_player2.winfo_exists():
                self.physical_button_player2.config(state=NORMAL)
                self.elemental_button_player2.config(state=NORMAL) 
        else:
            if self.physical_button_player1.winfo_exists() and self.elemental_button_player1.winfo_exists():
                self.physical_button_player1.config(state=NORMAL)
                self.elemental_button_player1.config(state=NORMAL)
            if self.physical_button_player2.winfo_exists() and self.elemental_button_player2.winfo_exists():
                self.physical_button_player2.config(state=DISABLED)
                self.elemental_button_player2.config(state=DISABLED) 
    
    def show_attack_info(self, attacker, damage):
        if damage > 50:
            messagebox.showwarning("Critical!", "Critical attack with high damage!")
        messagebox.showinfo(f"{attacker.name} attacks!", f"{attacker.name} hit {damage} damage!")
    
    def check_winner(self, player1_hp, player2_hp, player1, player2):
        winner = None

        if player2_hp == 0:
            winner = "Player 1"
            self.pokemon_gui.player1_score += 1
            self.label_score1.config(text=f"Score: {self.pokemon_gui.player1_score}")
        elif player1_hp == 0:
            winner = "Player 2"
            self.pokemon_gui.player2_score += 1
            self.label_score2.config(text=f"Score: {self.pokemon_gui.player2_score}")

        if winner:
            messagebox.showinfo("Win!", f"{winner} Won!")

            if self.pokemon_gui.player1_score == self.pokemon_gui.max_score or self.pokemon_gui.player2_score == self.pokemon_gui.max_score:
                self.end_game(winner)
            else:
                if winner == "Player 1":
                    self.battle.evolve_pokemon(player1)
                    self.player2_pokemon = None
                    self.pokemon_gui.current_player = 2
                else:
                    self.battle.evolve_pokemon(player2)
                    self.player1_pokemon = None
                    self.pokemon_gui.current_player = 1

                self.pokemon_gui.create_player_window()

            
    def end_game(self, winner):
        messagebox.showinfo("Game Over!", f"{winner} wins the game!\nYou can analyze data now.")
        self.battle.save_battle_data_to_excel()
        self.analyzer.plot_data()
     

class Battle:
    def __init__(self, player1, player2, battle_gui, loader):
        self.player1 = player1
        self.player2 = player2
        self.current_attacker = player1
        self.current_defender = player2
        self.battle_gui = battle_gui
        self.player1_hp = player1.hp
        self.player2_hp = player2.hp
        self.loader = loader
        self.current_level_player1 = 1
        self.current_level_player2 = 1
        
    
    def switch_turn(self):
        self.current_attacker, self.current_defender = self.current_defender, self.current_attacker
      
    def perform_attack(self, move, attacker, defender):
        damage = self.calculate_damage(attacker, defender, move)
        player1_damage = 0
        player2_damage = 0
        player1_move = None
        player2_move = None 
        if attacker == self.player1:
            player2_damage = damage
            player1_move = move
            self.player2_hp -= damage
            if self.player2_hp < 0:
                self.player2_hp = 0
        else:
            self.player1_hp -= damage
            player1_damage = damage
            player2_move = move
            if self.player1_hp < 0:
                self.player1_hp = 0
        self.get_game_data(player1_damage, player2_damage, player1_move, player2_move)
        self.battle_gui.update_hp(self.player1_hp, self.player2_hp)
        self.battle_gui.update_progressbar(self.player1_hp, self.player2_hp)
        self.battle_gui.show_attack_info(self.current_attacker, damage)
        self.battle_gui.check_winner(self.player1_hp, self.player2_hp, self.player1, self.player2)
        
        self.switch_turn()

    def calculate_damage(self, attacker, defender, move):
        pokemon_attack = attacker.attack
        if move == "Physical":
            damage = random.randint(int(pokemon_attack * 0.75), pokemon_attack)
        elif move == "Elemental":
            damage = random.randint(int(pokemon_attack * 0.5), pokemon_attack)
            if attacker.element == "Water" and defender.element == "Fire":
                if random.random() < 0.8:
                    damage *= 2
            elif attacker.element == "Fire" and defender.element == "Grass":
                if random.random() < 0.8:
                    damage *= 2
            elif attacker.element == "Grass" and defender.element == "Water":
                if random.random() < 0.8:
                    damage *= 2
            elif attacker.element == "Bug" and defender.element == "Normal":
                if random.random() < 0.8:
                    damage *= 2
            elif attacker.element == "Normal" and defender.element == "Bug":
                if random.random() < 0.8:
                    damage *= 2
        return damage
    
    def evolve_pokemon(self, pokemon):
        current_level = self.get_current_level(pokemon)
        evolved_data = self.loader.organized_data.get(pokemon.name, {}).get(current_level + 1)
        if evolved_data:
            pokemon.name, pokemon.element, pokemon.hp, pokemon.attack = evolved_data
            pokemon.hp = int(0.7 * pokemon.hp)
            messagebox.showinfo("Evolution!", f"{pokemon.name} has evolved to {current_level + 1}!")

    def get_current_level(self, pokemon):
        if pokemon == self.player1:
            return self.current_level_player1
        elif pokemon == self.player2:
            return self.current_level_player2

    def get_game_data(self, player1_damage, player2_damage, player1_move, player2_move):
        critical_1 = 1 if self.is_critical(player1_damage) else 0
        critical_2 = 1 if self.is_critical(player2_damage) else 0
        elemental_1 = 1 if self.is_elemental(player1_move) else 0
        elemental_2 = 1 if self.is_elemental(player2_move) else 0
        
        attack_data = {
            "Pokemon 1": self.player1.name, 
            "Pokemon 2": self.player2.name,
            "Health 1": self.player1_hp,
            "Health 2": self.player2_hp,
            "Damage 1": player1_damage,
            "Damage 2": player2_damage,
            "Critical 1": critical_1,
            "Critical 2": critical_2,
            "Elemental 1": elemental_1,
            "Elemental 2": elemental_2
        }
        self.loader.battle_data.append(attack_data)
        #print(self.loader.battle_data)
        
    def save_battle_data_to_excel(self):
        file_path = "battle_data.xlsx"
        try:
            exicting_data = pd.read_excel(file_path)
            combined_data = pd.concat([exicting_data, pd.DataFrame(self.loader.battle_data)], ignore_index=True)
            combined_data.to_excel(file_path, index=False)
        except FileNotFoundError:
            df = pd.DataFrame(self.loader.battle_data)
            df.to_excel(file_path, index=False)
    
        
    def is_critical(self, damage):
        return damage > 50
    
    def is_elemental(self, move):
        return move == "Elemental"
    
    
class StatisticsAnylizer:
    def __init__(self, battle_data):
        self.battle_data = battle_data
        

    def extract_health_data(self):
        player1_health = []
        player2_health = []
        turns = []
        for i, data in enumerate(self.battle_data):
            player1_health.append(data["Health 1"])
            player2_health.append(data["Health 2"])
            turns.append(i + 1)
        return player1_health, player2_health, turns
    
    def extract_damage_data(self):
        player1_damage = []
        player2_damage = []
        turns = []
        for i, data in enumerate(self.battle_data):
            player1_damage.append(data["Damage 1"])
            player2_damage.append(data["Damage 2"])
            turns.append(i + 1)
        return player1_damage, player2_damage, turns

    def extract_critical_count(self):
        critical_count = {"Player 1": 0, "Player 2": 0}
        for data in self.battle_data:
            critical_count["Player 1"] += data["Critical 1"]
            critical_count["Player 2"] += data["Critical 2"]
        return critical_count

    def plot_data(self):
        fig, (ax1, ax2, ax3) = plt.subplots(3, 1)

        player1_health, player2_health, turns = self.extract_health_data()
        ax1.plot(turns, player1_health, label='Player 1 Health', color='blue')
        ax1.plot(turns, player2_health, label='Player 2 Health', color='red')
        ax1.set_xlabel('Turns')
        ax1.set_ylabel('Health Level')
        ax1.set_title("Health Analysis")
        ax1.legend()
        ax1.grid(True)

        player1_damage, player2_damage, turns = self.extract_damage_data()
        ax2.plot(turns, player1_damage, label='Player 1 Damage', color='green')
        ax2.plot(turns, player2_damage, label='Player 2 Damage', color='orange')
        ax2.set_xlabel('Turns')
        ax2.set_ylabel('Damage')
        ax2.set_title('Damage Analysis')
        ax2.legend()
        ax2.grid(True)
        
        critical_count = self.extract_critical_count()
        players = list(critical_count.keys())
        counts = list(critical_count.values())
        ax3.bar(players, counts, color=['blue', 'red'])
        ax3.set_xlabel('Player')
        ax3.set_ylabel('Critical Attack Count')
        ax3.set_title('Critical Attack Count Analysis')
        ax3.grid(axis='y')

        plt.tight_layout()
        plt.show()


    
def main():
    root = Tk()
    app = PokemonGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

"""
How organized_data looks like:
{
    'Bulbasaur': {1: ['Bulbasaur', 'Grass', 225, 49], 2: ['Ivysaur', 'Grass', 300, 62], 3: ['Venusaur', 'Grass', 400, 82]}, 
    'Charmander': {1: ['Charmander', 'Fire', 195, 52], 2: ['Charmeleon', 'Fire', 290, 64], 3: ['Charizard', 'Fire', 390, 84]}, 
    'Squirtle': {1: ['Squirtle', 'Water', 220, 48], 2: ['Wartortle', 'Water', 295, 63], 3: ['Blastoise', 'Water', 395, 83]}, 
    'Caterpie': {1: ['Caterpie', 'Bug', 225, 30], 2: ['Metapod', 'Bug', 250, 20], 3: ['Butterfree', 'Bug', 300, 45]}, 
    'Weedle': {1: ['Weedle', 'Bug', 200, 35], 2: ['Kakuna', 'Bug', 225, 25], 3: ['Beedrill', 'Bug', 325, 90]}, 
    'Pidgey': {1: ['Pidgey', 'Normal', 200, 45], 2: ['Pidgeotto', 'Normal', 315, 60], 3: ['Pidgeot', 'Normal', 415, 80]}
    }
"""