import fitz

def preprocess(uploaded_file):

    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")

    text = ""

    for page in doc:
        text += page.get_text()

    doc.close()

    return text