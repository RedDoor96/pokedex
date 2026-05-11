import pandas as pd
import os
import tkinter as tk
import ttkbootstrap as ttk

root = ttk.Window(themename='darkly')
root.title('pokedex')
root.geometry('800x800')

base_dir = os.path.dirname(os.path.abspath(__file__))
absolute_path = os.path.join(base_dir, "pokimon.csv")

df = pd.read_csv(absolute_path, index_col="Name")

currect_pokemon = tk.StringVar()
pokemon_display = tk.StringVar()

def find_pokemon():
    try:
        pokemon_display.set(df.loc[currect_pokemon.get().strip().title()].to_string())
    except:
        pokemon_display.set('not one of the original 150 pokemon')



select_frame = ttk.Frame(root)
pokemon_input = ttk.Entry(select_frame, textvariable=currect_pokemon)
pokemon_select = ttk.Button(select_frame, text='get data', command=find_pokemon)
data_display = ttk.Label(root, textvariable=pokemon_display, font='cmr10 30 bold')

select_frame.pack()
pokemon_input.pack(side='left')
pokemon_select.pack(side='right', padx=10)
data_display.pack(pady=10)

tk.mainloop()



