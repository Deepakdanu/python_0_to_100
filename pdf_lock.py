from pypdf import PdfReader, PdfWriter

reader = PdfReader("DD.pdf")
writer = PdfWriter()

writer.append(reader)
writer.encrypt("1234")

with open("proted.pdf","wb") as file:
    writer.write(file)

