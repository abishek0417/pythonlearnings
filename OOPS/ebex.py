import pyfiglet
def save_ascii_art(text, filename, font):
    # Create a Figlet object with a specific font
    figlet = pyfiglet.Figlet(font=font)

    # Render the text as ASCII art
    ascii_art = figlet.renderText(text)

    # Save the ASCII art to a text file
    with open(filename, 'w') as f:
        f.write(ascii_art)

# Example usage
save_ascii_art("TNEB", "tneb_logo.txt", font="slant")

class Header:
    def __init__(self):
        # Read the ASCII art from the text file and print it
        with open("tneb_logo.txt", 'r') as f:
            ascii_art = f.read()
            print(ascii_art)

        print("""
--------------------------------------
Welcome to TamilNadu Electricity Board
It is maintained by TamilNadu Government.
Bill calculations are provided in the table below:
https://www.biob.in/2023/04/tneb.html#google_vignette
--------------------------------------
        """)

class Footer:
    def __init__(self):
        print("""
--------------------------------------
Thank you 😊😊😊😊
Please pay the bill on time, otherwise the connection will be disconnected.
It is maintained by TamilNadu Government.
Bill calculations are provided in the table below:
https://www.biob.in/2023/04/tneb.html#google_vignette
--------------------------------------
        """)

class BillGeneration:
    def __init__(self, no_of_units):
        self.no_of_units = no_of_units

    def calculate_bill(self):
        if self.no_of_units <= 100:
            bill_amount = 0
        elif self.no_of_units <= 200:
            bill_amount = (self.no_of_units - 100) * 2.35
        elif self.no_of_units <= 400:
            bill_amount = (100 * 2.35) + (self.no_of_units - 200) * 4.70
        elif self.no_of_units <= 500:
            bill_amount = (100 * 2.35) + (200 * 4.70) + (self.no_of_units - 400) * 6.30
        elif self.no_of_units <= 600:
            bill_amount = (300 * 4.70) + (100 * 6.30) + (self.no_of_units - 500) * 8.40
        elif self.no_of_units <= 800:
            bill_amount = (300 * 4.70) + (100 * 6.30) + (100 * 8.40) + (self.no_of_units - 600) * 9.45
        elif self.no_of_units <= 1000:
            bill_amount = (300 * 4.70) + (100 * 6.30) + (100 * 8.40) + (200 * 9.45) + (self.no_of_units - 800) * 10.45
        else:
            bill_amount = (300 * 4.70) + (100 * 6.30) + (100 * 8.40) + (200 * 9.45) + (200 * 10.45) + (self.no_of_units - 1000) * 11.55
        return bill_amount

# Save the ASCII art to a text file
#save_ascii_art("TNEB", "tneb_logo.txt", font="banner3-D")

# Display the header
h = Header()

# Get user input for the number of units consumed
u = int(input("Enter the Units: "))

# Calculate the total bill amount
b = BillGeneration(u)
total_amount = b.calculate_bill()

# Display the total bill amount
print(f"Total Amount: {total_amount:.2f}")

# Display the footer
f = Footer()