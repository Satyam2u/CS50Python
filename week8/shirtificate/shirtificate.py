from fpdf import FPDF




def main():
    name = input("Name: ")

    pdf = FPDF("P", "mm", "A4")

    pdf.add_page()
    pdf.set_auto_page_break(False)

    pdf.set_font("Helvetica", size=48)
    pdf.cell(0,57,"CS50 Shirtificate", align="C")

    pdf.image("shirtificate.png", 10, 70, 190)

    pdf.set_font("Helvetica", size=24)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(131.25)
    pdf.cell(0, 10, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
