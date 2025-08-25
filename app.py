import views 
from views.main_view import MainView
from models.converter import UnitConverter
from models.currency import CurrencyManager

class ConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SUPER CONVERTER")
        
        # Initialize components
        self.currency_manager = CurrencyManager()
        self.converter = UnitConverter(self.currency_manager)
        self.view = MainView(root, self.converter, self.currency_manager)
        
        # Configure window
        self.root.geometry("900x650")
        self.root.minsize(800, 600)
        self.root.configure(bg=self.view.style.colors['background'])