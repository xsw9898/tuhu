# -*- coding: utf-8 -*-
"""
Created on 2022-10-10 18:12:12
---------
@summary:
---------
@author: Administrator
"""
import datetime
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import feapder
import requests
from feapder.db.mysqldb import MysqlDB
from feapder.utils.log import log


class FileDataSend(feapder.AirSpider):

    def start_requests(self):
        global content
        sender = 'xushaowei_98@163.com'  # 发件人的地址
        password = 'WDXGMIPDQSQTPDQB'  # 此处是我们刚刚在邮箱中获取的授权码
        receivers = '383812679@qq.com'  # 邮件接受方邮箱地址，可以配置多个，实现群发，注意这里要是字符串

        Date_Time = datetime.datetime.now().strftime("%Y-%m-%d")
        sql = f"SELECT FileName, FileLines, FileSize, FileFormat, batch_date FROM file_state WHERE batch_date = '{Date_Time}'"
        db = MysqlDB()
        datas = db.find(sql, to_json=True)
        datafiles = ''
        for data in datas:
            datafile = f"tuhu文件名:{data.get('FileName')}, 文件总行数:{data.get('FileLines')}, 文件大小:{data.get('FileSize')}, 文件格式：{data.get('FileFormat')}, 文件时间：{data.get('batch_date')}"
            datafiles = "".join((datafiles, datafile))
            datafiles = "".join((datafiles, "\n\n"))
            # datafiles.append(datafile)
        # len_list = [len(x) for x in datafiles]
        # center_num = max(len_list) + 30
        # file_data = ''
        # for i in datafiles:
        #     print(i.center(center_num, "~"))
        #     file_data = file_data + '\n' +i.center(center_num, "~")
        # print(file_data)
        # 邮件内容设置
        content = MIMEText(datafiles)
        msg = MIMEMultipart('related')
        msg.attach(content)
        msg['Subject'] = '数据文件情况'

        # 发件人信息
        msg['From'] = sender

        # 收件人信息
        msg['To'] = receivers

        # 通过授权码,登录邮箱,并发送邮件
        try:
            server = smtplib.SMTP('smtp.163.com')  # 配置163邮箱的smtp服务器地址
            server.login(sender, password)
            server.sendmail(msg['From'], msg['To'].split(','), msg.as_string())
            log.info('发送成功')
            server.quit()

        except smtplib.SMTPException as e:
            log.error('error', e)

        token = 'cc22518dfeb84894934218cf7903e73f'  # 在pushplus网站中可以找到
        title = '数据文件情况'  # 改成你要的标题内容
        content = datafiles  # 改成你要的正文内容
        url = 'http://www.pushplus.plus/send/'
        data = {
            "token": token,
            "title": title,
            "content": content,
            "topic": "file_data_inter"
        }
        body = json.dumps(data).encode(encoding='utf-8')
        headers = {'Content-Type': 'application/json'}
        # requests.post(url, data=data)

        yield feapder.Request(url, data=body, headers=headers)

    def parse(self, request, response):
        data = response.json
        log.info(data.get('msg'))




if __name__ == "__main__":
    # spider = FileDataSend(
    #     redis_key="tuhu:file_data_send",  # redis中存放任务等信息的根key
    # )
    FileDataSend().start()