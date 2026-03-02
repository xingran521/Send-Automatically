# !/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    : 自动发信息0.2.py
@version : 1.0
@Time    : 2026/01/01 18:16:30
@Author  : cxr
@Desc    : None
'''

# 导入库
import time,pyautogui,pyperclip,win32gui,keyboard

# 自动发送消息
class Automatically_send_messages():
    """自动发送消息
    """
    def __init__(self, wingui_name="", content_txt="", for_Frequency=10):
        """变量类

        Args:
            wingui_name (str, optional): 窗口标题名称. Defaults to "".
            content_txt (str, optional): 要发送的东西. Defaults to "".
            for_Frequency (int, optional): 循环发送的次数. Defaults to 10.
        """
        # 窗口句柄
        self.hwnd = win32gui.FindWindow(None, wingui_name)
        # 获取窗口左上角坐标和右下角坐标
        self.left, self.top, self.right, self.bottom = win32gui.GetWindowRect(self.hwnd)
        # 发送的文字
        self.content = content_txt
        # 循环发送的次数
        self.Frequency = for_Frequency

    # kook的自动发送
    def kook(self, cs):
        try:
            print("正在发送.....")
            # 计数
            n= 0
            for line in list(self.content.split("\n"))*self.Frequency:
                if line:
                    n = n+1
                    print("当前第几次发送："+str(n))
                    # 鼠标点击并定位到聊天窗口
                    pyautogui.click(self.left+600, self.bottom-55)
                    # 复制该行
                    pyperclip.copy(line)
                    # 粘贴，mac电脑则把ctrl换成command
                    pyautogui.hotkey("ctrl","v")
                    # 发送
                    pyautogui.typewrite("\n")
                    # 每次发完间隔(kook慢速发送是30秒，多一秒是因为kook有0.1的延迟误差)
                    time.sleep(31)
        # 退出
        except KeyboardInterrupt:
            print('退出....')
    
    # 主函数
    def main(self):
        # 输出坐标信息
        print('窗口左上角坐标：({}, {})'.format(self.left, self.top))
        print('窗口右下角坐标：({}, {})'.format(self.right, self.bottom))
        print('按下空格运行')
        try:
            # 等三秒
            # time.sleep(3)
            # 按下空格运行self.kook()
            keyboard.on_press_key('space', self.kook)
            # 保持运行
            keyboard.wait()
        except:
            print("退出")
        

if __name__ == '__main__':
    # 窗口名称
    wingui = 'kook'
    for_Frequency = 100
    # 发送的文字
    # content_txt = """ 我极品唐人号有需要的来，帮出黑屋，帮带装备,或一起做赤霄任务(自带门票) https://kook.vip/QCcajo  """
    content_txt = """ 极品唐人号有需要的来，帮出黑屋，帮带装备,或一起做赤霄任务(自带门票) https://kook.vip/nhjqgr  """
    # 调用自动发送消息
    Automatically_send_messages(wingui, content_txt, for_Frequency).main()
