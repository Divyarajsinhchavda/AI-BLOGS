from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


def set_paragraph_text(paragraph, text: str, bold: bool = False, underline: bool = False,
                       italic: bool = False, size_pt: int | None = None, align: str | None = None):
    run = paragraph.add_run(text)
    run.bold = bold
    run.underline = underline
    run.italic = italic
    if size_pt is not None:
        run.font.size = Pt(size_pt)
    if align == "center":
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    else:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT


def add_box(cell, title: str, bullet_lines: list[str]):
    # Title
    title_p = cell.paragraphs[0] if cell.paragraphs else cell.add_paragraph()
    set_paragraph_text(title_p, f"{title}", bold=True, underline=True)

    # Body bullets
    for line in bullet_lines:
        p = cell.add_paragraph(style="List Bullet")
        set_paragraph_text(p, line)


def main():
    document = Document()

    # Page setup
    section = document.sections[0]
    section.top_margin = Inches(0.4)
    section.bottom_margin = Inches(0.4)
    section.left_margin = Inches(0.5)
    section.right_margin = Inches(0.5)

    # Header: Name / Class / Enrollment
    header_table = document.add_table(rows=1, cols=3)
    header_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    header_table.style = "Table Grid"

    header_cells = header_table.rows[0].cells
    header_cells[0].paragraphs[0].add_run("Name: ").bold = True
    header_cells[0].paragraphs[0].add_run("Vashela Jayesh N.")

    header_cells[1].paragraphs[0].add_run("Class: ").bold = True
    header_cells[1].paragraphs[0].add_run("A - CE")

    header_cells[2].paragraphs[0].add_run("Enrollment No: ").bold = True
    header_cells[2].paragraphs[0].add_run("20230905040518")

    document.add_paragraph("")  # spacer

    # Main grid: 4 rows x 3 cols
    grid = document.add_table(rows=4, cols=3)
    grid.alignment = WD_TABLE_ALIGNMENT.CENTER
    grid.style = "Table Grid"

    # Merge center top two cells to create a big center box for "Probability"
    center_cell = grid.cell(0, 1).merge(grid.cell(1, 1))

    # Fill boxes
    add_box(
        grid.cell(0, 0),
        title="Definition",
        bullet_lines=[
            "A measure of uncertainty of events in a random experiment.",
        ],
    )

    # Center cell: small 'theorems' label and large 'Probability'
    p1 = center_cell.paragraphs[0] if center_cell.paragraphs else center_cell.add_paragraph()
    set_paragraph_text(p1, "theorems", italic=True, size_pt=10, align="center")
    p2 = center_cell.add_paragraph()
    set_paragraph_text(p2, "Probability", bold=True, size_pt=26, align="center")

    add_box(
        grid.cell(0, 2),
        title="Multiplication theorem",
        bullet_lines=[
            "P(E ∩ F) = P(E)·P(F|E) = P(F)·P(E|F)",
            "If E and F are independent: P(E ∩ F) = P(E)·P(F)",
            "If independent: P(E|F) = P(E) (P(F) ≠ 0)",
            "If independent: P(F|E) = P(F) (P(E) ≠ 0)",
        ],
    )

    add_box(
        grid.cell(1, 0),
        title="Conditional probability",
        bullet_lines=[
            "The probability of event E given F is denoted P(E|F).",
            "P(E|F) = P(E ∩ F) / P(F),  P(F) ≠ 0",
            "P(F|E) = P(E ∩ F) / P(E),  P(E) ≠ 0",
        ],
    )

    add_box(
        grid.cell(1, 2),
        title="Total probability",
        bullet_lines=[
            "If E₁,…,Eₙ are mutually exclusive and exhaustive:",
            "P(A) = Σᵢ P(Eᵢ)·P(A|Eᵢ)",
        ],
    )

    add_box(
        grid.cell(2, 0),
        title="Properties (conditional)",
        bullet_lines=[
            "P(S|F) = 1 (S is the sample space)",
            "P(A ∪ B | F) = P(A|F) + P(B|F) − P(A ∩ B|F)",
            "P(A′|B) = 1 − P(A|B)",
        ],
    )

    add_box(
        grid.cell(2, 2),
        title="Bayes' theorem",
        bullet_lines=[
            "If E₁,…,Eₙ partition S and P(A) > 0:",
            "P(Eᵢ|A) = P(Eᵢ)·P(A|Eᵢ) / Σⱼ P(Eⱼ)·P(A|Eⱼ)",
        ],
    )

    add_box(
        grid.cell(3, 0),
        title="Random variable",
        bullet_lines=[
            "A real-valued function on the sample space of a random experiment.",
        ],
    )

    add_box(
        grid.cell(3, 1),
        title="Probability distribution",
        bullet_lines=[
            "Values: x₁, x₂, …, xₙ;  P(X = xᵢ) = pᵢ",
            "pᵢ ≥ 0,  Σᵢ pᵢ = 1",
        ],
    )

    add_box(
        grid.cell(3, 2),
        title="Bernoulli trials (Binomial)",
        bullet_lines=[
            "Finite number of independent trials",
            "Each trial has two outcomes: success or failure",
            "Success probability p (q = 1 − p)",
            "P(X = x) = C(n, x) · pˣ · qⁿ⁻ˣ,  x = 0,1,…,n",
        ],
    )

    # Save
    output_path = "./probability-notes.docx"
    document.save(output_path)
    print(f"Created: {output_path}")


if __name__ == "__main__":
    main()
