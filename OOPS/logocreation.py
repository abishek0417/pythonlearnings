import pyfiglet
fonts=pyfiglet.FigletFont.getFonts()
def print_ascii__arts(text,font,width,align):
    print(font)
    figlet=pyfiglet.Figlet(font=font,width=width,justify=align)
    ascii__art=figlet.renderText(text)
    print(ascii__art)

a=input("enter the string to print : ")
print_ascii__arts(a,'slant',80,'center')