import pdfplumber


def extract_text_from_resume(file):
    if file.filename.lower().endswith('.txt'):
        return file.read().decode('utf-8')

    if file.filename.lower().endswith('.pdf'):
        with pdfplumber.open(file) as pdf:
            pages = [page.extract_text() for page in pdf.pages]
        return '\n'.join(page for page in pages if page)

    return 'Unsupported file format.'


def analyze_resume_with_model(text, model):
    prompt = f"""
Analyze the following resume and provide a professional career assessment in Markdown.

Include these sections:
- Summary
- Strengths
- Areas to improve
- Recommended roles and companies
- Short-, mid-, and long-term roadmap
- Recommended next steps

Resume:
{text}
"""
    result = model.invoke(prompt)
    return result.content
