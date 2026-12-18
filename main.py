"""OnlyUnzip 程序入口：解析命令行参数、保证单实例运行并启动界面。

单实例方案基于 Qt 的 QLocalServer/QLocalSocket：
主实例监听一个本地套接字；后续实例把命令行路径通过套接字发给主实例后自行退出，
由主实例把路径交给界面处理。这样"拖到 exe 上"启动的第二个进程不会创建窗口，
也能把任务真正转发给正在运行的实例。
"""

from __future__ import annotations

import json
import os
import sys
from collections.abc import Sequence
from typing import cast

from PySide6.QtCore import QTimer
from PySide6.QtGui import QFont
from PySide6.QtNetwork import QLocalServer, QLocalSocket
from PySide6.QtWidgets import QApplication, QMessageBox

from components import window
from components.page_about.viewer import VERSION

APP_NAME = 'OnlyUnzip'
APP_TITLE = f'{APP_NAME} {VERSION}'
SERVER_NAME = APP_NAME  # 本地套接字名称，唯一标识运行中的实例

# 转发参数时各阶段的超时（毫秒）：先连接、再写入、最后等待对端确认读取
CONNECT_TIMEOUT_MS = 2000
WRITE_DELAY_MS = 100
FORWARD_WAIT_MS = 1500
SOCKET_READ_CHUNK = 64 * 1024


def parse_cmd_paths(argv: Sequence[str] | None = None) -> list[str]:
    """把命令行参数解析为绝对路径；相对路径基于启动时的 cwd。"""
    args = list(sys.argv[1:] if argv is None else argv)
    cwd = os.getcwd()  # 必须在切换工作目录前取值
    return [os.path.normpath(os.path.join(cwd, arg)) for arg in args]


def set_working_directory_to_exe_path() -> None:
    """切换工作目录到程序所在目录，避免拖入/命令行启动时资源路径出错。"""
    exe_path = os.path.abspath(sys.argv[0] or sys.executable)
    exe_dir = os.path.dirname(exe_path)
    if exe_dir:
        os.chdir(exe_dir)


def _encode_paths(paths: Sequence[str]) -> bytes:
    """把路径列表编码为 UTF-8 JSON 字节串。"""
    return json.dumps(list(paths), ensure_ascii=False).encode('utf-8')


def _decode_paths(data: bytes) -> list[str]:
    """把套接字收到的字节串解码为路径列表；无效数据返回空列表。"""
    try:
        result = json.loads(data.decode('utf-8'))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return []
    if not isinstance(result, list) or not all(isinstance(item, str) for item in result):
        return []
    return result


def forward_paths_to_running_instance(paths: Sequence[str]) -> bool:
    """把路径转发给已运行的主实例。返回是否成功连接并提交。

    本函数运行在"第二个实例"进程中，只创建 QApplication 应用对象（不构造任何窗口/ presenter），
    这样既驱动了 socket 事件循环，又避免了原方案在无 GUI 事件循环时构造 QWidget 的崩溃。
    注意：Qt 进程只能有一个应用实例，必须全程用 QApplication，
    否则后续 load_app 里 QApplication.instance() 拿到的会是 QCoreApplication 而没有 setStyle。
    """
    app = QApplication.instance() or QApplication([])
    payload = _encode_paths(paths)
    socket = QLocalSocket()
    state = {'connected': False, 'done': False}

    def on_connected() -> None:
        state['connected'] = True
        socket.write(payload)
        socket.flush()

    def finish() -> None:
        state['done'] = True
        app.quit()

    socket.connected.connect(on_connected)
    # 对端读取后主动断开，datagram 已写入即可视为提交成功
    socket.disconnected.connect(finish)
    socket.errorOccurred.connect(lambda _=None: finish())
    socket.connectToServer(SERVER_NAME)

    # 驱动事件循环：留出连接与写入时间，再给对端读取/断开的时间
    QTimer.singleShot(WRITE_DELAY_MS, lambda: socket.state() == QLocalSocket.ConnectedState and socket.flush())
    QTimer.singleShot(FORWARD_WAIT_MS, finish)
    app.exec()

    socket.deleteLater()
    return state['connected']


def _start_instance_server(presenter) -> QLocalServer | None:
    """启动本地套接字服务，接收后续实例转发来的路径。"""
    # 清理上次异常退出可能残留的套接字
    QLocalServer.removeServer(SERVER_NAME)
    server = QLocalServer()
    if not server.listen(SERVER_NAME):
        print(f'启动单实例服务失败：{server.errorString()}')
        return None

    def on_new_connection() -> None:
        client = server.nextPendingConnection()
        if client is None:
            return
        # 连接建立时数据可能已到达（readyRead 信号会漏发），故立即尝试读取一次，
        # 同时监听 readyRead 以接收稍后到达的数据
        _read_forwarded_paths(client, presenter)
        client.readyRead.connect(lambda: _read_forwarded_paths(client, presenter))

    server.newConnection.connect(on_new_connection)
    return server


def _read_forwarded_paths(client: QLocalSocket, presenter) -> None:
    """从套接字读取路径并交给界面；读到数据才转发，避免空请求。"""
    chunks: list[bytes] = []
    while client.bytesAvailable() > 0:
        chunk = client.read(min(client.bytesAvailable(), SOCKET_READ_CHUNK))
        if not chunk:
            break
        chunks.append(bytes(chunk))
    if not chunks:
        return
    paths = _decode_paths(b''.join(chunks))
    if paths:
        presenter.accept_paths_from_cmd(paths)


def load_app(paths: Sequence[str] | None = None) -> None:
    """创建界面并进入事件循环。"""
    app = cast(QApplication, QApplication.instance() or QApplication([]))
    app.setStyle('Fusion')
    app.setFont(QFont('Microsoft YaHei', 10))

    presenter = window.get_presenter()
    presenter.set_default_app_title(APP_TITLE)
    presenter.viewer.show()
    if paths:
        presenter.accept_paths_from_cmd(list(paths))

    # 服务需保持引用直到事件循环结束
    server = _start_instance_server(presenter)
    app.exec()
    if server is not None:
        server.close()
        QLocalServer.removeServer(SERVER_NAME)


def show_dup_info() -> None:
    """提示已有实例运行并退出当前进程。"""
    _app = QApplication.instance() or QApplication([])  # 保持应用对象存活
    messagebox = QMessageBox()
    messagebox.setText(f'{APP_NAME}已经运行了一个实例，请勿重复运行。')
    messagebox.exec()
    sys.exit(1)


def main(argv: Sequence[str] | None = None) -> int:
    """解析参数 -> 切换工作目录 -> 单实例检查 -> 启动或转发。"""
    paths = parse_cmd_paths(argv)
    set_working_directory_to_exe_path()

    # 已有实例运行：转发路径后退出当前进程，不再创建任何窗口
    if paths:
        if forward_paths_to_running_instance(paths):
            return 0
    # 没有路径参数时，仅凭连接判断是否有实例并给出提示
    elif _is_instance_running():
        show_dup_info()

    load_app(paths)
    return 0


def _is_instance_running() -> bool:
    """检测是否已有主实例在监听本地套接字。"""
    app = QApplication.instance() or QApplication([])
    socket = QLocalSocket()
    socket.connectToServer(SERVER_NAME)
    waited = socket.waitForConnected(CONNECT_TIMEOUT_MS)
    if waited:
        socket.disconnectFromServer()
        return True
    return False


if __name__ == '__main__':
    sys.exit(main())
