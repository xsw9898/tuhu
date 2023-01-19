#!/usr/bin/python
# coding=utf-8
# sftp上传和下载单个文件上传和下载实现方式
import datetime
import socket
import time
from ftplib import FTP

import paramiko  # 引入包名
import os
import zipfile

import socks
from feapder.utils.log import log


def file2zip(zip_file_name: str, file_name: str):
    # 读取写入方式 ZipFile requires mode 'r', 'w', 'x', or 'a'
    # 压缩方式  ZIP_STORED： 存储； ZIP_DEFLATED： 压缩存储
    with zipfile.ZipFile(zip_file_name, mode='w', compression=zipfile.ZIP_DEFLATED) as zf:
        parent_path, name = os.path.split(file_name)

        # zipfile 内置提供的将文件压缩存储在.zip文件中， arcname即zip文件中存入文件的名称
        # 给予的归档名为 arcname (默认情况下将与 filename 一致，但是不带驱动器盘符并会移除开头的路径分隔符)
        zf.write(file_name, arcname=name)

        # 等价于以下两行代码
        # 切换目录， 直接将文件写入。不切换目录，则会在压缩文件中创建文件的整个路径
        # os.chdir(parent_path)
        # zf.write(name)


def sftp_upload(host, port, username, password, local, upload_remote_folder,
                upload_remote_filename):  # 定义一个类，使用此类需要传入6个参数
    try:
        sock = socks.socksocket()
        sock.set_proxy(
            proxy_type=socks.SOCKS5,
            addr='192.144.159.152',
            port=9080,
            username='xushaowei',
            password='xsw8319691'
        )
        sock.connect((host, port))
        sf = paramiko.Transport(sock)
        sf.connect(username=username, password=password)
        sftp = paramiko.SFTPClient.from_transport(sf)
        try:
            sftp.chdir(upload_remote_folder)  # Test if remote_path exists
        except IOError:
            mkdir_p(sftp, upload_remote_folder)  # Create remote_path
            sftp.chdir(upload_remote_folder)
        log.info(local)
        log.info(upload_remote_folder)
        log.info(upload_remote_filename)
        # sftp.put(local, upload_remote_filename, log.info("upload success."))
    except Exception as e:
        log.info('upload error.', local, e)
    finally:
        if sf is not None:
            sf.close()


def mkdir_p(sftp, remote_directory):
    """Change to this directory, recursively making new folders if needed.
    Returns True if any folders were created."""
    if remote_directory == '/':
        # absolute path so change directory to root
        sftp.chdir('/')
        return
    if remote_directory == '':
        # top-level relative directory must exist
        return
    try:
        sftp.chdir(remote_directory)  # sub-directory exists
    except IOError:
        dirname, basename = os.path.split(remote_directory.rstrip('/'))
        mkdir_p(sftp, dirname)  # make parent directories
        sftp.mkdir(basename)  # sub-directory missing, so created it
        sftp.chdir(basename)
        return True


def sftp_download(host, port, username, password, local, remote):
    sf = paramiko.Transport((host, port))
    sf.connect(username=username, password=password)
    sftp = paramiko.SFTPClient.from_transport(sf)
    try:
        if os.path.isdir(local):  # 判断本地参数是目录还是文件
            for f in sftp.listdir(remote):  # 遍历远程目录
                sftp.get(os.path.join(remote + f), os.path.join(local + f))  # 下载目录中文件
        else:
            sftp.get(remote, local)  # 下载文件
    except Exception:
        log.info('download exception:')
    sf.close()


def upload(upload_local, name):
    # host = 'dts.mininglamp.com'  # 填写远程ftp服务器IP地址
    host = 'dts-nb.mininglamp.com'  # 填写远程ftp服务器IP地址
    port = 2222  # 填写远程ftp服务器端口默认22
    username = 'social_cd'  # 填写远程ftp服务器用户名
    password = '9ada6542fb684146844bab9c4a5be4fc'  # 填写远程ftp服务器密码
    Date_Time = datetime.datetime.now().strftime('%Y%m%d')
    # 舆情 /regulation/20220406/video/bilibili/dataXX.zip
    # 用户： /regulation/20220406/video/bilibili/userXX.zip
    upload_remote_folder = '/regulation/' + str(Date_Time) + '/ec/tuhu.cn'
    upload_remote_filename = name + '.zip'
    log.info('开始上传' + name)
    sftp_upload(host, port, username, password, upload_local,
                upload_remote_folder,
                upload_remote_filename)  # 上传注意，upload_local现在设置的是本地文件名，如果是指成文件夹sftp_upload会把整个文件夹的内容全部上传到服务器端，upload_remote只是的是上传到远程ftp服务器下绝对路径及文件名，如果sftp_upload设置的是目录upload_remote也要设置成目录，
    log.info('上传成功')


if __name__ == '__main__':
    Date_Time = datetime.datetime.now().strftime('%Y%m%d')
    RESULTS_DIR = 'regulation/' + Date_Time + '/ec/tuhu.cn'
    for i in range(1, 16):
        f1 = f'{RESULTS_DIR}/data_{i}.json'
        f2 = f'{RESULTS_DIR}/data_{i}.zip'
        if os.path.exists(f1):
            file2zip(f2, f1)
    for i in range(1, 16):
        f3 = f'data_{i}'
        f2 = f'{RESULTS_DIR}/data_{i}.zip'
        if os.path.exists(f2):
            upload(f2, f3)

    # Date_Time = datetime.datetime.now().strftime('%Y%m%d')
    # for i in range(1,30):
    #     f1=f'./jsondata/data_{Date_Time}_{i}.json'
    #     f2=f'./jsondata/data_{Date_Time}_{i}.zip'
    #     if os.path.exists(f1):
    #         file2zip(f2,f1)
    # for i in range(1,30):
    #     f3=f'data_{Date_Time}_{i}'
    #     f2=f'./jsondata/data_{Date_Time}_{i}.zip'
    #     if os.path.exists(f2):
    #         upload(f2, f3)
    #
    #
    #
    # #user
    # for i in range(1,30):
    #     f1=f'./jsondata/user_{Date_Time}_{i}.json'
    #     f2=f'./jsondata/user_{Date_Time}_{i}.zip'
    #     if os.path.exists(f1):
    #         file2zip(f2,f1)
    # for i in range(1,30):
    #     f3=f'user_{Date_Time}_{i}'
    #     f2=f'./jsondata/user_{Date_Time}_{i}.zip'
    #     if os.path.exists(f2):
    #         upload(f2, f3)
    #
    #  #推送7天前视频
    # aa=(datetime.datetime.now() - datetime.timedelta(days=8)).date()
    # print("7days"+str(aa))
    # Date_Time=datetime.datetime.strftime(aa,'%Y%m%d')
    # for i in range(1,30):
    #     f1=f'./jsondata/data_{Date_Time}_{i}.json'
    #     f2=f'./jsondata/data_{Date_Time}_{i}.zip'
    #     if os.path.exists(f1):
    #         file2zip(f2,f1)
    # for i in range(1,30):
    #     f3=f'data_{Date_Time}_{i}'
    #     f2=f'./jsondata/data_{Date_Time}_{i}.zip'
    #     if os.path.exists(f2):
    #         upload(f2, f3)


