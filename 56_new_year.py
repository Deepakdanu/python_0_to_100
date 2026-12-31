import random
from pyfiglet import Figlet
from termcolor import colored

fonts = [
    'slant',
    'banner3-D',
    'big',
    'block',
    'bubble',
    'digital',
    'doom',
    'isometric1',
    'mini',
    'small',
    'starwars',
]

colors = ['red', 'green', 'yellow', 'blue', 'magenta', 'cyan']

f = Figlet(font=random.choice(fonts))
print(colored(f.renderText('Happy New Year 2027'), random.choice(colors)))
