from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt
from docx.oxml.shared import OxmlElement, qn


def set_document_margins(document, top=0.5, right=0.5, bottom=0.5, left=0.5):
    section = document.sections[0]
    section.top_margin = Inches(top)
    section.right_margin = Inches(right)
    section.bottom_margin = Inches(bottom)
    section.left_margin = Inches(left)


def set_cell_margins(cell, top=120, start=120, bottom=120, end=120):
    # values are in twentieths of a point (twips)
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for tag, val in (('w:top', top), ('w:start', start), ('w:bottom', bottom), ('w:end', end)):
        node = OxmlElement(tag)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def add_heading(cell, text):
    p = cell.paragraphs[0] if cell.paragraphs else cell.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.underline = True
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT


def add_paragraph(cell, text, bullet=False):
    p = cell.add_paragraph(text)
    if bullet:
        p.style = 'List Bullet'
    return p


def add_math(cell, text):
    # just a helper for clarity; same as add_paragraph
    return add_paragraph(cell, text)


def build_document():
    document = Document()

    # Base font
    style = document.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(11)

    set_document_margins(document, 0.5, 0.5, 0.5, 0.5)

    # Top info table
    info_table = document.add_table(rows=1, cols=3)
    info_table.autofit = True
    cells = info_table.rows[0].cells
    cells[0].text = 'Name: ________________________________'
    cells[1].text = 'Class: ____________'
    cells[2].text = 'Enrollment No: ______________________'

    for c in cells:
        for p in c.paragraphs:
            p.runs[0].font.size = Pt(11)

    document.add_paragraph('')

    # Title
    title = document.add_paragraph()
    title_run = title.add_run('Probability')
    title_run.bold = True
    title_run.font.size = Pt(20)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    document.add_paragraph('')

    # Grid of content (3 x 3)
    table = document.add_table(rows=3, cols=3)
    table.autofit = True

    # Ensure comfortable inner padding
    for r in table.rows:
        for c in r.cells:
            set_cell_margins(c, 120, 160, 120, 160)

    # Row 1
    c = table.cell(0, 0)
    add_heading(c, 'Definition')
    add_paragraph(c, 'A measure of uncertainty of events in a random experiment.', bullet=True)

    c = table.cell(0, 1)
    add_heading(c, 'Multiplication theorem')
    add_paragraph(c, 'If E and F are independent, then P(E ∩ F) = P(E) P(F).', bullet=True)
    add_math(c, 'P(E | F) = P(E),  provided P(F) ≠ 0.')
    add_math(c, 'P(F | E) = P(F),  provided P(E) ≠ 0.')

    c = table.cell(0, 2)
    add_heading(c, 'Total probability')
    add_math(c, 'P(A) = Σ P(Eᵢ) P(A | Eᵢ)')
    add_paragraph(c, 'where E₁, E₂, …, Eₙ are mutually exclusive and exhaustive events.', bullet=True)

    # Row 2
    c = table.cell(1, 0)
    add_heading(c, 'Conditional probability')
    add_paragraph(c, 'The probability of event E given F has occurred is denoted P(E | F).', bullet=True)
    add_math(c, 'P(E | F) = P(E ∩ F) / P(F),  P(F) ≠ 0')

    c = table.cell(1, 1)
    add_heading(c, 'Properties')
    add_math(c, 'P(S | F) = 1')
    add_math(c, 'P(A ∪ B | F) = P(A | F) + P(B | F) - P(A ∩ B | F)')
    add_math(c, "P(A' | B) = 1 - P(A | B)")

    c = table.cell(1, 2)
    add_heading(c, 'Bayes theorem')
    add_paragraph(c, 'If E₁, E₂, …, Eₙ partition the sample space (pairwise disjoint and their union is S) and P(A) > 0, then', bullet=True)
    add_math(c, 'P(Eᵢ | A) = [ P(Eᵢ) P(A | Eᵢ) ] / Σⱼ P(Eⱼ) P(A | Eⱼ)')

    # Row 3
    c = table.cell(2, 0)
    add_heading(c, 'Random variable')
    add_paragraph(c, 'Real-valued function whose domain is the sample space of a random experiment.', bullet=True)

    c = table.cell(2, 1)
    add_heading(c, 'Bernoulli trials')
    add_paragraph(c, 'Number of trials is finite.', bullet=True)
    add_paragraph(c, 'Trials are independent.', bullet=True)
    add_paragraph(c, 'Each trial has two outcomes: success or failure.', bullet=True)
    add_math(c, 'P(X = x) = nCx · pˣ · qⁿ⁻ˣ,  x = 0, 1, …, n  (q = 1 − p)')

    c = table.cell(2, 2)
    add_heading(c, 'Probability distribution')
    add_math(c, 'X: x₁, x₂, …, xₙ')
    add_math(c, 'P(X = xᵢ): p₁, p₂, …, pₙ')
    add_paragraph(c, 'where pᵢ ≥ 0 and Σ pᵢ = 1,  i = 1, 2, …, n.', bullet=True)

    # Save file
    output_path = '/workspace/Probability_Notes.docx'
    document.save(output_path)
    return output_path


if __name__ == '__main__':
    path = build_document()
    print(f'Generated: {path}')
