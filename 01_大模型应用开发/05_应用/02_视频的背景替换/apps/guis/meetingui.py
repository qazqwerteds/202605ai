# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'meeting.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QDialog, QFrame,
    QLabel, QRadioButton, QSizePolicy, QSpinBox,
    QTextEdit, QWidget)

class Ui_meeting(object):
    def setupUi(self, meeting):
        if not meeting.objectName():
            meeting.setObjectName(u"meeting")
        meeting.resize(884, 533)
        meeting.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.frame = QFrame(meeting)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(10, 10, 646, 486))
        self.frame.setFrameShape(QFrame.Shape.Box)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.lblVideo = QLabel(self.frame)
        self.lblVideo.setObjectName(u"lblVideo")
        self.lblVideo.setGeometry(QRect(0, 0, 640, 480))
        font = QFont()
        font.setPointSize(10)
        self.lblVideo.setFont(font)
        self.lblText = QLabel(meeting)
        self.lblText.setObjectName(u"lblText")
        self.lblText.setGeometry(QRect(10, 500, 641, 31))
        self.lblText.setFrameShape(QFrame.Shape.Box)
        self.lblText.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.frame_2 = QFrame(meeting)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setGeometry(QRect(660, 10, 221, 121))
        self.frame_2.setFrameShape(QFrame.Shape.Box)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.label = QLabel(self.frame_2)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(10, 10, 201, 20))
        font1 = QFont()
        font1.setPointSize(11)
        font1.setBold(True)
        self.label.setFont(font1)
        self.label.setStyleSheet(u"QLabel{\n"
"	color:blue;\n"
"}")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.btnBack1 = QRadioButton(self.frame_2)
        self.buttonGroup = QButtonGroup(meeting)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.btnBack1)
        self.btnBack1.setObjectName(u"btnBack1")
        self.btnBack1.setGeometry(QRect(10, 30, 104, 24))
        self.btnBack2 = QRadioButton(self.frame_2)
        self.buttonGroup.addButton(self.btnBack2)
        self.btnBack2.setObjectName(u"btnBack2")
        self.btnBack2.setGeometry(QRect(10, 60, 104, 24))
        self.btnBack3 = QRadioButton(self.frame_2)
        self.buttonGroup.addButton(self.btnBack3)
        self.btnBack3.setObjectName(u"btnBack3")
        self.btnBack3.setGeometry(QRect(10, 90, 104, 24))
        self.frame_3 = QFrame(meeting)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setGeometry(QRect(660, 140, 221, 181))
        self.frame_3.setFrameShape(QFrame.Shape.Box)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.label_2 = QLabel(self.frame_3)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(10, 10, 201, 51))
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_3 = QLabel(self.frame_3)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(40, 70, 51, 16))
        self.label_3.setStyleSheet(u"QLabel{\n"
"	color:blue;\n"
"}")
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.lblVoice = QLabel(self.frame_3)
        self.lblVoice.setObjectName(u"lblVoice")
        self.lblVoice.setGeometry(QRect(100, 70, 81, 16))
        self.lblVoice.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_5 = QLabel(self.frame_3)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(40, 120, 53, 31))
        self.label_5.setStyleSheet(u"QLabel{\n"
"	color:blue;\n"
"}")
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.spnBaud = QSpinBox(self.frame_3)
        self.spnBaud.setObjectName(u"spnBaud")
        self.spnBaud.setGeometry(QRect(99, 120, 111, 31))
        self.spnBaud.setMinimum(14400)
        self.spnBaud.setMaximum(30000)
        self.edtAllText = QTextEdit(meeting)
        self.edtAllText.setObjectName(u"edtAllText")
        self.edtAllText.setGeometry(QRect(660, 350, 221, 181))
        self.edtAllText.setFrameShape(QFrame.Shape.Box)
        self.label_6 = QLabel(meeting)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(660, 330, 221, 20))
        font2 = QFont()
        font2.setBold(True)
        self.label_6.setFont(font2)
        self.label_6.setStyleSheet(u"QLabel{\n"
"	color:blue;\n"
"}")
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.retranslateUi(meeting)

        QMetaObject.connectSlotsByName(meeting)
    # setupUi

    def retranslateUi(self, meeting):
        meeting.setWindowTitle(QCoreApplication.translate("meeting", u"\u89c6\u9891\u4f1a\u8bae\u8bb0\u5f55\u7cfb\u7edf", None))
        self.lblVideo.setText(QCoreApplication.translate("meeting", u"\u89c6\u9891\u663e\u793a\u533a\u57df", None))
        self.lblText.setText(QCoreApplication.translate("meeting", u"\u6587\u672c\u663e\u793a\u533a\uff08\u8bed\u97f3\u8bc6\u522b\u7ed3\u679c\uff09", None))
        self.label.setText(QCoreApplication.translate("meeting", u"\u5207\u6362\u89c6\u9891\u80cc\u666f", None))
        self.btnBack1.setText(QCoreApplication.translate("meeting", u"\u80cc\u666f1", None))
        self.btnBack2.setText(QCoreApplication.translate("meeting", u"\u80cc\u666f2", None))
        self.btnBack3.setText(QCoreApplication.translate("meeting", u"\u80cc\u666f3", None))
        self.label_2.setText(QCoreApplication.translate("meeting", u"\u663e\u793a\u8bed\u97f3\u7684\u6ce2\u5f62\u56fe", None))
        self.label_3.setText(QCoreApplication.translate("meeting", u"\u97f3\u91cf\uff1a", None))
        self.lblVoice.setText(QCoreApplication.translate("meeting", u"\u97f3\u91cf\u503c(\u5206\u8d1d)", None))
        self.label_5.setText(QCoreApplication.translate("meeting", u"\u6ce2\u7279\u7387:", None))
        self.label_6.setText(QCoreApplication.translate("meeting", u"\u8bed\u97f3\u8bb0\u5f55\u5386\u53f2", None))
    # retranslateUi

