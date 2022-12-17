# -*- coding: utf-8 -*-
"""
Created on 2022-09-30 11:48:56
---------
@summary: 爬虫入口
---------
@author: Administrator
"""

from feapder import ArgumentParser

import get_data
from spiders import *

def crawl_SearchWord(args):
    """
    获取关键词爬虫
    """
    spider = search_word_task.SearchWordTask(
        redis_key="tuhu:search_word_task",  # redis中存放任务等信息的根key
        task_table="search_word_task",  # mysql中的任务表
        task_keys=["id", "url", "apikey"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="search_word_task_batch_record",  # mysql中的批次记录表
        batch_name="tuhu_getsearch",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
    )

    if args == 1:
        spider.start_monitor_task()
    elif args == 2:
        spider.start()
    elif args == 3:
        spider.init_task()

def crawl_SendSearch(args):
    """
    产品详情爬虫
    """
    spider = send_search_task.SendSearchTask(
        redis_key="tuhu:search_item_task",  # redis中存放任务等信息的根key
        task_table="search_item",  # mysql中的任务表
        task_keys=["id", "target", "offset", "orderType", "Province", "ProvinceId", "City", "CityId"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="search_item_task_batch_record",  # mysql中的批次记录表
        batch_name="关键词搜索",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
        related_batch_record='search_word_task_batch_record'
    )

    if args == 1:
        spider.start_monitor_task()
    elif args == 2:
        spider.start()
    elif args == 3:
        spider.init_task()

def crawl_ShopName(args):
    """
    获取商铺名称爬虫
    """
    spider = shop_name_task.ShopNameTask(
        redis_key="tuhu:shop_name_task",  # redis中存放任务等信息的根key
        task_table="shop_name_task",  # mysql中的任务表
        task_keys=["id", "productId", "itemId", "city", "cityId", "brand", "province", "ProvinceId"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="shop_name_task_batch_record",  # mysql中的批次记录表
        batch_name="shop_name",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
        related_batch_record='search_item_task_batch_record'
    )

    if args == 1:
        spider.start_monitor_task()
    elif args == 2:
        spider.start()
    elif args == 3:
        spider.init_task()

def crawl_ProductSpecifications(args):
    """
    获取产品规格爬虫
    """
    spider = product_specifications_task.ProductSpecificationsTask(
        redis_key="tuhu:product_specifications_task",  # redis中存放任务等信息的根key
        task_table="product_specifications_task",  # mysql中的任务表
        task_keys=["id", "productId", "itemId"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="product_specifications_task_batch_record",  # mysql中的批次记录表
        batch_name="get_product_specifications",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
        related_batch_record='search_item_task_batch_record'
    )

    if args == 1:
        spider.start_monitor_task()
    elif args == 2:
        spider.start()
    elif args == 3:
        spider.init_task()

def crawl_CommentWord(args):
    """
    获取用户评价
    """
    spider = comment_word_task.CommentWordTask(
        redis_key="tuhu:comment_word_task",  # redis中存放任务等信息的根key
        task_table="comment_word_task",  # mysql中的任务表
        task_keys=["id", "productId", "page"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="comment_word_task_batch_record",  # mysql中的批次记录表
        batch_name="comment_word_task",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
        related_batch_record='shop_name_task_batch_record'
    )

    if args == 1:
        spider.start_monitor_task()
    elif args == 2:
        spider.start()
    elif args == 3:
        spider.init_task()

def crawl_secedata(args):
    """
    保存数据
    """
    spider = get_data.SeveData(
        redis_key="tuhu:seve_data",  # redis中存放任务等信息的根key
        task_table="seve_data_state_task",  # mysql中的任务表
        batch_record_table="seve_data_batch_record",  # mysql中的批次记录表
        batch_name="保存数据",  # 批次名字
        batch_interval=1,  # 批次时间 天为单位 若为小时 可写 1 / 24
        task_keys=["id", "update_time"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        related_batch_record="comment_word_task_batch_record"
    )

    if args == 1:
        spider.start_monitor_task()
    elif args == 2:
        spider.start()
    elif args == 3:
        spider.init_task()


if __name__ == "__main__":
    parser = ArgumentParser(description="途虎爬虫")

    parser.add_argument(
        "--crawl_SearchWord",
        type=int,
        nargs=1,
        help="关键词种子怕爬虫",
        choices=[1, 2, 3],
        function=crawl_SearchWord,
    )

    parser.add_argument(
        "--crawl_SendSearch",
        type=int,
        nargs=1,
        help="产品详情爬虫",
        choices=[1, 2, 3],
        function=crawl_SendSearch,
    )

    parser.add_argument(
        "--crawl_ShopName",
        type=int,
        nargs=1,
        help="商品店铺爬虫",
        choices=[1, 2, 3],
        function=crawl_ShopName,
    )

    parser.add_argument(
        "--crawl_ProductSpecifications",
        type=int,
        nargs=1,
        help="产品规格爬虫",
        choices=[1, 2, 3],
        function=crawl_ProductSpecifications,
    )

    parser.add_argument(
        "--crawl_CommentWord",
        type=int,
        nargs=1,
        help="评论爬虫",
        choices=[1, 2, 3],
        function=crawl_CommentWord,
    )

    parser.add_argument(
        "--crawl_secedata",
        type=int,
        nargs=1,
        help="保存上传爬虫",
        choices=[1, 2, 3],
        function=crawl_secedata,
    )

    parser.start()

    # main.py作为爬虫启动的统一入口，提供命令行的方式启动多个爬虫，若只有一个爬虫，可不编写main.py
    # 将上面的xxx修改为自己实际的爬虫名
    # 查看运行命令 python main.py --help
    # AirSpider与Spider爬虫运行方式 python main.py --crawl_xxx
    # BatchSpider运行方式
    # 1. 下发任务：python main.py --crawl_xxx 1
    # 2. 采集：python main.py --crawl_xxx 2
    # 3. 重置任务：python main.py --crawl_xxx 3

