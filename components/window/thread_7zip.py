import os
import shutil
import time
import traceback

import lzytools
import lzytools_archive
from PySide6.QtCore import QThread

from common import function_move, function_file, function_filename, function_7zip
from common.class_7zip import Result7zip, ModelCoverFile, ModelExtract, ModelBreakFolder, Position, \
    TYPES_MODEL_EXTRACT, TYPES_MODEL_BREAK_FOLDER
from common.class_file_info import FileInfo, FileInfoList
from common.class_setting import ModelSetting
from components.window.window_signals import WindowSignals


class TemplateThread(WindowSignals, QThread):
    """子线程模板"""

    def __init__(self):
        super().__init__()
        self.fileinfo_task: FileInfoList = None  # 待处理的文件信息类清单
        self.passwords = list()  # 密码清单
        self.is_stop_task = False  # 是否终止任务

        # 设置项
        self.setting = ModelSetting()
        # 通用项
        self.is_read_password_from_filename: bool = False  # 是否从文件名中读取密码
        # 测试模式
        self.is_write_filename_t: bool = False  # 成功后将正确密码写入文件名
        self.write_left_part_t: str = ''
        self.write_right_part_t: str = ''
        self.write_position_t = Position.Left()
        # 解压模式
        self.cover_model: str = ''  # 解压冲突时的文件覆盖模式
        self.is_extract_to_folder: bool = False  # 是否解压到指定文件夹
        self.extract_output_path: str = ''
        self.is_filter: bool = False  # 是否过滤解压出的文件
        self.filter_rules: list = []
        self.extract_model: TYPES_MODEL_EXTRACT = None  # 解压模式
        self.is_break_folder: bool = False  # 解压后是否解散结果文件夹
        self.break_folder_model: TYPES_MODEL_BREAK_FOLDER = None
        self.is_keep_extracted_on_failure: bool = False  # 解压失败时是否保留解压结果
        self.process_file_after_extract_success: bool = True  # 解压成功后的处理
        self.is_delete_file: bool = False  # 成功后删除源文件
        self.is_move_origin_file_after_success: bool = False  # 成功后移动到指定路径
        self.path_move_origin_file_after_success: str = ''
        self.is_write_password_to_filename_e: bool = False  # 成功后将正确密码写入文件名
        self.write_left_part_e: str = ''
        self.write_right_part_e: str = ''
        self.write_position_e = Position.Left()
        self.is_insert_char_after_success: bool = False  # 成功后向文件名中添加指定文本
        self.char_insert_after_success: str = ''
        self.position_insert_char_after_success = Position.Left()
        self.process_file_after_extract_failure: bool = True  # 解压失败后的处理
        self.is_move_origin_file_after_failure: bool = False  # 失败后移动到指定路径
        self.path_move_origin_file_after_failure: str = ''
        self.is_insert_char_after_failure: bool = False  # 失败后向文件名中添加指定文本
        self.char_insert_after_failure: str = ''
        self.position_insert_char_after_failure = Position.Left()

    def set_task(self, task: FileInfoList):
        """设置任务清单"""
        print('设置任务清单')
        self.fileinfo_task = task

    def set_passwords(self, passwords: list):
        """设置密码清单"""
        print('设置密码清单')
        self.passwords = passwords.copy()

        # 强制插入虚拟密码到列表首位
        if function_7zip.FAKE_PASSWORD in self.passwords:
            self.passwords.remove(function_7zip.FAKE_PASSWORD)
        self.passwords.insert(0, function_7zip.FAKE_PASSWORD)

    def stop_task(self):
        """终止任务"""
        self.is_stop_task = True

    def emit_password_progress(self, index: int, password: str):
        """发送当前密码的进度信息"""
        self.SignalPwIndex.emit(index)
        self.SignalCurrentPw.emit(password)

    def load_setting(self):
        """加载设置项"""
        # 通用项
        self.is_read_password_from_filename = self.setting.get_read_password_from_filename_is_enable()
        # 测试模式
        self.is_write_filename_t = self.setting.get_write_filename_is_enable()
        self.write_left_part_t = self.setting.get_write_filename_left_word()
        self.write_right_part_t = self.setting.get_write_filename_right_word()
        self.write_position_t = self.setting.get_write_filename_position()
        # 解压模式
        self.cover_model = self.setting.get_model_cover()
        self.is_extract_to_folder = self.setting.get_extract_output_folder_is_enable()
        self.extract_output_path = self.setting.get_extract_output_folder_path()
        self.is_filter = self.setting.get_extract_filter_is_enable()
        self.filter_rules = self.setting.get_extract_filter_rules()
        self.extract_model = self.setting.get_model_extract()
        self.is_break_folder = self.setting.get_break_folder_is_enable()
        self.break_folder_model = self.setting.get_break_folder_model()
        self.is_keep_extracted_on_failure = self.setting.get_keep_extracted_on_failure_is_enable()
        self.is_delete_file = self.setting.get_delete_file_is_enable()
        self.is_move_origin_file_after_success = self.setting.get_move_origin_file_after_success_is_enable()
        self.path_move_origin_file_after_success = self.setting.get_move_origin_file_after_success_path()
        self.is_write_password_to_filename_e = self.setting.get_write_filename_after_extract_success_is_enable()
        self.write_left_part_e = self.setting.get_write_filename_left_word()
        self.write_right_part_e = self.setting.get_write_filename_right_word()
        self.write_position_e = self.setting.get_write_filename_position()
        self.is_insert_char_after_success = self.setting.get_insert_char_to_filename_after_success_is_enable()
        self.char_insert_after_success = self.setting.get_insert_char_to_filename_after_success_char()
        self.position_insert_char_after_success = self.setting.get_insert_char_to_filename_after_success_position()
        self.is_move_origin_file_after_failure = self.setting.get_move_origin_file_after_failure_is_enable()
        self.path_move_origin_file_after_failure = self.setting.get_move_origin_file_after_failure_path()
        self.is_insert_char_after_failure = self.setting.get_insert_char_to_filename_after_failure_is_enable()
        self.char_insert_after_failure = self.setting.get_insert_char_to_filename_after_failure_char()
        self.position_insert_char_after_failure = self.setting.get_insert_char_to_filename_after_failure_position()

    def _write_to_filename(self, file_info: FileInfo, password: str):
        """将密码写入文件名，位置和字符沿用测试模式的设置项"""
        # 如果密码为虚拟密码，则不进行写入
        if password == function_7zip.FAKE_PASSWORD:
            return
        # 组合密码部分
        position = self.write_position_t
        left_part = self.write_left_part_t
        right_part = self.write_right_part_t
        if isinstance(position, Position.Left) and not right_part:  # 防止密码与文件名之间没有间隔符号
            right_part = ' '
        elif isinstance(position, Position.Right) and not left_part:
            left_part = ' '
        pw_part = f'{left_part}{password}{right_part}'

        # 需要重命名的文件列表（写入文件名时，如果是分卷压缩文件组，则写入组中所有的文件）
        if file_info.related_files:
            files_need_to_change = list(file_info.related_files)
        else:
            files_need_to_change = [file_info.filepath]

        # 执行重命名
        for file in files_need_to_change:
            if not os.path.exists(file):
                continue

            dirpath = os.path.dirname(file)
            filename = os.path.basename(file)
            filetitle = lzytools_archive.get_filetitle(filename)
            extension = filename.replace(filetitle, '', 1)
            # 组合新的文件名
            if isinstance(position, Position.Left):
                new_filename = f'{pw_part}{filetitle}{extension}'
            elif isinstance(position, Position.Right):
                new_filename = f'{filetitle}{pw_part}{extension}'
            else:
                raise Exception('位置参数错误')

            if new_filename == filename:
                continue
            new_filepath = os.path.join(dirpath, new_filename)
            if os.path.exists(new_filepath):
                filetitle_new, extension_new = os.path.splitext(new_filename)
                new_filename = lzytools.file.create_nodup_filename_standard_digital_suffix(
                    filetitle=filetitle_new,
                    check_dirpath=dirpath,
                    filename_extension=extension_new
                )
                new_filepath = os.path.join(dirpath, new_filename)
            os.rename(file, new_filepath)

    def _run_command_l_with_fake_password(self, file: str):
        """使用虚拟密码进行 l 指令测试，根据返回结果决定后续指令的使用
        :return:True，可以使用l指令进行测试
               False，不能使用l指令进行测试
               Result7zip类，测试出错，返回错误结果"""
        self.StepInfo.emit('压缩文件完整性测试...')
        _7ZIP_PATH = function_7zip.get_7zip_path()
        test_result = function_7zip.process_7zip_l(_7ZIP_PATH, file, function_7zip.FAKE_PASSWORD)

        # Success 表示不信任 l 指令结果；WrongPassword 表示可以继续用 l 指令
        if isinstance(test_result, Result7zip.Success):
            return False
        if isinstance(test_result, Result7zip.WrongPassword):
            return True

        # 其他致命错误直接返回，终止后续操作
        fatal_results = (Result7zip.WrongFiletype, Result7zip.FileCorruption, Result7zip.Skip,
                         Result7zip.Warning, Result7zip.MissingVolume, Result7zip.UnknownError,
                         Result7zip.ErrorCommand, Result7zip.NotEnoughMemory, Result7zip.UserStopped)
        if isinstance(test_result, fatal_results):
            return test_result
        return False

    def _insert_used_pw(self, password: str):
        """插入本次使用过的密码到密码列表中"""
        if password == function_7zip.FAKE_PASSWORD:
            return
        if password in self.passwords:
            self.passwords.remove(password)
        self.passwords.insert(1, password)

    def _handle_run_exception(self, file_info: FileInfo, error: Exception):
        """处理子线程运行中的未捕获异常，记录错误结果并输出异常信息"""
        traceback.print_exc()
        if file_info is None:
            return
        file_info.set_7zip_result(Result7zip.UnknownError(f'{type(error).__name__}: {error}'))
        self.SignalResult.emit(file_info)


class ThreadTest(TemplateThread):
    """测试子线程"""

    def __init__(self):
        super().__init__()

    def run(self):
        print('执行测试子线程')
        self.is_stop_task = False
        self.SignalStart.emit()
        self.SignalPwCount.emit(len(self.passwords))
        self.SignalTaskCount.emit(self.fileinfo_task.count())

        current_file_info = None
        try:
            for index, file_info in enumerate(self.fileinfo_task.get_file_infos(), start=1):
                if self.is_stop_task:
                    break

                current_file_info = file_info
                self.SignalTaskIndex.emit(index)
                file_info: FileInfo
                file_first = file_info.filepath
                self.SignalCurrentFile.emit(file_first)
                print('当前处理的文件：', file_first)
                test_result = self.test_file(file_first, self.passwords)

                # 如果结果为成功，则进行进一步操作
                if isinstance(test_result, Result7zip.Success):
                    # 将本次使用过的密码插入到密码列表中
                    self._insert_used_pw(test_result.password)
                    # 是否将密码写入文件名
                    if self.is_write_filename_t:
                        right_password = test_result.password
                        self._write_to_filename(file_info, right_password)

                # 将结果写入文件信息类，并发送信号
                file_info.set_7zip_result(test_result)
                if isinstance(test_result, Result7zip.Success):
                    file_info.set_password(test_result.password)

                self.SignalResult.emit(file_info)
                current_file_info = None
        except Exception as error:
            self._handle_run_exception(current_file_info, error)
        finally:
            # 结束后发送结束信号，避免异常时界面停留在处理中
            self.SignalFinish.emit(self.fileinfo_task)

    def test_passwords(self, filepath: str, passwords: list, command: str, inside_path: str):
        """用指定的 7zip 命令逐个测试密码，返回第一个非密码错误的结果"""
        final_result = Result7zip.WrongPassword()
        _7ZIP_PATH = function_7zip.get_7zip_path()
        for index, password in enumerate(passwords, start=1):
            if self.is_stop_task:
                break
            self.emit_password_progress(index, password)
            if command == 'l':
                final_result = function_7zip.process_7zip_l(_7ZIP_PATH, filepath, password, inside_path)
            else:
                final_result = function_7zip.process_7zip_t(_7ZIP_PATH, filepath, password, inside_path)
            if not isinstance(final_result, Result7zip.WrongPassword):
                break
        return final_result

    def test_file(self, filepath: str, passwords: list):
        """测试指定文件"""
        if not os.path.exists(filepath):
            return Result7zip.Skip()

        # 根据选项提取文件名中可能存在的密码
        if self.is_read_password_from_filename:
            filetitle = lzytools_archive.get_filetitle(os.path.basename(filepath))
            pws_filename = function_filename.read_password_from_filename(filetitle)
            for password in pws_filename:
                if password and password not in passwords:
                    passwords.append(password)

        # 先用虚拟密码测试一次，l 指令比 t 指令快，能用 l 指令就优先使用
        fake_result = self._run_command_l_with_fake_password(filepath)
        # 提取内部最小的文件路径，只测试其中一个文件可以加快速度
        smallest_file_path_inside = function_7zip.get_smallest_file_in_archive(filepath)
        print(f"最小文件 {smallest_file_path_inside}")

        if fake_result is True:
            print('使用l指令进行密码测试')
            final_result = self.test_passwords(filepath, passwords, 'l', smallest_file_path_inside)
        elif fake_result is False:
            print('使用t指令进行密码测试')
            final_result = self.test_passwords(filepath, passwords, 't', smallest_file_path_inside)
        else:
            print('虚拟密码测试检测出文件存在问题，不进行后续测试')
            final_result = fake_result
        return final_result


class ThreadExtract(TemplateThread):
    """解压子线程"""

    def __init__(self):
        super().__init__()
        self.last_temp_folder = ''  # 上一个任务的临时文件夹，用于判断是否删除临时文件夹

    def run(self):
        print('执行解压子线程')
        self.is_stop_task = False
        self.SignalStart.emit()
        self.SignalPwCount.emit(len(self.passwords))
        self.SignalTaskCount.emit(self.fileinfo_task.count())

        current_file_info = None
        try:
            for index, file_info in enumerate(self.fileinfo_task.get_file_infos(), start=1):
                if self.is_stop_task:
                    break

                current_file_info = file_info
                self.SignalTaskIndex.emit(index)
                file_info: FileInfo
                file_first = file_info.filepath
                self.SignalCurrentFile.emit(file_first)
                print('当前处理的文件：', file_first)

                # 判断是否需要创建/删除临时文件夹
                if self.is_extract_to_folder and self.extract_output_path:
                    part_extract_to = self.extract_output_path
                else:
                    part_extract_to = os.path.dirname(file_first)
                guess_temp_folder = function_7zip.get_temp_dirpath(part_extract_to)
                if self.last_temp_folder and self.last_temp_folder.lower() != guess_temp_folder.lower():
                    self.delete_empty_temp_folder(self.last_temp_folder)
                else:
                    self.clear_empty_temp_folder(self.last_temp_folder)
                self.last_temp_folder = guess_temp_folder

                # 执行解压
                extract_result, extract_path = self.extract_file(file_first, self.passwords)

                # 根据选项处理源文件
                file_info = self.fileinfo_task.get_file_info(file_first)
                related_files = file_info.related_files
                # 解压成功后的处理
                if self.process_file_after_extract_success and isinstance(extract_result, Result7zip.Success):
                    # 成功后删除源文件
                    if self.is_delete_file:
                        for i in related_files:
                            lzytools.file.delete(i, send_to_trash=True)
                    # 成功后移动到指定路径
                    if self.is_move_origin_file_after_success:
                        self.move_origin_files(related_files, self.path_move_origin_file_after_success)
                    # 成功后将正确密码写入文件名
                    if self.is_write_password_to_filename_e:
                        self._write_to_filename(file_info, extract_result.password)
                    # 成功后向文件名中添加指定文本
                    if self.is_insert_char_after_success:
                        self.insert_char_to_filename(related_files, self.char_insert_after_success,
                                                     self.position_insert_char_after_success)

                # 解压失败后的处理
                if self.process_file_after_extract_failure and not isinstance(extract_result, Result7zip.Success):
                    # 失败后移动到指定路径
                    if self.is_move_origin_file_after_failure:
                        self.move_origin_files(related_files, self.path_move_origin_file_after_failure)
                    # 失败后向文件名中添加指定文本
                    if self.is_insert_char_after_failure:
                        self.insert_char_to_filename(related_files, self.char_insert_after_failure,
                                                     self.position_insert_char_after_failure)

                # 将结果写入文件信息类，并发送信号
                file_info.set_7zip_result(extract_result)
                if isinstance(extract_result, Result7zip.Success):
                    file_info.set_password(extract_result.password)
                    file_info.set_extract_path(extract_path)
                    # 将本次使用过的密码插入到密码列表中
                    self._insert_used_pw(extract_result.password)

                self.SignalResult.emit(file_info)
                current_file_info = None
        except Exception as error:
            self._handle_run_exception(current_file_info, error)
        finally:
            try:
                # 结束后删除最后一个临时文件夹
                self.delete_empty_temp_folder(self.last_temp_folder)
                self.last_temp_folder = ''
            finally:
                # 结束后发送结束信号，避免异常时界面停留在处理中
                self.SignalFinish.emit(self.fileinfo_task)

    def insert_char_to_filename(self, files: list, char: str, position):
        """向文件名添加指定文本，分卷压缩文件组会一起处理"""
        if not char:
            return

        for file in files:
            if not os.path.exists(file):
                continue

            dirpath = os.path.dirname(file)
            filename = os.path.basename(file)
            filetitle = lzytools_archive.get_filetitle(filename)
            extension = filename.replace(filetitle, '', 1)
            if isinstance(position, Position.Left):
                new_filename = f'{char}{filetitle}{extension}'
            elif isinstance(position, Position.Right):
                new_filename = f'{filetitle}{char}{extension}'
            else:
                raise Exception('位置参数错误')

            if new_filename == filename:
                continue
            new_filepath = os.path.join(dirpath, new_filename)
            if os.path.exists(new_filepath):
                filetitle_new, extension_new = os.path.splitext(new_filename)
                new_filename = lzytools.file.create_nodup_filename_standard_digital_suffix(
                    filetitle=filetitle_new,
                    check_dirpath=dirpath,
                    filename_extension=extension_new
                )
                new_filepath = os.path.join(dirpath, new_filename)
            os.rename(file, new_filepath)

    def move_origin_files(self, files: list, target_dirpath: str):
        """将源文件移动到指定目录，分卷压缩文件组会一起移动"""
        print('移动')
        if not target_dirpath:
            return

        target_dirpath = os.path.normpath(target_dirpath)
        if not os.path.exists(target_dirpath):
            os.makedirs(target_dirpath, exist_ok=True)
        if not os.path.isdir(target_dirpath):
            return

        files_need_move = [file for file in files if os.path.exists(file)]
        function_file.move_file_to_folder(files_need_move, target_dirpath)

    def delete_empty_temp_folder(self, folder: str):
        """删除临时文件夹（文件夹为空时）"""
        if folder and os.path.exists(folder) and not lzytools.file.get_size(folder):
            lzytools.file.delete(folder)

    def clear_empty_temp_folder(self, folder: str):
        """清空临时文件夹（文件夹为空时）"""
        if folder and os.path.exists(folder) and not lzytools.file.get_size(folder):
            lzytools.file.clear(folder)

    def extract_file(self, filepath: str, passwords: list):
        # 仅处理存在的文件
        if not os.path.exists(filepath):
            return Result7zip.Skip(), None

        # 根据选项是否提取文件名中可能存在的密码
        if self.is_read_password_from_filename:
            _filetitle = lzytools_archive.get_filetitle(os.path.basename(filepath))
            pws_filename = function_filename.read_password_from_filename(_filetitle)
            for _pw in pws_filename:
                if _pw not in passwords:
                    passwords.append(_pw)

        # 先测试一次虚拟密码，根据测试结果选择使用的指令
        print('解压模式 执行一次虚拟密码测试')
        fake_result = self._run_command_l_with_fake_password(filepath)
        if fake_result is True:  # 可以使用l指令进行后续测试
            print('使用l指令进行密码测试，并在找到密码后进行解压')
            final_result, extract_path = self.extract_after_test_l(filepath, passwords)
        elif fake_result is False:  # 不使用lt指令，直接使用x指令尝试解压
            print('直接使用x指令尝试解压')
            final_result, extract_path = self.extract_with_test_x(filepath, passwords)
        else:  # 压缩文件存在致命错误，不进行后续操作
            print('虚拟密码测试检测出文件存在问题，不进行后续测试')
            final_result = fake_result
            extract_path = None

        # 解压失败时，根据设置保留已解出的文件（用户主动终止时不保留）
        if not isinstance(final_result, Result7zip.Success) and not self.is_stop_task:
            if self.is_keep_extracted_on_failure:
                self.keep_extracted_on_failure(filepath)

        return final_result, extract_path

    def extract_after_test_l(self, filepath: str, passwords: list):
        """使用l命令进行测试，并在搜索到正确密码后执行解压操作，返回最终结果类"""
        # 提取内部最小的文件路径，l或t可以仅测试其中一个文件，以加快速度
        self.StepInfo.emit('压缩文件完整性测试...')
        smallest_file_path_inside = function_7zip.get_smallest_file_in_archive(filepath)
        # 先测试，找到密码后再解压
        final_result = None  # 最终结果
        extract_path = None  # 如果成功处理，则为解压后最终的路径
        for index_pw, pw in enumerate(passwords, start=1):
            if self.is_stop_task:
                break

            self.emit_password_progress(index_pw, pw)
            _7ZIP_PATH = function_7zip.get_7zip_path()
            final_result = function_7zip.process_7zip_l(_7ZIP_PATH, filepath, pw,
                                                        smallest_file_path_inside)
            # 搜索到正确密码后解压；遇到其他报错则直接中断
            if isinstance(final_result, Result7zip.Success):
                final_result, extract_path = self.extract(filepath, pw)
                break
            if not isinstance(final_result, Result7zip.WrongPassword):
                break

        return final_result, extract_path

    def extract_with_test_x(self, filepath: str, passwords: list):
        """使用x指令进行密码测试，并返回最终结果类"""
        # 进行一次特殊处理，有些内部文件名未加密的压缩文件，在使用x命令测试时会遍历所有文件，而不是仅检查其中的一部分文件，在这种情况下使用t命令的速度更快
        # 所以先用虚拟密码和t指令测试一次，计算其耗时，再和后续的x指令耗时相比较，如果t指令耗时较短则使用t指令进行后续测试
        start_time = time.time()
        self.StepInfo.emit('压缩文件完整性测试...')
        _7ZIP_PATH = function_7zip.get_7zip_path()
        final_result = function_7zip.process_7zip_t(_7ZIP_PATH, filepath, function_7zip.FAKE_PASSWORD)
        runtime_t = time.time() - start_time  # t命令的耗时

        is_continue_with_t = False  # 如果t命令耗时更短则使用t指令进行后续操作
        extract_path = None  # 如果成功处理，则为解压后最终的路径
        # 使用x命令解压
        for index_pw, pw in enumerate(passwords, start=1):
            if self.is_stop_task:
                break

            if is_continue_with_t:
                break

            self.emit_password_progress(index_pw, pw)
            start_time = time.time()
            final_result, extract_path = self.extract(filepath, pw)
            runtime_x = time.time() - start_time  # x命令的耗时
            # 成功或其他报错都退出循环，仅密码错误时继续搜索
            if not isinstance(final_result, Result7zip.WrongPassword):
                break

            # 对比耗时，使用耗时更短的指令
            if runtime_t < runtime_x:
                is_continue_with_t = True

        # 切换为t指令
        if is_continue_with_t:
            for index_pw, pw in enumerate(passwords, start=1):
                if self.is_stop_task:
                    break

                self.emit_password_progress(index_pw, pw)
                _7ZIP_PATH = function_7zip.get_7zip_path()
                final_result = function_7zip.process_7zip_t(_7ZIP_PATH, filepath, pw)
                # 搜索到正确密码后解压；遇到其他报错则直接中断
                if isinstance(final_result, Result7zip.Success):
                    final_result, extract_path = self.extract(filepath, pw)
                    break
                if not isinstance(final_result, Result7zip.WrongPassword):
                    break

        return final_result, extract_path

    def get_cover_part(self):
        """获取解压命令使用的覆盖参数"""
        if isinstance(self.cover_model, str):
            return self.cover_model
        cover_models = (ModelCoverFile.RenameOld, ModelCoverFile.RenameNew,
                        ModelCoverFile.Skip, ModelCoverFile.Overwrite)
        if isinstance(self.cover_model, cover_models):
            return self.cover_model.switch
        raise Exception('覆盖模式参数错误')

    def move_extracted_files(self, temp_folder: str, parent_folder: str, filename_origin: str):
        """根据解压模式把临时文件夹中的内容移动到目标位置"""
        if isinstance(self.extract_model, ModelExtract.Smart):
            return function_move.move_to_smart(temp_folder, parent_folder, dirname_=filename_origin)
        if isinstance(self.extract_model, ModelExtract.SameFolder):
            _filename = lzytools_archive.get_filetitle(filename_origin)
            return function_move.move_to_same_dirname(temp_folder, parent_folder, dirname_=_filename)
        if isinstance(self.extract_model, ModelExtract.Direct):
            return function_move.move_to_no_deal(temp_folder, parent_folder)
        return None

    def break_result_folder(self, extract_path):
        """按设置解散解压得到的文件夹"""
        if not self.is_break_folder:
            return extract_path
        self.StepInfo.emit('解压完成，解散文件夹中...')
        if not os.path.isdir(extract_path):
            return extract_path
        if isinstance(self.break_folder_model, ModelBreakFolder.MoveToTop):
            return function_file.break_folder_top(extract_path)
        if isinstance(self.break_folder_model, ModelBreakFolder.MoveBottom):
            return function_file.break_folder_bottom(extract_path)
        if isinstance(self.break_folder_model, ModelBreakFolder.MoveFiles):
            return function_file.break_folder_files(extract_path)
        return extract_path

    def _get_part_extract_to(self, filepath: str) -> str:
        """获取实际使用的解压输出目录"""
        if self.is_extract_to_folder and self.extract_output_path:
            return self.extract_output_path
        return os.path.dirname(filepath)

    def keep_extracted_on_failure(self, filepath: str):
        """解压失败时，删除空文件/空文件夹后将已解出的内容保存到“▲压缩文件名”文件夹"""
        part_extract_to = self._get_part_extract_to(filepath)
        temp_folder = function_7zip.get_temp_dirpath(part_extract_to)
        if not os.path.isdir(temp_folder):
            return None

        self.StepInfo.emit('解压失败，保留解压结果中...')
        self._delete_empty_files_and_folders(temp_folder)
        if not os.listdir(temp_folder):
            lzytools.file.delete(temp_folder, send_to_trash=False)
            return None

        parent_folder = os.path.dirname(temp_folder)
        filename_origin = lzytools_archive.get_filetitle(os.path.basename(filepath))
        dirname = f'▲{filename_origin}'
        if lzytools.file.is_dup_filename(dirname, parent_folder):
            dirname = lzytools.file.create_nodup_filename_standard_digital_suffix(
                filetitle=dirname, check_dirpath=parent_folder)
        target_folder = os.path.normpath(os.path.join(parent_folder, dirname))
        entries = os.listdir(temp_folder)
        only_named_folder = None
        if len(entries) == 1:
            only_path = os.path.join(temp_folder, entries[0])
            if os.path.isdir(only_path) and entries[0].lower() == filename_origin.lower():
                only_named_folder = only_path
        try:
            if only_named_folder:
                # 解压结果只有一个与压缩文件同名的文件夹，直接为该文件夹添加前缀
                self._move_temp_folder(only_named_folder, target_folder)
                self._delete_empty_folder(temp_folder)
            else:
                # 存在多个文件/文件夹（或单个不同名内容），新建前缀文件夹统一存放
                self._move_temp_folder(temp_folder, target_folder)
        except OSError as error:
            print('保留解压结果失败：', error)
            traceback.print_exc()
            return None
        print('解压失败，已保留解压结果：', target_folder)
        return target_folder

    def _move_temp_folder(self, temp_folder: str, target_folder: str):
        """把临时文件夹移动到目标路径，失败时重试并回退为逐个移动子项"""
        last_error = None
        for _ in range(3):
            try:
                os.rename(temp_folder, target_folder)
                return
            except PermissionError as error:
                last_error = error
                time.sleep(0.2)

        # 目录整体重命名被占用时，逐个移动内部文件/文件夹
        os.makedirs(target_folder, exist_ok=True)
        for name in os.listdir(temp_folder):
            source = os.path.join(temp_folder, name)
            target = os.path.join(target_folder, name)
            self._move_path_with_retry(source, target)
        for _ in range(3):
            try:
                if os.path.isdir(temp_folder) and not os.listdir(temp_folder):
                    os.rmdir(temp_folder)
                return
            except OSError as error:
                last_error = error
                time.sleep(0.2)
        if last_error is not None:
            raise last_error

    @staticmethod
    def _move_path_with_retry(source: str, target: str):
        """移动单个文件/文件夹，遇到占用时重试"""
        last_error = None
        for _ in range(3):
            try:
                shutil.move(source, target)
                return
            except PermissionError as error:
                last_error = error
                time.sleep(0.2)
        raise last_error

    @staticmethod
    def _delete_empty_folder(folder: str):
        """删除指定的空文件夹，失败时重试"""
        for _ in range(3):
            try:
                if os.path.isdir(folder) and not os.listdir(folder):
                    os.rmdir(folder)
                return
            except OSError:
                time.sleep(0.2)

    @staticmethod
    def _delete_empty_files_and_folders(folder: str):
        """删除文件夹中的空文件与空文件夹（由内向外处理）"""
        for root, dirnames, filenames in os.walk(folder, topdown=False):
            for filename in filenames:
                filepath = os.path.join(root, filename)
                try:
                    if os.path.isfile(filepath) and os.path.getsize(filepath) == 0:
                        os.remove(filepath)
                except OSError:
                    pass
            for dirname in dirnames:
                dirpath = os.path.join(root, dirname)
                try:
                    if os.path.isdir(dirpath) and not os.listdir(dirpath):
                        os.rmdir(dirpath)
                except OSError:
                    pass

    def extract(self, file, password):
        """解压操作"""
        part_cover = self.get_cover_part()

        if self.is_extract_to_folder and self.extract_output_path:
            part_extract_to = self.extract_output_path
        else:
            part_extract_to = os.path.dirname(file)

        if self.is_filter and self.filter_rules:
            filter_rule = self.filter_rules
        else:
            filter_rule = []

        _7ZIP_PATH = function_7zip.get_7zip_path()
        result_7zip = function_7zip.progress_7zip_x_with_temp_folder(_7ZIP_PATH, file, password,
                                                                     cover_model=part_cover,
                                                                     output_folder=part_extract_to,
                                                                     filter_rule=filter_rule)

        if not isinstance(result_7zip, Result7zip.Success):
            # 用户主动终止时，删除整个临时文件夹（不论是否为空）
            if self.is_stop_task:
                guess_temp_folder = function_7zip.get_temp_dirpath(part_extract_to)
                if os.path.exists(guess_temp_folder):
                    lzytools.file.delete(guess_temp_folder)
            return result_7zip, None

        filename_origin = lzytools_archive.get_filetitle(os.path.basename(file))
        self.StepInfo.emit('解压完成，移出临时文件夹中...')
        temp_folder = function_7zip.get_temp_dirpath(part_extract_to)
        parent_folder = os.path.dirname(temp_folder)
        extract_path = self.move_extracted_files(temp_folder, parent_folder, filename_origin)
        extract_path = self.break_result_folder(extract_path)

        print("处理文件:", file, "处理结果", result_7zip, "解压路径", extract_path)
        return result_7zip, extract_path
