# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'video.ui'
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
    QLabel, QRadioButton, QSizePolicy, QWidget)

class Ui_Video(object):
    def setupUi(self, Video):
        if not Video.objectName():
            Video.setObjectName(u"Video")
        Video.resize(570, 353)
        Video.setStyleSheet(u"QRadioButton{\n"
"	color:\"red\";\n"
"	font_size:15px;\n"
"}")
        self.rdo_none = QRadioButton(Video)
        self.buttonGroup = QButtonGroup(Video)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.rdo_none)
        self.rdo_none.setObjectName(u"rdo_none")
        self.rdo_none.setGeometry(QRect(380, 60, 104, 24))
        self.rdo_none.setStyleSheet(u"QRadioButton{\n"
"	color:\"red\";\n"
"	font_size:15px;\n"
"}")
        self.rdo_none.setChecked(True)
        self.rdo_conv = QRadioButton(Video)
        self.buttonGroup.addButton(self.rdo_conv)
        self.rdo_conv.setObjectName(u"rdo_conv")
        self.rdo_conv.setGeometry(QRect(380, 100, 104, 24))
        self.rod_blur = QRadioButton(Video)
        self.buttonGroup.addButton(self.rod_blur)
        self.rod_blur.setObjectName(u"rod_blur")
        self.rod_blur.setGeometry(QRect(380, 140, 104, 24))
        self.rdo_sober = QRadioButton(Video)
        self.buttonGroup.addButton(self.rdo_sober)
        self.rdo_sober.setObjectName(u"rdo_sober")
        self.rdo_sober.setGeometry(QRect(380, 180, 104, 24))
        self.lbl_video = QLabel(Video)
        self.lbl_video.setObjectName(u"lbl_video")
        self.lbl_video.setGeometry(QRect(10, 10, 320, 240))
        self.lbl_video.setStyleSheet(u"#lbl_video{\n"
"	border-width:2px;\n"
"	border-style:solid;\n"
"	border-top-color:gray;\n"
"	border-left-color:gray;\n"
"	border-bottom-color:white;\n"
"	border-right-color:white;\n"
"	border-radius:15px\n"
"}")
        self.lbl_video.setFrameShape(QFrame.Shape.Box)
        self.lbl_video.setFrameShadow(QFrame.Shadow.Sunken)
        self.lbl_video.setLineWidth(2)

        self.retranslateUi(Video)

        QMetaObject.connectSlotsByName(Video)
    # setupUi

    def retranslateUi(self, Video):
        Video.setWindowTitle(QCoreApplication.translate("Video", u"\u89c6\u9891\u4e0e\u56fe\u50cf\u5904\u7406\u7279\u6548\u5e94\u7528", None))
        self.rdo_none.setText(QCoreApplication.translate("Video", u"\u65e0\u7279\u6548", None))
        self.rdo_conv.setText(QCoreApplication.translate("Video", u"\u5377\u79ef\u7279\u5f81", None))
        self.rod_blur.setText(QCoreApplication.translate("Video", u"\u9ad8\u65af\u6a21\u7cca", None))
        self.rdo_sober.setText(QCoreApplication.translate("Video", u"Sobel\u7b97\u5b50", None))
        self.lbl_video.setText(QCoreApplication.translate("Video", u"\u89c6\u9891\u663e\u793a\u533a", None))
    # retranslateUi

