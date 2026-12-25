# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'page_settingTycstO.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QComboBox,
    QFrame, QHBoxLayout, QLabel, QLineEdit,
    QPlainTextEdit, QPushButton, QRadioButton, QScrollArea,
    QSizePolicy, QSpacerItem, QStackedWidget, QTextEdit,
    QToolButton, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(227, 221)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget = QStackedWidget(Form)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.verticalLayout_6 = QVBoxLayout(self.page)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.scrollArea = QScrollArea(self.page)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setSpacing(3)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(3, 3, 3, 3)
        self.radioButton_mode1_test = QRadioButton(self.scrollAreaWidgetContents)
        self.buttonGroup = QButtonGroup(Form)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.radioButton_mode1_test)
        self.radioButton_mode1_test.setObjectName(u"radioButton_mode1_test")

        self.verticalLayout_2.addWidget(self.radioButton_mode1_test)

        self.radioButton_mode1_extract = QRadioButton(self.scrollAreaWidgetContents)
        self.buttonGroup.addButton(self.radioButton_mode1_extract)
        self.radioButton_mode1_extract.setObjectName(u"radioButton_mode1_extract")

        self.verticalLayout_2.addWidget(self.radioButton_mode1_extract)

        self.line = QFrame(self.scrollAreaWidgetContents)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line)

        self.radioButton_pre_filter_mode_default = QRadioButton(self.scrollAreaWidgetContents)
        self.buttonGroup_2 = QButtonGroup(Form)
        self.buttonGroup_2.setObjectName(u"buttonGroup_2")
        self.buttonGroup_2.addButton(self.radioButton_pre_filter_mode_default)
        self.radioButton_pre_filter_mode_default.setObjectName(u"radioButton_pre_filter_mode_default")

        self.verticalLayout_2.addWidget(self.radioButton_pre_filter_mode_default)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.radioButton_pre_filter_mode_black_list = QRadioButton(self.scrollAreaWidgetContents)
        self.buttonGroup_2.addButton(self.radioButton_pre_filter_mode_black_list)
        self.radioButton_pre_filter_mode_black_list.setObjectName(u"radioButton_pre_filter_mode_black_list")

        self.horizontalLayout_8.addWidget(self.radioButton_pre_filter_mode_black_list)

        self.toolButton_open_black_list = QToolButton(self.scrollAreaWidgetContents)
        self.toolButton_open_black_list.setObjectName(u"toolButton_open_black_list")

        self.horizontalLayout_8.addWidget(self.toolButton_open_black_list)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_8.addItem(self.horizontalSpacer)


        self.verticalLayout_2.addLayout(self.horizontalLayout_8)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setSpacing(0)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.radioButton_pre_filter_mode_white_list = QRadioButton(self.scrollAreaWidgetContents)
        self.buttonGroup_2.addButton(self.radioButton_pre_filter_mode_white_list)
        self.radioButton_pre_filter_mode_white_list.setObjectName(u"radioButton_pre_filter_mode_white_list")

        self.horizontalLayout_9.addWidget(self.radioButton_pre_filter_mode_white_list)

        self.toolButton_open_white_list = QToolButton(self.scrollAreaWidgetContents)
        self.toolButton_open_white_list.setObjectName(u"toolButton_open_white_list")

        self.horizontalLayout_9.addWidget(self.toolButton_open_white_list)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_2)


        self.verticalLayout_2.addLayout(self.horizontalLayout_9)

        self.line_6 = QFrame(self.scrollAreaWidgetContents)
        self.line_6.setObjectName(u"line_6")
        self.line_6.setFrameShape(QFrame.Shape.HLine)
        self.line_6.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line_6)

        self.checkBox_try_unknown_filetype = QCheckBox(self.scrollAreaWidgetContents)
        self.checkBox_try_unknown_filetype.setObjectName(u"checkBox_try_unknown_filetype")

        self.verticalLayout_2.addWidget(self.checkBox_try_unknown_filetype)

        self.checkBox_read_password_from_filename = QCheckBox(self.scrollAreaWidgetContents)
        self.checkBox_read_password_from_filename.setObjectName(u"checkBox_read_password_from_filename")

        self.verticalLayout_2.addWidget(self.checkBox_read_password_from_filename)

        self.line_4 = QFrame(self.scrollAreaWidgetContents)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setFrameShape(QFrame.Shape.HLine)
        self.line_4.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line_4)

        self.widget_test = QWidget(self.scrollAreaWidgetContents)
        self.widget_test.setObjectName(u"widget_test")
        self.verticalLayout_3 = QVBoxLayout(self.widget_test)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.checkBox_write_filename_t = QCheckBox(self.widget_test)
        self.checkBox_write_filename_t.setObjectName(u"checkBox_write_filename_t")

        self.verticalLayout_3.addWidget(self.checkBox_write_filename_t)

        self.widget_write_filename = QWidget(self.widget_test)
        self.widget_write_filename.setObjectName(u"widget_write_filename")
        self.verticalLayout_9 = QVBoxLayout(self.widget_write_filename)
        self.verticalLayout_9.setSpacing(3)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(20, 0, 0, 0)
        self.label_4 = QLabel(self.widget_write_filename)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_9.addWidget(self.label_4)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_2 = QLabel(self.widget_write_filename)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_4.addWidget(self.label_2)

        self.lineEdit_left_word = QLineEdit(self.widget_write_filename)
        self.lineEdit_left_word.setObjectName(u"lineEdit_left_word")

        self.horizontalLayout_4.addWidget(self.lineEdit_left_word)


        self.verticalLayout_9.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_3 = QLabel(self.widget_write_filename)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_5.addWidget(self.label_3)

        self.lineEdit_right_word = QLineEdit(self.widget_write_filename)
        self.lineEdit_right_word.setObjectName(u"lineEdit_right_word")

        self.horizontalLayout_5.addWidget(self.lineEdit_right_word)


        self.verticalLayout_9.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_5 = QLabel(self.widget_write_filename)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_6.addWidget(self.label_5)

        self.comboBox_pw_position = QComboBox(self.widget_write_filename)
        self.comboBox_pw_position.addItem("")
        self.comboBox_pw_position.addItem("")
        self.comboBox_pw_position.setObjectName(u"comboBox_pw_position")

        self.horizontalLayout_6.addWidget(self.comboBox_pw_position)


        self.verticalLayout_9.addLayout(self.horizontalLayout_6)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_6 = QLabel(self.widget_write_filename)
        self.label_6.setObjectName(u"label_6")

        self.verticalLayout_5.addWidget(self.label_6)

        self.label_preview_filename = QLabel(self.widget_write_filename)
        self.label_preview_filename.setObjectName(u"label_preview_filename")

        self.verticalLayout_5.addWidget(self.label_preview_filename)


        self.verticalLayout_9.addLayout(self.verticalLayout_5)


        self.verticalLayout_3.addWidget(self.widget_write_filename)


        self.verticalLayout_2.addWidget(self.widget_test)

        self.widget_extract = QWidget(self.scrollAreaWidgetContents)
        self.widget_extract.setObjectName(u"widget_extract")
        self.verticalLayout_4 = QVBoxLayout(self.widget_extract)
        self.verticalLayout_4.setSpacing(3)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.radioButton_mode2_smart_extract = QRadioButton(self.widget_extract)
        self.radioButton_mode2_smart_extract.setObjectName(u"radioButton_mode2_smart_extract")

        self.verticalLayout_4.addWidget(self.radioButton_mode2_smart_extract)

        self.radioButton_mode2_direct_extract = QRadioButton(self.widget_extract)
        self.radioButton_mode2_direct_extract.setObjectName(u"radioButton_mode2_direct_extract")

        self.verticalLayout_4.addWidget(self.radioButton_mode2_direct_extract)

        self.radioButton_mode2_extract_same_folder = QRadioButton(self.widget_extract)
        self.radioButton_mode2_extract_same_folder.setObjectName(u"radioButton_mode2_extract_same_folder")

        self.verticalLayout_4.addWidget(self.radioButton_mode2_extract_same_folder)

        self.line_5 = QFrame(self.widget_extract)
        self.line_5.setObjectName(u"line_5")
        self.line_5.setFrameShape(QFrame.Shape.HLine)
        self.line_5.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_4.addWidget(self.line_5)

        self.checkBox_recursive_extract = QCheckBox(self.widget_extract)
        self.checkBox_recursive_extract.setObjectName(u"checkBox_recursive_extract")

        self.verticalLayout_4.addWidget(self.checkBox_recursive_extract)

        self.checkBox_keep_extracted_on_failure = QCheckBox(self.widget_extract)
        self.checkBox_keep_extracted_on_failure.setObjectName(u"checkBox_keep_extracted_on_failure")

        self.verticalLayout_4.addWidget(self.checkBox_keep_extracted_on_failure)

        self.label_14 = QLabel(self.widget_extract)
        self.label_14.setObjectName(u"label_14")

        self.verticalLayout_4.addWidget(self.label_14)

        self.widget_process_file_after_extract_success = QWidget(self.widget_extract)
        self.widget_process_file_after_extract_success.setObjectName(u"widget_process_file_after_extract_success")
        self.verticalLayout_10 = QVBoxLayout(self.widget_process_file_after_extract_success)
        self.verticalLayout_10.setSpacing(3)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(20, 0, 0, 0)
        self.radioButton_delete_origin = QRadioButton(self.widget_process_file_after_extract_success)
        self.radioButton_delete_origin.setObjectName(u"radioButton_delete_origin")

        self.verticalLayout_10.addWidget(self.radioButton_delete_origin)

        self.radioButton_move_origin_file_after_success = QRadioButton(self.widget_process_file_after_extract_success)
        self.radioButton_move_origin_file_after_success.setObjectName(u"radioButton_move_origin_file_after_success")

        self.verticalLayout_10.addWidget(self.radioButton_move_origin_file_after_success)

        self.lineEdit_move_origin_file_after_success = QLineEdit(self.widget_process_file_after_extract_success)
        self.lineEdit_move_origin_file_after_success.setObjectName(u"lineEdit_move_origin_file_after_success")

        self.verticalLayout_10.addWidget(self.lineEdit_move_origin_file_after_success)

        self.radioButton_write_filename_e = QRadioButton(self.widget_process_file_after_extract_success)
        self.radioButton_write_filename_e.setObjectName(u"radioButton_write_filename_e")

        self.verticalLayout_10.addWidget(self.radioButton_write_filename_e)

        self.radioButton_insert_char_to_filename_after_success = QRadioButton(self.widget_process_file_after_extract_success)
        self.radioButton_insert_char_to_filename_after_success.setObjectName(u"radioButton_insert_char_to_filename_after_success")

        self.verticalLayout_10.addWidget(self.radioButton_insert_char_to_filename_after_success)

        self.widget_insert_char_to_filename_after_success = QWidget(self.widget_process_file_after_extract_success)
        self.widget_insert_char_to_filename_after_success.setObjectName(u"widget_insert_char_to_filename_after_success")
        self.horizontalLayout_12 = QHBoxLayout(self.widget_insert_char_to_filename_after_success)
        self.horizontalLayout_12.setSpacing(3)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.label_11 = QLabel(self.widget_insert_char_to_filename_after_success)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_12.addWidget(self.label_11)

        self.comboBox_insert_char_to_filename_after_success_position = QComboBox(self.widget_insert_char_to_filename_after_success)
        self.comboBox_insert_char_to_filename_after_success_position.addItem("")
        self.comboBox_insert_char_to_filename_after_success_position.addItem("")
        self.comboBox_insert_char_to_filename_after_success_position.setObjectName(u"comboBox_insert_char_to_filename_after_success_position")

        self.horizontalLayout_12.addWidget(self.comboBox_insert_char_to_filename_after_success_position)

        self.label_10 = QLabel(self.widget_insert_char_to_filename_after_success)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_12.addWidget(self.label_10)

        self.lineEdit_insert_char_to_filename_after_success_char = QLineEdit(self.widget_insert_char_to_filename_after_success)
        self.lineEdit_insert_char_to_filename_after_success_char.setObjectName(u"lineEdit_insert_char_to_filename_after_success_char")

        self.horizontalLayout_12.addWidget(self.lineEdit_insert_char_to_filename_after_success_char)

        self.horizontalLayout_12.setStretch(3, 1)

        self.verticalLayout_10.addWidget(self.widget_insert_char_to_filename_after_success)


        self.verticalLayout_4.addWidget(self.widget_process_file_after_extract_success)

        self.label_15 = QLabel(self.widget_extract)
        self.label_15.setObjectName(u"label_15")

        self.verticalLayout_4.addWidget(self.label_15)

        self.widget_process_file_after_extract_failure = QWidget(self.widget_extract)
        self.widget_process_file_after_extract_failure.setObjectName(u"widget_process_file_after_extract_failure")
        self.verticalLayout_11 = QVBoxLayout(self.widget_process_file_after_extract_failure)
        self.verticalLayout_11.setSpacing(3)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(20, 0, 0, 0)
        self.radioButton_move_origin_file_after_failure = QRadioButton(self.widget_process_file_after_extract_failure)
        self.radioButton_move_origin_file_after_failure.setObjectName(u"radioButton_move_origin_file_after_failure")

        self.verticalLayout_11.addWidget(self.radioButton_move_origin_file_after_failure)

        self.lineEdit_move_origin_file_after_failure = QLineEdit(self.widget_process_file_after_extract_failure)
        self.lineEdit_move_origin_file_after_failure.setObjectName(u"lineEdit_move_origin_file_after_failure")

        self.verticalLayout_11.addWidget(self.lineEdit_move_origin_file_after_failure)

        self.radioButton_insert_char_to_filename_after_failure = QRadioButton(self.widget_process_file_after_extract_failure)
        self.radioButton_insert_char_to_filename_after_failure.setObjectName(u"radioButton_insert_char_to_filename_after_failure")

        self.verticalLayout_11.addWidget(self.radioButton_insert_char_to_filename_after_failure)

        self.widget_insert_char_to_filename_after_failure = QWidget(self.widget_process_file_after_extract_failure)
        self.widget_insert_char_to_filename_after_failure.setObjectName(u"widget_insert_char_to_filename_after_failure")
        self.horizontalLayout_10 = QHBoxLayout(self.widget_insert_char_to_filename_after_failure)
        self.horizontalLayout_10.setSpacing(3)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.label_12 = QLabel(self.widget_insert_char_to_filename_after_failure)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_10.addWidget(self.label_12)

        self.comboBox_insert_char_to_filename_after_failure_position = QComboBox(self.widget_insert_char_to_filename_after_failure)
        self.comboBox_insert_char_to_filename_after_failure_position.addItem("")
        self.comboBox_insert_char_to_filename_after_failure_position.addItem("")
        self.comboBox_insert_char_to_filename_after_failure_position.setObjectName(u"comboBox_insert_char_to_filename_after_failure_position")

        self.horizontalLayout_10.addWidget(self.comboBox_insert_char_to_filename_after_failure_position)

        self.label_13 = QLabel(self.widget_insert_char_to_filename_after_failure)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_10.addWidget(self.label_13)

        self.lineEdit_insert_char_to_filename_after_failure_char = QLineEdit(self.widget_insert_char_to_filename_after_failure)
        self.lineEdit_insert_char_to_filename_after_failure_char.setObjectName(u"lineEdit_insert_char_to_filename_after_failure_char")

        self.horizontalLayout_10.addWidget(self.lineEdit_insert_char_to_filename_after_failure_char)

        self.horizontalLayout_10.setStretch(3, 1)

        self.verticalLayout_11.addWidget(self.widget_insert_char_to_filename_after_failure)


        self.verticalLayout_4.addWidget(self.widget_process_file_after_extract_failure)

        self.line_7 = QFrame(self.widget_extract)
        self.line_7.setObjectName(u"line_7")
        self.line_7.setFrameShape(QFrame.Shape.HLine)
        self.line_7.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_4.addWidget(self.line_7)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.widget_extract)
        self.label.setObjectName(u"label")

        self.horizontalLayout.addWidget(self.label)

        self.comboBox_cover_file = QComboBox(self.widget_extract)
        self.comboBox_cover_file.addItem("")
        self.comboBox_cover_file.addItem("")
        self.comboBox_cover_file.addItem("")
        self.comboBox_cover_file.addItem("")
        self.comboBox_cover_file.setObjectName(u"comboBox_cover_file")
        self.comboBox_cover_file.setFocusPolicy(Qt.FocusPolicy.WheelFocus)
        self.comboBox_cover_file.setContextMenuPolicy(Qt.ContextMenuPolicy.DefaultContextMenu)
        self.comboBox_cover_file.setDuplicatesEnabled(False)

        self.horizontalLayout.addWidget(self.comboBox_cover_file)


        self.verticalLayout_4.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.checkBox_break_folder = QCheckBox(self.widget_extract)
        self.checkBox_break_folder.setObjectName(u"checkBox_break_folder")

        self.horizontalLayout_2.addWidget(self.checkBox_break_folder)

        self.comboBox_break_folder = QComboBox(self.widget_extract)
        self.comboBox_break_folder.addItem("")
        self.comboBox_break_folder.addItem("")
        self.comboBox_break_folder.addItem("")
        self.comboBox_break_folder.setObjectName(u"comboBox_break_folder")
        self.comboBox_break_folder.setFocusPolicy(Qt.FocusPolicy.WheelFocus)

        self.horizontalLayout_2.addWidget(self.comboBox_break_folder)


        self.verticalLayout_4.addLayout(self.horizontalLayout_2)

        self.checkBox_extract_output_folder = QCheckBox(self.widget_extract)
        self.checkBox_extract_output_folder.setObjectName(u"checkBox_extract_output_folder")

        self.verticalLayout_4.addWidget(self.checkBox_extract_output_folder)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.lineEdit_extract_output_folder = QLineEdit(self.widget_extract)
        self.lineEdit_extract_output_folder.setObjectName(u"lineEdit_extract_output_folder")

        self.horizontalLayout_3.addWidget(self.lineEdit_extract_output_folder)

        self.toolButton_choose = QToolButton(self.widget_extract)
        self.toolButton_choose.setObjectName(u"toolButton_choose")

        self.horizontalLayout_3.addWidget(self.toolButton_choose)

        self.toolButton_open = QToolButton(self.widget_extract)
        self.toolButton_open.setObjectName(u"toolButton_open")

        self.horizontalLayout_3.addWidget(self.toolButton_open)


        self.verticalLayout_4.addLayout(self.horizontalLayout_3)

        self.checkBox_extract_filter = QCheckBox(self.widget_extract)
        self.checkBox_extract_filter.setObjectName(u"checkBox_extract_filter")

        self.verticalLayout_4.addWidget(self.checkBox_extract_filter)

        self.plainTextEdit_extract_filter_rule = QPlainTextEdit(self.widget_extract)
        self.plainTextEdit_extract_filter_rule.setObjectName(u"plainTextEdit_extract_filter_rule")

        self.verticalLayout_4.addWidget(self.plainTextEdit_extract_filter_rule)


        self.verticalLayout_2.addWidget(self.widget_extract)

        self.line_2 = QFrame(self.scrollAreaWidgetContents)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line_2)

        self.label_7 = QLabel(self.scrollAreaWidgetContents)
        self.label_7.setObjectName(u"label_7")

        self.verticalLayout_2.addWidget(self.label_7)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.lineEdit_7zip_path = QLineEdit(self.scrollAreaWidgetContents)
        self.lineEdit_7zip_path.setObjectName(u"lineEdit_7zip_path")

        self.horizontalLayout_7.addWidget(self.lineEdit_7zip_path)

        self.toolButton_choose_7zip_path = QToolButton(self.scrollAreaWidgetContents)
        self.toolButton_choose_7zip_path.setObjectName(u"toolButton_choose_7zip_path")

        self.horizontalLayout_7.addWidget(self.toolButton_choose_7zip_path)


        self.verticalLayout_2.addLayout(self.horizontalLayout_7)

        self.line_3 = QFrame(self.scrollAreaWidgetContents)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line_3)

        self.checkBox_top_window = QCheckBox(self.scrollAreaWidgetContents)
        self.checkBox_top_window.setObjectName(u"checkBox_top_window")

        self.verticalLayout_2.addWidget(self.checkBox_top_window)

        self.checkBox_lock_size = QCheckBox(self.scrollAreaWidgetContents)
        self.checkBox_lock_size.setObjectName(u"checkBox_lock_size")

        self.verticalLayout_2.addWidget(self.checkBox_lock_size)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_6.addWidget(self.scrollArea)

        self.stackedWidget.addWidget(self.page)
        self.page_black_list = QWidget()
        self.page_black_list.setObjectName(u"page_black_list")
        self.verticalLayout_8 = QVBoxLayout(self.page_black_list)
        self.verticalLayout_8.setSpacing(3)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(3, 3, 3, 3)
        self.label_8 = QLabel(self.page_black_list)
        self.label_8.setObjectName(u"label_8")

        self.verticalLayout_8.addWidget(self.label_8)

        self.textEdit_black_list = QTextEdit(self.page_black_list)
        self.textEdit_black_list.setObjectName(u"textEdit_black_list")

        self.verticalLayout_8.addWidget(self.textEdit_black_list)

        self.pushButton_return_1 = QPushButton(self.page_black_list)
        self.pushButton_return_1.setObjectName(u"pushButton_return_1")

        self.verticalLayout_8.addWidget(self.pushButton_return_1)

        self.stackedWidget.addWidget(self.page_black_list)
        self.page_white_list = QWidget()
        self.page_white_list.setObjectName(u"page_white_list")
        self.verticalLayout_7 = QVBoxLayout(self.page_white_list)
        self.verticalLayout_7.setSpacing(3)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(3, 3, 3, 3)
        self.label_9 = QLabel(self.page_white_list)
        self.label_9.setObjectName(u"label_9")

        self.verticalLayout_7.addWidget(self.label_9)

        self.textEdit_white_list = QTextEdit(self.page_white_list)
        self.textEdit_white_list.setObjectName(u"textEdit_white_list")

        self.verticalLayout_7.addWidget(self.textEdit_white_list)

        self.pushButton_return_2 = QPushButton(self.page_white_list)
        self.pushButton_return_2.setObjectName(u"pushButton_return_2")

        self.verticalLayout_7.addWidget(self.pushButton_return_2)

        self.stackedWidget.addWidget(self.page_white_list)

        self.verticalLayout.addWidget(self.stackedWidget)


        self.retranslateUi(Form)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
#if QT_CONFIG(tooltip)
        self.radioButton_mode1_test.setToolTip(QCoreApplication.translate("Form", u"\u9010\u4e2a\u6d4b\u8bd5\u5bc6\u7801\u672c\u4e2d\u7684\u5bc6\u7801\uff0c\u76f4\u5230\u68c0\u7d22\u5230\u6b63\u786e\u7684\u5bc6\u7801", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_mode1_test.setText(QCoreApplication.translate("Form", u"\u6d4b\u8bd5\u5bc6\u7801", None))
#if QT_CONFIG(tooltip)
        self.radioButton_mode1_extract.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u6d4b\u8bd5\u5bc6\u7801\u5e76\u89e3\u538b\u5230\u538b\u7f29\u6587\u4ef6\u540c\u76ee\u5f55\u4e0b\uff08\u672a\u6307\u5b9a\u89e3\u538b\u76ee\u5f55\u65f6\uff09</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_mode1_extract.setText(QCoreApplication.translate("Form", u"\u89e3\u538b\u6587\u4ef6", None))
#if QT_CONFIG(tooltip)
        self.radioButton_pre_filter_mode_default.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u9ed8\u8ba4\u5904\u7406\u5168\u90e8\u6587\u4ef6</p><p>\u6ce8\u610f\uff1a\u8be5\u9009\u9879\u4f18\u5148\u4e8e\u201c\u5f3a\u5236\u5904\u7406\u5168\u90e8\u6587\u4ef6\u201d\u9009\u9879</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_pre_filter_mode_default.setText(QCoreApplication.translate("Form", u"\u9ed8\u8ba4\u6a21\u5f0f", None))
#if QT_CONFIG(tooltip)
        self.radioButton_pre_filter_mode_black_list.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u4e0d\u5904\u7406\u9ed1\u540d\u5355\u89c4\u5219\u4e2d\u7684\u6587\u4ef6\uff08\u901a\u8fc7\u6587\u4ef6\u540d\u5224\u65ad\uff09</p><p>\u9ed8\u8ba4\u89c4\u5219\u4e3a\u4ee5zip\u4e3a\u5bb9\u5668\u7684\u5176\u4ed6\u683c\u5f0f\u6587\u4ef6</p><p>\u4f7f\u7528\u6b63\u5219\u7f16\u5199\u9ed1\u540d\u5355\uff0c\u5bf9\u6587\u4ef6\u540d\u8fdb\u884c\u5339\u914d\u5224\u65ad</p><p>\u6ce8\u610f\uff1a\u8be5\u9009\u9879\u4f18\u5148\u4e8e\u201c\u5f3a\u5236\u5904\u7406\u5168\u90e8\u6587\u4ef6\u201d\u9009\u9879</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_pre_filter_mode_black_list.setText(QCoreApplication.translate("Form", u"\u9ed1\u540d\u5355\u6a21\u5f0f", None))
#if QT_CONFIG(tooltip)
        self.toolButton_open_black_list.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u6253\u5f00\u9ed1\u540d\u5355</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.toolButton_open_black_list.setText(QCoreApplication.translate("Form", u"bl", None))
#if QT_CONFIG(tooltip)
        self.radioButton_pre_filter_mode_white_list.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u4ec5\u5904\u7406\u767d\u540d\u5355\u89c4\u5219\u4e2d\u7684\u6587\u4ef6\uff08\u901a\u8fc7\u6587\u4ef6\u540d\u5224\u65ad\uff09</p><p>\u9ed8\u8ba4\u89c4\u5219\u4e3a7-Zip\u652f\u6301\u7684\u538b\u7f29\u6587\u4ef6\u7c7b\u578b\u4ee5\u53ca\u5206\u5377\u538b\u7f29\u6587\u4ef6\u6269\u5c55\u540d</p><p>\u4f7f\u7528\u6b63\u5219\u7f16\u5199\u767d\u540d\u5355\uff0c\u5bf9\u6587\u4ef6\u540d\u8fdb\u884c\u5339\u914d\u5224\u65ad</p><p>\u6ce8\u610f\uff1a\u8be5\u9009\u9879\u4f18\u5148\u4e8e\u201c\u5f3a\u5236\u5904\u7406\u5168\u90e8\u6587\u4ef6\u201d\u9009\u9879</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_pre_filter_mode_white_list.setText(QCoreApplication.translate("Form", u"\u767d\u540d\u5355\u6a21\u5f0f", None))
#if QT_CONFIG(tooltip)
        self.toolButton_open_white_list.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u6253\u5f00\u767d\u540d\u5355</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.toolButton_open_white_list.setText(QCoreApplication.translate("Form", u"wl", None))
#if QT_CONFIG(tooltip)
        self.checkBox_try_unknown_filetype.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u5ffd\u7565\u6587\u4ef6\u7c7b\u578b\uff0c\u5bf9\u6240\u6709\u6587\u4ef6\u8fdb\u884c\u6d4b\u8bd5\u6216\u89e3\u538b\uff08\u8be5\u9009\u9879\u6ede\u540e\u4e8e\u9ed8\u8ba4\u6a21\u5f0f/\u9ed1\u540d\u5355\u6a21\u5f0f/\u767d\u540d\u5355\u6a21\u5f0f\uff09</p><p>\u9002\u7528\u60c5\u51b5\uff1a</p><p>1. \u60f3\u8981\u5904\u7406\u4f2a\u88c5\u4e3a\u5a92\u4f53\u683c\u5f0f\u7684\u538b\u7f29\u6587\u4ef6\u3002</p><p>2. \u4fee\u6539\u8fc7\u6587\u4ef6\u6269\u5c55\u540d\u7684\u538b\u7f29\u6587\u4ef6\u3002</p><p>\u6ce8\u610f\uff1a</p><p>1. \u4e0d\u5efa\u8bae\u5728\u5904\u7406\u6e38\u620f\u6587\u4ef6\u3001\u8f6f\u4ef6\u6587\u4ef6\u7b49\u590d\u6742\u6587\u4ef6\u65f6\u4f7f\u7528</p><p>2. \u542f\u7528\u8be5\u9009\u9879\u8fdb\u884c\u89e3\u538b\u65f6\uff0c\u4ee5 zip \u683c\u5f0f\u4e3a\u5bb9\u5668\u7684\u5176\u4ed6\u7c7b\u578b\u6587\u4ef6\uff08\u5982 doc\u3001xls\u3001exe \u7b49\uff09\u4e5f\u4f1a\u88ab\u89e3\u538b\u3002</p><p>3. \u5224\u65ad\u6587\u4ef6\u7c7b\u578b\u7684\u65b9\u6cd5\u4e3a\u6587\u4ef6\u540d\u8bc6\u522b"
                        "+\u8bfb\u53d6\u6587\u4ef6\u5934\uff0c\u53ef\u80fd\u5b58\u5728\u90e8\u5206\u6587\u4ef6\u7c7b\u578b\u88ab\u8bef\u5224/\u65e0\u6cd5\u5224\u65ad\u7684\u60c5\u51b5\u3002</p><p>4. \u5bf9\u4e8e\u4f2a\u88c5\u4e3a\u5a92\u4f53\u683c\u5f0f\u7684\u538b\u7f29\u6587\u4ef6\uff0c\u53ef\u4ee5\u542f\u7528\u8be5\u9009\u9879\u8fdb\u884c\u5c1d\u8bd5\uff08\u90e8\u5206\u6587\u4ef6\u53ef\u4ee5\u6b63\u5e38\u8fdb\u884c\u6d4b\u8bd5/\u89e3\u538b\uff09\u3002</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_try_unknown_filetype.setText(QCoreApplication.translate("Form", u"\u5f3a\u5236\u5904\u7406\u5168\u90e8\u6587\u4ef6", None))
#if QT_CONFIG(tooltip)
        self.checkBox_read_password_from_filename.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u4ece\u6587\u4ef6\u540d\u4e2d\u8bfb\u53d6\u53ef\u80fd\u5b58\u5728\u7684\u5bc6\u7801\u3002</p><p>\u652f\u6301\u7684\u683c\u5f0f\uff08\u4ee5xxx\u6307\u4ee3\u5bc6\u7801\uff09\uff1a</p><p>1. \u4ee5\u7a7a\u683c\u4e3a\u95f4\u9694\u7684\u4e24\u7aef\u5b57\u7b26\uff1axxx \u6587\u4ef6\u540d/\u6587\u4ef6\u540d xxx</p><p>2. \u4ee5#\u5f00\u5934\uff0c\u7a7a\u683c\u7ed3\u5c3e\u7684\u5b57\u7b26\uff1a#xxx \u6587\u4ef6\u540d</p><p>3. \u4ee5@\u5f00\u5934\uff0c\u7a7a\u683c\u7ed3\u5c3e\u7684\u5b57\u7b26\uff1a@xxx \u6587\u4ef6\u540d</p><p>4. \u5728\u3010\u3011\u3001[]\u3001()\u4e2d\u7684\u5b57\u7b26\uff1a\u3010xxx\u3011\u6587\u4ef6\u540d</p><p>5. \u4ee5&quot;\u5bc6\u7801&quot;\u3001&quot;\u89e3\u538b\u7801&quot;\u3001&quot;\u89e3\u538b\u5bc6\u7801&quot;\u3001&quot;pw&quot;\u3001&quot;PW&quot;\u4ee5\u53ca\u4e0a\u8ff0\u5b57\u7b26\u540e\u5e26&quot;:&quot;\u3001&quot;\uff1a&quot;\u5f00\u5934\uff0c\u7a7a\u683c\u7ed3\u5c3e\u7684\u5b57\u7b26\uff1a\u5bc6\u7801xxx \u6587\u4ef6\u540d/\u89e3\u538b\u5bc6\u7801:xxx \u6587"
                        "\u4ef6\u540d</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_read_password_from_filename.setText(QCoreApplication.translate("Form", u"\u5c1d\u8bd5\u4ece\u6587\u4ef6\u540d\u4e2d\u8bfb\u53d6\u5bc6\u7801", None))
#if QT_CONFIG(tooltip)
        self.checkBox_write_filename_t.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u5982\u679c\u68c0\u7d22\u5230\u6b63\u786e\u7684\u5bc6\u7801\uff0c\u5219\u5c06\u8be5\u5bc6\u7801\u5199\u5165\u6587\u4ef6\u540d\u4e2d</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_write_filename_t.setText(QCoreApplication.translate("Form", u"\u5c06\u5bc6\u7801\u5199\u5165\u6587\u4ef6\u540d", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\u5bc6\u7801\u6587\u672c\u683c\u5f0f:", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u5bc6\u7801\u5de6\u4fa7\u5b57\u7b26:", None))
#if QT_CONFIG(tooltip)
        self.lineEdit_left_word.setToolTip(QCoreApplication.translate("Form", u"\u5199\u5165\u6587\u4ef6\u540d\u65f6\u6dfb\u52a0\u5728\u5de6\u4fa7\u7684\u5b57\u7b26", None))
#endif // QT_CONFIG(tooltip)
        self.label_3.setText(QCoreApplication.translate("Form", u"\u5bc6\u7801\u53f3\u4fa7\u5b57\u7b26:", None))
#if QT_CONFIG(tooltip)
        self.lineEdit_right_word.setToolTip(QCoreApplication.translate("Form", u"\u5199\u5165\u6587\u4ef6\u540d\u65f6\u6dfb\u52a0\u5728\u53f3\u4fa7\u7684\u5b57\u7b26", None))
#endif // QT_CONFIG(tooltip)
        self.label_5.setText(QCoreApplication.translate("Form", u"\u5bc6\u7801\u4f4d\u7f6e:", None))
        self.comboBox_pw_position.setItemText(0, QCoreApplication.translate("Form", u"\u5de6\u7aef", None))
        self.comboBox_pw_position.setItemText(1, QCoreApplication.translate("Form", u"\u53f3\u7aef", None))

#if QT_CONFIG(tooltip)
        self.comboBox_pw_position.setToolTip(QCoreApplication.translate("Form", u"\u5199\u5165\u7684\u4f4d\u7f6e\uff0c\u5199\u5165\u5728\u5de6\u7aef\u6216\u8005\u53f3\u7aef", None))
#endif // QT_CONFIG(tooltip)
        self.label_6.setText(QCoreApplication.translate("Form", u"\u6587\u4ef6\u540d\u9884\u89c8:", None))
        self.label_preview_filename.setText(QCoreApplication.translate("Form", u"\u6587\u4ef6\u540d\u793a\u4f8b", None))
#if QT_CONFIG(tooltip)
        self.radioButton_mode2_smart_extract.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u81ea\u52a8\u5224\u65ad\u6587\u4ef6\u5c42\u7ea7\u7ed3\u6784\u8fdb\u884c\u89e3\u538b\uff0c\u7c7b\u4f3c\u4e8eBandizip\u3002</p><p>\u5982\u679c\u4ec5\u5b58\u5728\u5355\u4e2a\u6587\u4ef6/\u6587\u4ef6\u5939\uff0c\u5219\u76f4\u63a5\u89e3\u538b\uff0c\u5982\u679c\u5b58\u5728\u591a\u4e2a\u6587\u4ef6\u4e14\u65e0\u4e0a\u7ea7\u6587\u4ef6\u5939\uff0c\u5219\u81ea\u52a8\u521b\u5efa\u6587\u4ef6\u5939\u5e76\u89e3\u538b\u5230\u8be5\u6587\u4ef6\u5939\u4e0b\u3002</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_mode2_smart_extract.setText(QCoreApplication.translate("Form", u"\u667a\u80fd\u89e3\u538b", None))
#if QT_CONFIG(tooltip)
        self.radioButton_mode2_direct_extract.setToolTip(QCoreApplication.translate("Form", u"\u4e0d\u5bf9\u6587\u4ef6\u5c42\u7ea7\u7ed3\u6784\u8fdb\u884c\u68c0\u67e5\uff0c\u4e0d\u8fdb\u884c\u5904\u7406\u76f4\u63a5\u89e3\u538b", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_mode2_direct_extract.setText(QCoreApplication.translate("Form", u"\u76f4\u63a5\u89e3\u538b", None))
#if QT_CONFIG(tooltip)
        self.radioButton_mode2_extract_same_folder.setToolTip(QCoreApplication.translate("Form", u"\u89e3\u538b\u5230\u4ee5\u538b\u7f29\u6587\u4ef6\u540d\u547d\u540d\u7684\u6587\u4ef6\u5939\u4e2d", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_mode2_extract_same_folder.setText(QCoreApplication.translate("Form", u"\u89e3\u538b\u5230\u540c\u540d\u76ee\u5f55", None))
#if QT_CONFIG(tooltip)
        self.checkBox_recursive_extract.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u89e3\u538b\u5d4c\u5957\u7684\u538b\u7f29\u6587\u4ef6\uff0c\u76f4\u5230\u89e3\u538b\u7ed3\u679c\u4e2d\u4e0d\u5b58\u5728\u538b\u7f29\u6587\u4ef6\u3002</p><p>\u5b9e\u73b0\u65b9\u6cd5\uff1a\u5bf9\u89e3\u538b\u7684\u7ed3\u679c\u8fdb\u884c\u518d\u4e00\u6b21\u7684\u89e3\u538b\u3002</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_recursive_extract.setText(QCoreApplication.translate("Form", u"\u9012\u5f52\u89e3\u538b\u5d4c\u5957\u538b\u7f29\u5305", None))
#if QT_CONFIG(tooltip)
        self.checkBox_keep_extracted_on_failure.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u5728\u89e3\u538b\u5931\u8d25\u65f6\uff0c\u4fdd\u7559\u5df2\u89e3\u538b\u51fa\u6765\u7684\u6587\u4ef6\uff08\u5373\u4f7f\u6587\u4ef6\u5df2\u635f\u574f\u6216\u7f3a\u5931\uff09\uff0c\u800c\u4e0d\u662f\u76f4\u63a5\u5220\u9664</p><p>\u6ce8\u610f\uff1a\u89e3\u538b\u6587\u4ef6\u4fdd\u5b58\u5728\u4ee5\u201c\u524d\u7f00\u25b2+\u538b\u7f29\u6587\u4ef6\u540d\u201d\u547d\u540d\u7684\u6587\u4ef6\u5939\u4e2d\uff0c\u5254\u9664\u4e86\u7a7a\u6587\u4ef6/\u6587\u4ef6\u5939</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_keep_extracted_on_failure.setText(QCoreApplication.translate("Form", u"\u89e3\u538b\u5931\u8d25\u65f6\u4ecd\u4fdd\u7559\u89e3\u538b\u7ed3\u679c", None))
        self.label_14.setText(QCoreApplication.translate("Form", u" \u89e3\u538b\u6210\u529f\u540e\u7684\u6e90\u6587\u4ef6\u64cd\u4f5c", None))
#if QT_CONFIG(tooltip)
        self.radioButton_delete_origin.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u89e3\u538b\u6210\u529f\u540e\uff0c\u5220\u9664\u538b\u7f29\u6587\u4ef6</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_delete_origin.setText(QCoreApplication.translate("Form", u"\u5220\u9664\u6e90\u6587\u4ef6", None))
#if QT_CONFIG(tooltip)
        self.radioButton_move_origin_file_after_success.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u89e3\u538b\u6210\u529f\u540e\uff0c\u5c06\u538b\u7f29\u6587\u4ef6\u79fb\u52a8\u5230\u6307\u5b9a\u76ee\u5f55</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_move_origin_file_after_success.setText(QCoreApplication.translate("Form", u"\u79fb\u52a8\u5230\u6307\u5b9a\u8def\u5f84", None))
#if QT_CONFIG(tooltip)
        self.radioButton_write_filename_e.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u89e3\u538b\u6210\u529f\u540e\uff0c\u5c06\u5bc6\u7801\u5199\u5165\u6587\u4ef6\u540d\u4e2d</p><p>\u4f4d\u7f6e\u3001\u5b57\u7b26\u7b49\u76f8\u5173\u53c2\u6570\u4f7f\u7528\u201c\u6d4b\u8bd5\u6a21\u5f0f\u201d\u7684\u8bbe\u7f6e\u9879</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_write_filename_e.setText(QCoreApplication.translate("Form", u"\u5c06\u5bc6\u7801\u5199\u5165\u6587\u4ef6\u540d", None))
#if QT_CONFIG(tooltip)
        self.radioButton_insert_char_to_filename_after_success.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u89e3\u538b\u6210\u529f\u540e\uff0c\u5411\u538b\u7f29\u6587\u4ef6\u6587\u4ef6\u540d\u4e2d\u63d2\u5165\u6307\u5b9a\u7684\u5b57\u7b26</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_insert_char_to_filename_after_success.setText(QCoreApplication.translate("Form", u"\u5411\u6587\u4ef6\u540d\u4e2d\u6dfb\u52a0\u6307\u5b9a\u6587\u672c", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"\u5728", None))
        self.comboBox_insert_char_to_filename_after_success_position.setItemText(0, QCoreApplication.translate("Form", u"\u5de6\u7aef", None))
        self.comboBox_insert_char_to_filename_after_success_position.setItemText(1, QCoreApplication.translate("Form", u"\u53f3\u7aef", None))

        self.label_10.setText(QCoreApplication.translate("Form", u"\u6dfb\u52a0", None))
        self.label_15.setText(QCoreApplication.translate("Form", u" \u89e3\u538b\u5931\u8d25\u540e\u7684\u6e90\u6587\u4ef6\u64cd\u4f5c", None))
#if QT_CONFIG(tooltip)
        self.radioButton_move_origin_file_after_failure.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u89e3\u538b\u5931\u8d25\u540e\uff0c\u5c06\u538b\u7f29\u6587\u4ef6\u79fb\u52a8\u5230\u6307\u5b9a\u76ee\u5f55</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_move_origin_file_after_failure.setText(QCoreApplication.translate("Form", u"\u79fb\u52a8\u5230\u6307\u5b9a\u8def\u5f84", None))
#if QT_CONFIG(tooltip)
        self.radioButton_insert_char_to_filename_after_failure.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u89e3\u538b\u5931\u8d25\u540e\uff0c\u5411\u538b\u7f29\u6587\u4ef6\u6587\u4ef6\u540d\u4e2d\u63d2\u5165\u6307\u5b9a\u7684\u5b57\u7b26</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.radioButton_insert_char_to_filename_after_failure.setText(QCoreApplication.translate("Form", u"\u5411\u6587\u4ef6\u540d\u4e2d\u6dfb\u52a0\u6307\u5b9a\u6587\u672c", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"\u5728", None))
        self.comboBox_insert_char_to_filename_after_failure_position.setItemText(0, QCoreApplication.translate("Form", u"\u5de6\u7aef", None))
        self.comboBox_insert_char_to_filename_after_failure_position.setItemText(1, QCoreApplication.translate("Form", u"\u53f3\u7aef", None))

        self.label_13.setText(QCoreApplication.translate("Form", u"\u6dfb\u52a0", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u8986\u76d6\u6a21\u5f0f", None))
        self.comboBox_cover_file.setItemText(0, QCoreApplication.translate("Form", u"\u8986\u76d6\u91cd\u590d\u6587\u4ef6", None))
        self.comboBox_cover_file.setItemText(1, QCoreApplication.translate("Form", u"\u8df3\u8fc7\u91cd\u590d\u6587\u4ef6", None))
        self.comboBox_cover_file.setItemText(2, QCoreApplication.translate("Form", u"\u91cd\u547d\u540d\u65b0\u6587\u4ef6", None))
        self.comboBox_cover_file.setItemText(3, QCoreApplication.translate("Form", u"\u91cd\u547d\u540d\u65e7\u6587\u4ef6", None))

#if QT_CONFIG(tooltip)
        self.comboBox_cover_file.setToolTip(QCoreApplication.translate("Form", u"\u89e3\u538b\u6587\u4ef6\u5b58\u5728\u51b2\u7a81\u65f6\u7684\u5904\u7406\u65b9\u6cd5", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_break_folder.setText(QCoreApplication.translate("Form", u"\u89e3\u6563\u6587\u4ef6\u5939", None))
        self.comboBox_break_folder.setItemText(0, QCoreApplication.translate("Form", u"\u79fb\u52a8\u5230\u9876\u5c42\u76ee\u5f55", None))
        self.comboBox_break_folder.setItemText(1, QCoreApplication.translate("Form", u"\u79fb\u52a8\u5e95\u5c42\u6587\u4ef6\u5939", None))
        self.comboBox_break_folder.setItemText(2, QCoreApplication.translate("Form", u"\u4ec5\u79fb\u52a8\u6587\u4ef6", None))

#if QT_CONFIG(tooltip)
        self.comboBox_break_folder.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u5904\u7406\u591a\u5c42\u7ea7\u7684\u6587\u4ef6\u5939\u7ed3\u6784\uff0c\u7528\u4e8e\u6e05\u7406\u7a7a\u6587\u4ef6\u5939\u3002</p><p>\u79fb\u52a8\u5230\u9876\u5c42\u76ee\u5f55\uff1a\u79fb\u52a8\u6700\u5e95\u5c42\u7684\u9996\u4e2a\u975e\u7a7a\u6587\u4ef6\u5939\u4e0b\u7684\u6587\u4ef6\u5230\u9876\u5c42\u76ee\u5f55\u4e4b\u4e0b\uff08\u4fdd\u6301\u6587\u4ef6\u5c42\u7ea7\u7ed3\u6784\uff0c\u5e76\u5220\u9664\u7a7a\u7684\u8be5\u5e95\u5c42\u6587\u4ef6\u5939\uff09\u3002</p><p>\u79fb\u52a8\u5e95\u5c42\u6587\u4ef6\u5939\uff1a\u79fb\u52a8\u6700\u5e95\u5c42\u7684\u9996\u4e2a\u975e\u7a7a\u6587\u4ef6\u5939\u5230\u9876\u5c42\u76ee\u5f55\u4e4b\u5916\uff08\u5e76\u5220\u9664\u7a7a\u7684\u9876\u5c42\u76ee\u5f55\uff09\u3002</p><p>\u4ec5\u79fb\u52a8\u6587\u4ef6\uff1a\u79fb\u52a8\u6240\u6709\u6587\u4ef6\u5230\u9876\u5c42\u76ee\u5f55\u4e4b\u4e0b\uff08\u5e76\u5220\u9664\u7a7a\u7684\u5b50\u6587\u4ef6\u5939\uff09\u3002</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.checkBox_extract_output_folder.setToolTip(QCoreApplication.translate("Form", u"\u89e3\u538b\u5230\u8be5\u6307\u5b9a\u7684\u6587\u4ef6\u5939\uff0c\u800c\u4e0d\u662f\u6e90\u6587\u4ef6\u7684\u540c\u7ea7\u6587\u4ef6\u5939\u4e2d", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_extract_output_folder.setText(QCoreApplication.translate("Form", u"\u89e3\u538b\u81f3\u6307\u5b9a\u76ee\u5f55", None))
        self.toolButton_choose.setText(QCoreApplication.translate("Form", u"c", None))
        self.toolButton_open.setText(QCoreApplication.translate("Form", u"o", None))
#if QT_CONFIG(tooltip)
        self.checkBox_extract_filter.setToolTip(QCoreApplication.translate("Form", u"\u89e3\u538b\u65f6\u8fc7\u6ee4\u7b26\u5408\u6761\u4ef6\u7684\u6587\u4ef6\uff08\u4e0d\u89e3\u538b\u8be5\u90e8\u5206\u6587\u4ef6\uff09", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_extract_filter.setText(QCoreApplication.translate("Form", u"\u6587\u4ef6\u8fc7\u6ee4\u89c4\u5219", None))
#if QT_CONFIG(tooltip)
        self.plainTextEdit_extract_filter_rule.setToolTip(QCoreApplication.translate("Form", u"<html><head/><body><p>\u89e3\u538b\u65f6\u8fc7\u6ee4\u6389\u7b26\u5408\u89c4\u5219\u7684\u6587\u4ef6\uff0c\u901a\u914d\u7b26\u4e3a*\uff0c\u5982\u65e0\u7279\u6b8a\u9700\u6c42\u5efa\u8bae\u4e0d\u4f7f\u7528\u8be5\u529f\u80fd\u3002</p><p>\u793a\u4f8b\uff1a</p><p>1. \u8fc7\u6ee4\u6307\u5b9a\u6587\u4ef6\u540d\uff1a\u5e7f\u544a.*</p><p>2. \u8fc7\u6ee4\u90e8\u5206\u6587\u4ef6\u540d\uff1a*\u6c49\u5316\u7ec4*.*</p><p>3. \u8fc7\u6ee4\u6307\u5b9a\u6587\u4ef6\u6269\u5c55\u540d\uff1a*.html</p><p>3. \u8fc7\u6ee4\u4e0d\u7a33\u6587\u4ef6\u6269\u5c55\uff1a*.*xls*</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.label_7.setText(QCoreApplication.translate("Form", u"\u81ea\u5b9a\u4e497Zip\u8def\u5f84", None))
        self.toolButton_choose_7zip_path.setText(QCoreApplication.translate("Form", u"c", None))
#if QT_CONFIG(tooltip)
        self.checkBox_top_window.setToolTip(QCoreApplication.translate("Form", u"\u4fdd\u6301\u7a97\u53e3\u5728\u524d\u53f0", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_top_window.setText(QCoreApplication.translate("Form", u"\u7f6e\u9876\u7a0b\u5e8f\u7a97\u53e3", None))
#if QT_CONFIG(tooltip)
        self.checkBox_lock_size.setToolTip(QCoreApplication.translate("Form", u"\u9501\u5b9a\u7a97\u53e3\u5c3a\u5bf8\uff0c\u7981\u6b62\u4fee\u6539", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_lock_size.setText(QCoreApplication.translate("Form", u"\u9501\u5b9a\u7a97\u53e3\u5927\u5c0f", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"\u9ed1\u540d\u5355\u89c4\u5219\n"
"\u6ce8\u610f\uff1a\n"
"\u7f16\u5199\u89c4\u5219\u65f6\u4f7f\u7528\u6b63\u5219\u8868\u8fbe\u5f0f\u3002\n"
"\u4e00\u4e2a\u89c4\u5219\u5360\u4e00\u884c\u3002", None))
        self.pushButton_return_1.setText(QCoreApplication.translate("Form", u"\u8fd4\u56de", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"\u767d\u540d\u5355\u89c4\u5219\n"
"\u6ce8\u610f\uff1a\n"
"\u7f16\u5199\u89c4\u5219\u65f6\u4f7f\u7528\u6b63\u5219\u8868\u8fbe\u5f0f\u3002\n"
"\u4e00\u4e2a\u89c4\u5219\u5360\u4e00\u884c\u3002", None))
        self.pushButton_return_2.setText(QCoreApplication.translate("Form", u"\u8fd4\u56de", None))
    # retranslateUi

