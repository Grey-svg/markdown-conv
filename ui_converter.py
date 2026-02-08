# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'converter.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QTextEdit, QVBoxLayout,
    QWidget)

class Ui_ConverterApp(object):
    def setupUi(self, ConverterApp):
        if not ConverterApp.objectName():
            ConverterApp.setObjectName(u"ConverterApp")
        ConverterApp.resize(738, 496)
        ConverterApp.setStyleSheet(u"QWidget{\n"
"	background-color: #111111;\n"
"	color: #ffffff;\n"
"	font-weight: bold;\n"
"}\n"
"\n"
"QTextEdit{\n"
"	border-radius: 20px;\n"
"	background-color: #1a1a1a;\n"
"	padding: 8px;\n"
"}\n"
"\n"
"QPushButton[class = \"convert\"]{\n"
"	background-color: #3e3e3e;\n"
"	border-radius: 30px;\n"
"	border: none;\n"
"	padding: 8px;\n"
"}\n"
"\n"
"QPushButton[class = \"func\"]{\n"
"	background-color: #1c1c1c;\n"
"	border-radius: 30px;\n"
"	border: none;\n"
"	padding: 8px;\n"
"}")
        self.verticalLayout = QVBoxLayout(ConverterApp)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.statusLabel = QLabel(ConverterApp)
        self.statusLabel.setObjectName(u"statusLabel")
        self.statusLabel.setStyleSheet(u"font-size: 16px")

        self.verticalLayout.addWidget(self.statusLabel)

        self.textLabelsLayout = QHBoxLayout()
        self.textLabelsLayout.setObjectName(u"textLabelsLayout")
        self.labelMarkdown = QLabel(ConverterApp)
        self.labelMarkdown.setObjectName(u"labelMarkdown")

        self.textLabelsLayout.addWidget(self.labelMarkdown)

        self.labelHTML = QLabel(ConverterApp)
        self.labelHTML.setObjectName(u"labelHTML")

        self.textLabelsLayout.addWidget(self.labelHTML)


        self.verticalLayout.addLayout(self.textLabelsLayout)

        self.textEditsLayout = QHBoxLayout()
        self.textEditsLayout.setObjectName(u"textEditsLayout")
        self.markdownTextEdit = QTextEdit(ConverterApp)
        self.markdownTextEdit.setObjectName(u"markdownTextEdit")

        self.textEditsLayout.addWidget(self.markdownTextEdit)

        self.htmlTextEdit = QTextEdit(ConverterApp)
        self.htmlTextEdit.setObjectName(u"htmlTextEdit")

        self.textEditsLayout.addWidget(self.htmlTextEdit)


        self.verticalLayout.addLayout(self.textEditsLayout)

        self.conversionButtonsLayout = QGridLayout()
        self.conversionButtonsLayout.setObjectName(u"conversionButtonsLayout")
        self.mdToHtmlButton = QPushButton(ConverterApp)
        self.mdToHtmlButton.setObjectName(u"mdToHtmlButton")

        self.conversionButtonsLayout.addWidget(self.mdToHtmlButton, 0, 0, 1, 1)

        self.mdToPdfButton = QPushButton(ConverterApp)
        self.mdToPdfButton.setObjectName(u"mdToPdfButton")

        self.conversionButtonsLayout.addWidget(self.mdToPdfButton, 0, 1, 1, 1)

        self.htmlToMdButton = QPushButton(ConverterApp)
        self.htmlToMdButton.setObjectName(u"htmlToMdButton")

        self.conversionButtonsLayout.addWidget(self.htmlToMdButton, 1, 0, 1, 1)

        self.htmlToPdfButton = QPushButton(ConverterApp)
        self.htmlToPdfButton.setObjectName(u"htmlToPdfButton")

        self.conversionButtonsLayout.addWidget(self.htmlToPdfButton, 1, 1, 1, 1)

        self.pdfToMdButton = QPushButton(ConverterApp)
        self.pdfToMdButton.setObjectName(u"pdfToMdButton")

        self.conversionButtonsLayout.addWidget(self.pdfToMdButton, 2, 0, 1, 1)

        self.pdfToHtmlButton = QPushButton(ConverterApp)
        self.pdfToHtmlButton.setObjectName(u"pdfToHtmlButton")

        self.conversionButtonsLayout.addWidget(self.pdfToHtmlButton, 2, 1, 1, 1)


        self.verticalLayout.addLayout(self.conversionButtonsLayout)

        self.fileButtonsLayout = QHBoxLayout()
        self.fileButtonsLayout.setObjectName(u"fileButtonsLayout")
        self.savePdfButton = QPushButton(ConverterApp)
        self.savePdfButton.setObjectName(u"savePdfButton")

        self.fileButtonsLayout.addWidget(self.savePdfButton)

        self.saveHtmlButton = QPushButton(ConverterApp)
        self.saveHtmlButton.setObjectName(u"saveHtmlButton")

        self.fileButtonsLayout.addWidget(self.saveHtmlButton)

        self.loadFileButton = QPushButton(ConverterApp)
        self.loadFileButton.setObjectName(u"loadFileButton")

        self.fileButtonsLayout.addWidget(self.loadFileButton)

        self.clearButton = QPushButton(ConverterApp)
        self.clearButton.setObjectName(u"clearButton")

        self.fileButtonsLayout.addWidget(self.clearButton)


        self.verticalLayout.addLayout(self.fileButtonsLayout)


        self.retranslateUi(ConverterApp)

        QMetaObject.connectSlotsByName(ConverterApp)
    # setupUi

    def retranslateUi(self, ConverterApp):
        ConverterApp.setWindowTitle(QCoreApplication.translate("ConverterApp", u"Markdown/HTML/PDF Converter", None))
        self.statusLabel.setText(QCoreApplication.translate("ConverterApp", u"Status: Ready", None))
        self.labelMarkdown.setText(QCoreApplication.translate("ConverterApp", u"    Markdown:", None))
        self.labelHTML.setText(QCoreApplication.translate("ConverterApp", u"    HTML:", None))
        self.mdToHtmlButton.setText(QCoreApplication.translate("ConverterApp", u"Markdown \u2192 HTML", None))
        self.mdToHtmlButton.setProperty(u"class", QCoreApplication.translate("ConverterApp", u"convert", None))
        self.mdToPdfButton.setText(QCoreApplication.translate("ConverterApp", u"Markdown \u2192 PDF", None))
        self.mdToPdfButton.setProperty(u"class", QCoreApplication.translate("ConverterApp", u"convert", None))
        self.htmlToMdButton.setText(QCoreApplication.translate("ConverterApp", u"HTML \u2192 Markdown", None))
        self.htmlToMdButton.setProperty(u"class", QCoreApplication.translate("ConverterApp", u"convert", None))
        self.htmlToPdfButton.setText(QCoreApplication.translate("ConverterApp", u"HTML \u2192 PDF", None))
        self.htmlToPdfButton.setProperty(u"class", QCoreApplication.translate("ConverterApp", u"convert", None))
        self.pdfToMdButton.setText(QCoreApplication.translate("ConverterApp", u"PDF \u2192 Markdown", None))
        self.pdfToMdButton.setProperty(u"class", QCoreApplication.translate("ConverterApp", u"convert", None))
        self.pdfToHtmlButton.setText(QCoreApplication.translate("ConverterApp", u"PDF \u2192 HTML", None))
        self.pdfToHtmlButton.setProperty(u"class", QCoreApplication.translate("ConverterApp", u"convert", None))
        self.savePdfButton.setText(QCoreApplication.translate("ConverterApp", u"Save as PDF", None))
        self.saveHtmlButton.setText(QCoreApplication.translate("ConverterApp", u"Save as Html", None))
        self.loadFileButton.setText(QCoreApplication.translate("ConverterApp", u"Load File", None))
        self.loadFileButton.setProperty(u"class", QCoreApplication.translate("ConverterApp", u"func", None))
        self.clearButton.setText(QCoreApplication.translate("ConverterApp", u"Clear All", None))
        self.clearButton.setProperty(u"class", QCoreApplication.translate("ConverterApp", u"func", None))
    # retranslateUi

