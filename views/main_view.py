import tkinter as tk
from tkinter import ttk
from views.style import Style
from models.units import UNIT_CATEGORIES

class MainView:
    def __init__(self, root, converter, currency_manager):
        self.root = root
        self.converter = converter
        self.currency_manager = currency_manager
        self.style = Style()
        
        self.setup_ui()
        self.setup_bindings()
    
    def setup_ui(self):
        # Main container
        self.main_frame = ttk.Frame(self.root, style='Main.TFrame')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        self.header_frame = ttk.Frame(self.main_frame, style='Header.TFrame')
        self.header_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(
            self.header_frame, 
            text="Advanced Universal Converter", 
            style='Header.TLabel'
        ).pack(side=tk.LEFT)
        
        # Conversion area
        self.create_conversion_controls()
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(
            self.main_frame,
            textvariable=self.status_var,
            style='Status.TLabel'
        ).pack(fill=tk.X, pady=(10, 0))
    
    def create_conversion_controls(self):
        control_frame = ttk.Frame(self.main_frame, style='Main.TFrame')
        control_frame.pack(fill=tk.BOTH, expand=True)
        
        # Category selection
        self.create_dropdown(
            control_frame, "Category:", "category", 
            list(UNIT_CATEGORIES.keys()), 0
        )
        
        # Subcategory selection
        self.create_dropdown(
            control_frame, "Subcategory:", "subcategory", 
            [], 1
        )
        
        # From unit
        self.create_dropdown(
            control_frame, "From:", "from_unit", 
            [], 2
        )
        
        # To unit
        self.create_dropdown(
            control_frame, "To:", "to_unit", 
            [], 3
        )
        
        # Value entry
        ttk.Label(
            control_frame, 
            text="Value:", 
            style='Input.TLabel'
        ).grid(row=4, column=0, sticky=tk.W, pady=(10, 5))
        
        self.value_var = tk.StringVar()
        self.value_entry = ttk.Entry(
            control_frame, 
            textvariable=self.value_var,
            style='Input.TEntry'
        )
        self.value_entry.grid(
            row=4, column=1, sticky=tk.EW, pady=(10, 5)
        )
        
        # Result display
        ttk.Label(
            control_frame, 
            text="Result:", 
            style='Input.TLabel'
        ).grid(row=5, column=0, sticky=tk.W, pady=(5, 10))
        
        self.result_var = tk.StringVar()
        self.result_entry = ttk.Entry(
            control_frame, 
            textvariable=self.result_var,
            state="readonly",
            style='Result.TEntry'
        )
        self.result_entry.grid(
            row=5, column=1, sticky=tk.EW, pady=(5, 10))
            
        
        # Buttons
        button_frame = ttk.Frame(control_frame, style='Main.TFrame')
        button_frame.grid(row=6, column=0, columnspan=2, pady=(10, 0))
        
        ttk.Button(
            button_frame, 
            text="Convert", 
            command=self.on_convert,
            style='Primary.TButton'
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame, 
            text="Swap Units", 
            command=self.on_swap,
            style='Secondary.TButton'
        ).pack(side=tk.LEFT, padx=5)
        
        # Configure grid weights
        control_frame.columnconfigure(1, weight=1)
    
    def create_dropdown(self, parent, label_text, var_name, values, row):
        # Create label
        ttk.Label(
            parent, 
            text=label_text, 
            style='Input.TLabel'
        ).grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        
        # Create combobox
        var = tk.StringVar()
        setattr(self, f"{var_name}_var", var)
        
        combobox = ttk.Combobox(
            parent,
            textvariable=var,
            values=values,
            state="readonly",
            style='Dropdown.TCombobox'
        )
        combobox.grid(row=row, column=1, sticky=tk.EW, pady=(0, 5))
        setattr(self, f"{var_name}_combobox", combobox)
        
        # set defalt if values exists
        if values:
            combobox.current(0)
    
    def setup_bindings(self):
        self.category_combobox.bind("<<ComboboxSelected>>", self.on_category_change)
        self.subcategory_combobox.bind("<<ComboboxSelected>>", self.on_subcategory_change)
        self.value_entry.bind("<Return>", self.on_convert)
        
        # set initial category
        self.update_subcategories()
    
    def on_category_change(self, event=None):
        self.update_subcategories()
    
    def update_subcategories(self):
        category = self.category_var.get()
        subcategories = list(UNIT_CATEGORIES[category].keys())
        self.subcategory_combobox['values'] = subcategories
        self.subcategory_combobox.current(0)
        self.on_subcategory_change()
    
    def on_subcategory_change(self, event=None):
        category = self.category_var.get()
        subcategory = self.subcategory_var.get()
        units = UNIT_CATEGORIES[category][subcategory]
        
        self.from_unit_combobox['values'] = units
        self.to_unit_combobox['values'] = units
        
        if units:
            self.from_unit_combobox.current(0)
            self.to_unit_combobox.current(min(1, len(units)-1))
    
    def on_convert(self, event=None):
        try:
            value = float(self.value_var.get())
            from_unit = self.from_unit_var.get()
            to_unit = self.to_unit_var.get()
            category = self.category_var.get()
            subcategory = self.subcategory_var.get()
            
            result = self.converter.convert(
                value, from_unit, to_unit, 
                category, subcategory
            )
            
            self.result_var.set(f"{result:.6g}")
            self.status_var.set("Conversion successful")
            
        except ValueError:
            self.status_var.set("Error: Please enter a valid number")
        except Exception as e:
            self.status_var.set(f"Error: {str(e)}")
    
    def on_swap(self):
        from_unit = self.from_unit_var.get()
        to_unit = self.to_unit_var.get()
        
        if from_unit and to_unit:
            self.from_unit_var.set(to_unit)
            self.to_unit_var.set(from_unit)
            self.on_convert()