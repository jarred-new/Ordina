# Ordina.py
# Made by: JarredIzKool

from pathlib import Path

import ordina_categorizer
import ordina_gui


def sort_images(settings):
    categorizer = ordina_categorizer.OrdinaCategorizer(
        settings["input_folder"],
        settings["output_folder"],
        settings["categories"],
    )
    return categorizer.categorize_images()


def export_labels(settings):
    categorizer = ordina_categorizer.OrdinaCategorizer(
        settings["input_folder"],
        settings["output_folder"],
        settings["categories"],
    )
    results = categorizer.analyze_images()
    _write_label_document(
        Path(settings["output_path"]),
        settings["format"],
        results,
    )
    return results


def _write_label_document(output_path, output_format, results):
    headers = ("Image filename", "Category", "Detected object", "Confidence")
    rows = [
        (filename, category, label, f"{confidence:.2%}")
        for filename, category, label, confidence in results
    ]

    if output_format == "txt":
        with output_path.open("w", encoding="utf-8") as document:
            document.write("Image Categorization Labels\n\n")
            for row in rows:
                document.write(
                    f"Image: {row[0]}\n"
                    f"Category: {row[1]}\n"
                    f"Detected object: {row[2]}\n"
                    f"Confidence: {row[3]}\n\n"
                )
        return

    if output_format == "docx":
        from docx import Document

        document = Document()
        document.add_heading("Image Categorization Labels", 0)
        table = document.add_table(rows=1, cols=len(headers))
        table.style = "Table Grid"
        for cell, header in zip(table.rows[0].cells, headers):
            cell.text = header
        for row in rows:
            for cell, value in zip(table.add_row().cells, row):
                cell.text = value
        document.save(output_path)
        return

    if output_format == "pdf":
        from html import escape

        from reportlab.lib import colors
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.platypus import (
            Paragraph,
            SimpleDocTemplate,
            Spacer,
            Table,
            TableStyle,
        )

        styles = getSampleStyleSheet()
        table_data = [
            [
                Paragraph(f"<b>{escape(header)}</b>", styles["BodyText"])
                for header in headers
            ]
        ]
        table_data.extend(
            [
                [
                    Paragraph(escape(value), styles["BodyText"])
                    for value in row
                ]
                for row in rows
            ]
        )
        table = Table(
            table_data,
            colWidths=(140, 80, 170, 70),
            repeatRows=1,
        )
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f1")),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        SimpleDocTemplate(
            str(output_path),
            pagesize=letter,
            title="Image Categorization Labels",
        ).build(
            [
                Paragraph("Image Categorization Labels", styles["Title"]),
                Spacer(1, 12),
                table,
            ]
        )
        return

    raise ValueError(f"Unsupported label document format: {output_format}")


if __name__ == "__main__":
    gui = ordina_gui.OrdinaGUI()
    
    def open_categorize1():
        ordina_gui.CategorizeOne(
            gui,
            on_sort=sort_images,
            input_folder=ordina_categorizer.INPUT_FOLDER,
            output_folder=ordina_categorizer.OUTPUT_FOLDER,
            categories=ordina_categorizer.CATEGORIES,
        )
    
    gui.categorize_button1.config(command=open_categorize1)

    def open_categorize2():
        ordina_gui.CategorizeTwo(
            gui,
            on_export=export_labels,
            input_folder=ordina_categorizer.INPUT_FOLDER,
            output_folder=ordina_categorizer.OUTPUT_FOLDER,
            categories=ordina_categorizer.CATEGORIES,
        )

    gui.categorize_button2.config(command=open_categorize2)
    
    gui.mainloop()
    