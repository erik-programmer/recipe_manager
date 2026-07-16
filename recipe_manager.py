import tkinter as tk
import random
import json
from enum import Enum
from tkinter import ttk
from datetime import datetime


class AddRecipeForm:
    def __init__(self, root, callback) -> None:
        self.frame = tk.Frame(root)
        self.title_label = tk.Label(self.frame, text="Title")
        self.title_textbox = tk.Entry(
            self.frame,
        )
        self.step_labels = [tk.Label(self.frame, text="1. Step")]
        self.step_textboxes = [
            tk.Entry(
                self.frame,
            )
        ]
        self.add_step_button = tk.Button(
            self.frame, text="Add step", command=self.add_step
        )
        self.save_button = tk.Button(self.frame, text="Save", command=self.save)
        self.frame.pack()
        self.title_label.grid(row=1, column=1)
        self.title_textbox.grid(row=1, column=2)
        for i, se in enumerate(self.step_textboxes):
            se.grid(column=2, row=i + 2)
            self.step_labels[i].grid(column=1, row=i + 2)
        self.add_step_button.grid(column=1, row=len(self.step_textboxes) + 2)
        self.save_button.grid(column=2, row=len(self.step_textboxes) + 2)
        self.callback = callback

    def save(self):
        r = {
            "title": self.title_textbox.get(),
            "steps": list(st.get() for st in self.step_textboxes),
        }
        self.frame.destroy()
        self.callback(r)

    def add_step(self):
        self.step_textboxes.append(
            tk.Entry(
                self.frame,
            )
        )
        self.step_labels.append(
            tk.Label(self.frame, text=f"{len(self.step_labels)+1}. Step")
        )
        self.add_step_button.grid_forget()
        self.save_button.grid_forget()
        self.step_textboxes[-1].grid(column=2, row=len(self.step_textboxes) + 1)
        self.step_labels[-1].grid(column=1, row=len(self.step_labels) + 1)
        self.add_step_button.grid(column=1, row=len(self.step_textboxes) + 2)
        self.save_button.grid(column=2, row=len(self.step_textboxes) + 2)


class ShowRecipeForm:
    def __init__(self, recipe, root, callback):
        self.frame = tk.Frame(root)
        self.close_button = tk.Button(self.frame, text="Close", command=self.close)
        self.callback = callback
        tk.Label(self.frame, text=recipe["title"]).pack()
        for s in recipe["steps"]:
            tk.Label(self.frame, text=s).pack()
        self.frame.pack()
        self.close_button.pack()

    def close(self):
        self.frame.destroy()
        self.callback()


class RecipeListForm:
    def __init__(self, root, callback, recipes, show_callback) -> None:
        self.frame = tk.Frame(root)
        self.items = list(r["title"] for r in recipes)
        self.recipes = recipes
        self.listbox = tk.Listbox(self.frame, selectmode=tk.SINGLE, height=5)
        self.show_callback = show_callback
        for item in self.items:
            self.listbox.insert(tk.END, item)

        self.show_button = tk.Button(self.frame, text="Show", command=self.show_recipe)
        self.add_button = tk.Button(self.frame, text="Add", command=self.add_recipe)
        self.callback = callback
        self.listbox.grid(column=1, row=1, columnspan=2)
        self.add_button.grid(column=1, row=2, pady=5)
        self.show_button.grid(column=2, row=2, pady=5)
        self.frame.pack()

    def add_recipe(self):
        self.frame.destroy()
        self.callback()

    def show_recipe(self):
        selected = self.listbox.curselection()
        if selected:
            self.frame.destroy()
            self.show_callback(self.recipes[selected[0]])


root = tk.Tk()
recipes = json.load(open("recipes.json"))


def show_recipe_list():
    recipelistform = RecipeListForm(
        root, show_add_recipe_form, recipes, show_selected_recipe
    )


def show_selected_recipe(r):
    showrecipeform = ShowRecipeForm(r, root, show_recipe_list)


def save_recipe(r):
    recipes.append(r)
    json.dump(recipes, open("recipes.json", "w"))
    recipelistform = RecipeListForm(
        root, show_add_recipe_form, recipes, show_selected_recipe
    )


def show_add_recipe_form():
    addrecipeform = AddRecipeForm(root, save_recipe)


root.geometry("500x500")
recipelistform = RecipeListForm(
    root, show_add_recipe_form, recipes, show_selected_recipe
)


root.mainloop()
