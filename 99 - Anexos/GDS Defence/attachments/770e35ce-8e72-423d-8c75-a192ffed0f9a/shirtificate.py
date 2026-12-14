from fpdf import FPDF

class CS50Shirtificate(FPDF):
    def header(self):
        # Add a header to every page
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, "CS50 Shirtificate", 0, 1, 'C')

    def create_shirtificate(self, name):
        # Set page settings
        self.add_page("P", "A4")
        self.set_auto_page_break(auto=True, margin=15)
        self.set_font("Arial", size=12)

        # Add shirt image
        self.image("shirtificate.png", x=50, y=50, w=110)

        # Add user's name on top of the shirt in white text
        self.set_text_color(255, 255, 255)
        self.set_font("Arial", size=20)
        self.cell(0, 10, name, 0, 1, 'C')

        # Reset text color
        self.set_text_color(0, 0, 0)

    def save_pdf(self, filename):
        # Save the PDF to the specified filename
        self.output(filename)

def main():
    # Get user's name
    user_name = input("Enter your name: ")

    # Create CS50Shirtificate instance
    pdf = CS50Shirtificate()

    # Create the shirtificate with the user's name
    pdf.create_shirtificate(user_name)

    # Save the PDF to shirtificate.pdf
    pdf.save_pdf("shirtificate.pdf")

if __name__ == "__main__":
    main()
