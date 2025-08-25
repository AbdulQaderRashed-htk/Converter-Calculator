from tkinter import ttk

class Style:
    def __init__(self):
        self.colors = {
            'primary': '#4a6fa5',
            'secondary': '#6c757d',
            'success': '#28a745',
            'danger': '#dc3545',
            'warning': '#ffc107',
            'info': '#17a2b8',
            'light': '#f8f9fa',
            'dark': '#343a40',
            'background': '#f5f7fa',
            'text': '#212529',
            'input_bg': '#ffffff',
            'disabled_bg': '#e9ecef'
        }
        
        self.configure_styles()
    
    def configure_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Main frames
        style.configure('Main.TFrame', background=self.colors['background'])
        style.configure('Header.TFrame', background=self.colors['primary'])
        
        # Labels
        style.configure(
            'Header.TLabel',
            background=self.colors['primary'],
            foreground='white',
            font=('Helvetica', 14, 'bold'),
            padding=10
        )
        
        style.configure(
            'Input.TLabel',
            background=self.colors['background'],
            foreground=self.colors['text'],
            font=('Helvetica', 10, 'bold'),
            padding=(0, 5)
        )
        
        style.configure(
            'Status.TLabel',
            background=self.colors['dark'],
            foreground='white',
            font=('Helvetica', 9),
            padding=5,
            relief='sunken'
        )
        
        # Buttons
        style.configure(
            'Primary.TButton',
            background=self.colors['primary'],
            foreground='white',
            font=('Helvetica', 10),
            padding=8,
            borderwidth=0
        )
        
        style.map(
            'Primary.TButton',
            background=[
                ('active', self.colors['info']),
                ('disabled', self.colors['secondary'])
            ]
        )
        
        style.configure(
            'Secondary.TButton',
            background=self.colors['secondary'],
            foreground='white',
            font=('Helvetica', 10),
            padding=8,
            borderwidth=0
        )
        
        style.map(
            'Secondary.TButton',
            background=[
                ('active', self.colors['dark']),
                ('disabled', self.colors['light'])
            ]
        )
        
        # Entries
        style.configure(
            'Input.TEntry',
            fieldbackground=self.colors['input_bg'],
            foreground=self.colors['text'],
            font=('Helvetica', 10),
            padding=8,
            bordercolor=self.colors['secondary'],
            lightcolor=self.colors['secondary'],
            darkcolor=self.colors['secondary']
        )
        
        style.configure(
            'Result.TEntry',
            fieldbackground=self.colors['disabled_bg'],
            foreground=self.colors['dark'],
            font=('Helvetica', 10, 'bold'),
            padding=8
        )
        
        # Comboboxes
        style.configure(
            'Dropdown.TCombobox',
            fieldbackground=self.colors['input_bg'],
            foreground=self.colors['text'],
            font=('Helvetica', 10),
            padding=8
        )
        
        style.map(
            'Dropdown.TCombobox',
            fieldbackground=[
                ('readonly', self.colors['input_bg'])
            ],
            selectbackground=[
                ('readonly', self.colors['primary'])
            ],
            selectforeground=[
                ('readonly', 'white')
            ]
        )