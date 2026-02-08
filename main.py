# import sys
# import markdown
# import html2text
# import pdfplumber
# from PySide6.QtWidgets import QApplication, QFileDialog, QMessageBox, QWidget
# from PySide6.QtUiTools import QUiLoader
# from PySide6.QtCore import QFile, QMarginsF
# from PySide6.QtGui import QTextDocument
# from ui_converter import Ui_ConverterApp
# from PySide6.QtPrintSupport import QPrinter



# class ConverterApp:
#     def __init__(self):
#         self.window = QWidget()
#         self.ui = Ui_ConverterApp()
#         self.ui.setupUi(self.window)

#         # Connect buttons
#         self.ui.loadFileButton.clicked.connect(self.load_file)
#         self.ui.clearButton.clicked.connect(self.clear_all)

#         self.ui.mdToHtmlButton.clicked.connect(self.md_to_html)
#         self.ui.mdToPdfButton.clicked.connect(self.md_to_pdf)
#         self.ui.htmlToMdButton.clicked.connect(self.html_to_md)
#         self.ui.htmlToPdfButton.clicked.connect(self.html_to_pdf)
#         self.ui.pdfToMdButton.clicked.connect(self.pdf_to_md)
#         self.ui.pdfToHtmlButton.clicked.connect(self.pdf_to_html)

#         self.ui.statusLabel.setText("Status: Ready")
#         self.last_file_path = None
#         self.last_file_type = None  # 'md', 'html', 'pdf'


#     # File Loading
#     def load_file(self):
#         file_path, _ = QFileDialog.getOpenFileName(
#             self.window, "Open File", "", 
#             "Markdown Files (*.md *.txt);;HTML Files (*.html *.htm);;PDF Files (*.pdf)"
#         )
#         if not file_path:
#             return
#         try:
#             if file_path.endswith((".md", ".txt")):
#                 with open(file_path, "r", encoding="utf-8") as f:
#                     content = f.read()
#                 self.ui.markdownTextEdit.setPlainText(content)
#                 self.ui.htmlTextEdit.clear()
#                 self.last_file_type = 'md'

#             elif file_path.endswith((".html", ".htm")):
#                 with open(file_path, "r", encoding="utf-8") as f:
#                     content = f.read()
#                 self.ui.htmlTextEdit.setPlainText(content)
#                 self.ui.markdownTextEdit.clear()
#                 self.last_file_type = 'html'

#             elif file_path.endswith(".pdf"):
#                 text = ""
#                 with pdfplumber.open(file_path) as pdf:
#                     for page in pdf.pages:
#                         text += page.extract_text() + "\n"
#                 self.ui.markdownTextEdit.setPlainText(text)
#                 self.ui.htmlTextEdit.setPlainText(markdown.markdown(text))
#                 self.last_file_type = 'pdf'

#             self.last_file_path = file_path
#             self.ui.statusLabel.setText(f"Status: Loaded {file_path}")

#         except Exception as e:
#             QMessageBox.warning(self.window, "Error", f"Could not load file:\n{str(e)}")
#             self.ui.statusLabel.setText("Status: Error loading file")


#     # Conversions
#     def md_to_html(self):
#         md_text = self.ui.markdownTextEdit.toPlainText()
#         if not md_text.strip():
#             QMessageBox.warning(self.window, "Warning", "Markdown input is empty!")
#             return
#         html = markdown.markdown(md_text)
#         self.ui.htmlTextEdit.setPlainText(html)
#         self.ui.statusLabel.setText("Status: Markdown → HTML done")


#     def md_to_pdf(self):
#         md_text = self.ui.markdownTextEdit.toPlainText()
#         if not md_text.strip():
#             QMessageBox.warning(self.window, "Warning", "Markdown input is empty!")
#             return
#         html = markdown.markdown(md_text)
#         self.save_pdf(html, "Markdown → PDF")


#     def html_to_md(self):
#         html_text = self.ui.htmlTextEdit.toPlainText()
#         if not html_text.strip():
#             QMessageBox.warning(self.window, "Warning", "HTML input is empty!")
#             return
#         md_text = html2text.html2text(html_text)
#         self.ui.markdownTextEdit.setPlainText(md_text)
#         self.ui.statusLabel.setText("Status: HTML → Markdown done")


#     def html_to_pdf(self):
#         html_text = self.ui.htmlTextEdit.toPlainText()
#         if not html_text.strip():
#             QMessageBox.warning(self.window, "Warning", "HTML input is empty!")
#             return
#         self.save_pdf(html_text, "HTML → PDF")


#     def pdf_to_md(self):
#         if not self.last_file_path or not self.last_file_path.endswith(".pdf"):
#             QMessageBox.warning(self.window, "Warning", "Load a PDF first!")
#             return
#         text = self.extract_pdf_text(self.last_file_path)
#         self.ui.markdownTextEdit.setPlainText(text)
#         self.ui.statusLabel.setText("Status: PDF → Markdown done")


#     def pdf_to_html(self):
#         if not self.last_file_path or not self.last_file_path.endswith(".pdf"):
#             QMessageBox.warning(self.window, "Warning", "Load a PDF first!")
#             return
#         text = self.extract_pdf_text(self.last_file_path)
#         html = markdown.markdown(text)
#         self.ui.htmlTextEdit.setPlainText(html)
#         self.ui.statusLabel.setText("Status: PDF → HTML done")


#     # Helper Methods
#     def extract_pdf_text(self, file_path):
#         text = ""
#         with pdfplumber.open(file_path) as pdf:
#             for page in pdf.pages:
#                 text += page.extract_text() + "\n"
#         return text


#     def save_pdf(self, html_content, conversion_name):
#         if not html_content.strip():
#             QMessageBox.warning(self.window, "Warning", "Nothing to save!")
#             return
#         file_path, _ = QFileDialog.getSaveFileName(
#             self.window, f"Save PDF ({conversion_name})", "", "PDF Files (*.pdf)"
#         )
#         if not file_path:
#             return
#         if not file_path.endswith(".pdf"):
#             file_path += ".pdf"
#         try:
#             doc = QTextDocument()
#             doc.setHtml(html_content)

#             printer = QPrinter()
#             printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
#             printer.setOutputFileName(file_path)

#             # Set page margins in millimeters
#             margins = QMarginsF(15, 15, 15, 15)  # left, top, right, bottom
#             printer.setPageMargins(margins)

#             doc.print_(printer)  # Use print_() to export PDF
#             self.ui.statusLabel.setText(f"Status: PDF saved to {file_path}")
#             QMessageBox.information(self.window, "Success", f"PDF saved to:\n{file_path}")
#         except Exception as e:
#             QMessageBox.warning(self.window, "Error", f"Could not save PDF:\n{str(e)}")
#             self.ui.statusLabel.setText("Status: Error saving PDF")

#     def clear_all(self):
#         self.ui.markdownTextEdit.clear()
#         self.ui.htmlTextEdit.clear()
#         self.ui.statusLabel.setText("Status: Cleared all fields")
#         self.last_file_path = None
#         self.last_file_type = None


# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = ConverterApp()
#     window.window.show()
#     sys.exit(app.exec())

import sys
import markdown
import html2text
import pdfplumber
from PySide6.QtWidgets import QApplication, QFileDialog, QMessageBox, QWidget
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QMarginsF
from PySide6.QtGui import QTextDocument
from ui_converter import Ui_ConverterApp
from PySide6.QtPrintSupport import QPrinter


class ConverterApp:
    def __init__(self):
        self.window = QWidget()
        self.ui = Ui_ConverterApp()
        self.ui.setupUi(self.window)

        # Connect buttons
        self.ui.loadFileButton.clicked.connect(self.load_file)
        self.ui.clearButton.clicked.connect(self.clear_all)

        self.ui.mdToHtmlButton.clicked.connect(self.md_to_html)
        self.ui.mdToPdfButton.clicked.connect(self.md_to_pdf)
        self.ui.htmlToMdButton.clicked.connect(self.html_to_md)
        self.ui.htmlToPdfButton.clicked.connect(self.html_to_pdf)
        self.ui.pdfToMdButton.clicked.connect(self.pdf_to_md)
        self.ui.pdfToHtmlButton.clicked.connect(self.pdf_to_html)

        # NEW: Connect save buttons (you need to add these buttons in Qt Designer)
        # Name them: saveHtmlButton and savePdfButton
        self.ui.saveHtmlButton.clicked.connect(self.save_as_html)
        self.ui.savePdfButton.clicked.connect(self.save_as_pdf)

        self.ui.statusLabel.setText("Status: Ready")
        self.last_file_path = None
        self.last_file_type = None  # 'md', 'html', 'pdf'


    # File Loading - IMPROVED filter
    def load_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self.window,
            "Open File",
            "",
            "Supported Files (*.md *.txt *.html *.htm *.pdf);;All Files (*.*)"
        )
        if not file_path:
            return
        try:
            if file_path.endswith((".md", ".txt")):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                self.ui.markdownTextEdit.setPlainText(content)
                self.ui.htmlTextEdit.clear()
                self.last_file_type = 'md'

            elif file_path.endswith((".html", ".htm")):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                self.ui.htmlTextEdit.setPlainText(content)
                self.ui.markdownTextEdit.clear()
                self.last_file_type = 'html'

            elif file_path.endswith(".pdf"):
                text = ""
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        text += page.extract_text() + "\n"
                self.ui.markdownTextEdit.setPlainText(text)
                self.ui.htmlTextEdit.setPlainText(markdown.markdown(text))
                self.last_file_type = 'pdf'

            self.last_file_path = file_path
            self.ui.statusLabel.setText(f"Status: Loaded {file_path}")

        except Exception as e:
            QMessageBox.warning(self.window, "Error", f"Could not load file:\n{str(e)}")
            self.ui.statusLabel.setText("Status: Error loading file")


    # Conversions (unchanged)
    def md_to_html(self):
        md_text = self.ui.markdownTextEdit.toPlainText()
        if not md_text.strip():
            QMessageBox.warning(self.window, "Warning", "Markdown input is empty!")
            return
        html = markdown.markdown(md_text)
        self.ui.htmlTextEdit.setPlainText(html)
        self.ui.statusLabel.setText("Status: Markdown → HTML done")


    def md_to_pdf(self):
        md_text = self.ui.markdownTextEdit.toPlainText()
        if not md_text.strip():
            QMessageBox.warning(self.window, "Warning", "Markdown input is empty!")
            return
        html = markdown.markdown(md_text)
        self.save_pdf(html, "Markdown → PDF")


    def html_to_md(self):
        html_text = self.ui.htmlTextEdit.toPlainText()
        if not html_text.strip():
            QMessageBox.warning(self.window, "Warning", "HTML input is empty!")
            return
        md_text = html2text.html2text(html_text)
        self.ui.markdownTextEdit.setPlainText(md_text)
        self.ui.statusLabel.setText("Status: HTML → Markdown done")


    def html_to_pdf(self):
        html_text = self.ui.htmlTextEdit.toPlainText()
        if not html_text.strip():
            QMessageBox.warning(self.window, "Warning", "HTML input is empty!")
            return
        self.save_pdf(html_text, "HTML → PDF")


    def pdf_to_md(self):
        if not self.last_file_path or not self.last_file_path.endswith(".pdf"):
            QMessageBox.warning(self.window, "Warning", "Load a PDF first!")
            return
        text = self.extract_pdf_text(self.last_file_path)
        self.ui.markdownTextEdit.setPlainText(text)
        self.ui.statusLabel.setText("Status: PDF → Markdown done")


    def pdf_to_html(self):
        if not self.last_file_path or not self.last_file_path.endswith(".pdf"):
            QMessageBox.warning(self.window, "Warning", "Load a PDF first!")
            return
        text = self.extract_pdf_text(self.last_file_path)
        html = markdown.markdown(text)
        self.ui.htmlTextEdit.setPlainText(html)
        self.ui.statusLabel.setText("Status: PDF → HTML done")


    # Helper Methods (unchanged)
    def extract_pdf_text(self, file_path):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
        return text


    def save_pdf(self, html_content, conversion_name):
        if not html_content.strip():
            QMessageBox.warning(self.window, "Warning", "Nothing to save!")
            return
        file_path, _ = QFileDialog.getSaveFileName(
            self.window, f"Save PDF ({conversion_name})", "", "PDF Files (*.pdf)"
        )
        if not file_path:
            return
        if not file_path.endswith(".pdf"):
            file_path += ".pdf"
        try:
            doc = QTextDocument()
            doc.setHtml(html_content)

            printer = QPrinter()
            printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
            printer.setOutputFileName(file_path)

            margins = QMarginsF(15, 15, 15, 15)
            printer.setPageMargins(margins)

            doc.print_(printer)
            self.ui.statusLabel.setText(f"Status: PDF saved to {file_path}")
            QMessageBox.information(self.window, "Success", f"PDF saved to:\n{file_path}")
        except Exception as e:
            QMessageBox.warning(self.window, "Error", f"Could not save PDF:\n{str(e)}")
            self.ui.statusLabel.setText("Status: Error saving PDF")


    # NEW: Save current HTML content
    def save_as_html(self):
        html_text = self.ui.htmlTextEdit.toPlainText()
        if not html_text.strip():
            QMessageBox.warning(self.window, "Warning", "HTML content is empty!")
            return
        file_path, _ = QFileDialog.getSaveFileName(
            self.window, "Save as HTML", "", "HTML Files (*.html *.htm);;All Files (*.*)"
        )
        if not file_path:
            return
        if not file_path.lower().endswith((".html", ".htm")):
            file_path += ".html"
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(html_text)
            self.ui.statusLabel.setText(f"Status: HTML saved to {file_path}")
            QMessageBox.information(self.window, "Success", f"HTML saved to:\n{file_path}")
        except Exception as e:
            QMessageBox.warning(self.window, "Error", f"Could not save HTML:\n{str(e)}")


    # NEW: Save current content as PDF (uses HTML if available, falls back to MD)
    def save_as_pdf(self):
        html_content = self.ui.htmlTextEdit.toPlainText()
        if not html_content.strip():
            md_text = self.ui.markdownTextEdit.toPlainText()
            if not md_text.strip():
                QMessageBox.warning(self.window, "Warning", "No content to save!")
                return
            html_content = markdown.markdown(md_text)
        self.save_pdf(html_content, "Save PDF")


    def clear_all(self):
        self.ui.markdownTextEdit.clear()
        self.ui.htmlTextEdit.clear()
        self.ui.statusLabel.setText("Status: Cleared all fields")
        self.last_file_path = None
        self.last_file_type = None


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ConverterApp()
    window.window.show()
    sys.exit(app.exec())