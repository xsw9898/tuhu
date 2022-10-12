# -*- coding: utf-8 -*-
"""
Created on 2022-09-30 11:51:05
---------
@summary:
---------
@author: Administrator
"""
import zlib

import feapder
from feapder.utils import metrics
from feapder.utils.log import log

from items.search_item_item import SearchItemItem


class SearchWordTask(feapder.BatchSpider):

    def start_requests(self, task):
        id, url, apikey = task
        headers = {
            "apikey": apikey
        }
        yield feapder.Request(url, headers=headers, task_id=id)

    def parse(self, request, response):
        searchWord = set()
        decompressor = zlib.decompressobj(-zlib.MAX_WBITS)
        data = decompressor.decompress(response.content[10:])
        csvLines = data.decode('utf-8')
        # print(csvLines)
        for index, line in enumerate(csvLines.split('\n')):
            if index == 0:
                continue
            keyword = line.split(',')[0]
            # print(keyword)
            searchWord.add(keyword)
        log.info(searchWord)
        city_list = [{"Province": "北京市", "ProvinceId": 2, "City": "北京市", "CityId": 2, "District": "北京市", "DistrictId": 2,
             "PinYin": "beijing"}]
        if len(searchWord) == 0:
            log.warning("keyword are empty!")
            metrics.emit_counter("keyword_none", count=1, classify="search_word")
            yield self.update_task_batch(request.task_id, -1)
        else:
            for orderType in [0, 1]:
                for offset in range(1, 4):
                    for city in city_list:
                        Province = city.get('Province')
                        ProvinceId = city.get('ProvinceId')
                        City = city.get('City')
                        CityId = city.get('CityId')
                        District = city.get('District')
                        DistrictId = city.get('DistrictId')
                        PinYin = city.get('PinYin')
                        for target in searchWord:
                            if target != '':
                                item = SearchItemItem()
                                item.orderType = orderType
                                item.target = target
                                item.offset = offset
                                item.Province = Province
                                item.ProvinceId = ProvinceId
                                item.City = City
                                item.CityId = CityId
                                item.District = District
                                item.DistrictId = DistrictId
                                item.PinYin = PinYin
                                yield item
                                log.info('添加关键字成功：' + target)
                            else:
                                log.info('添加关键字去掉空：' + target)
                    metrics.emit_counter("keyword_success", count=1, classify="search_word")
        yield self.update_task_batch(request.task_id, 1)

    def exception_request(self, request, response):
        """
        @summary: 请求或者parser里解析出异常的request
        ---------
        @param request:
        @param response:
        ---------
        @result: request / callback / None (返回值必须可迭代)
        """
        metrics.emit_counter("exception_request", count=1, classify="search_word")
        pass

    def failed_request(self, request, response):
        """
        @summary: 超过最大重试次数的request
        ---------
        @param request:
        ---------
        @result: request / item / callback / None (返回值必须可迭代)
        """
        metrics.emit_counter("failed_request", count=1, classify="search_word")
        yield self.update_task_batch(request.task_id, -1)

if __name__ == "__main__":
    spider = SearchWordTask.to_DebugBatchSpider(
        task_id=1,
        redis_key="tuhu:search_word_task",  # redis中存放任务等信息的根key
        task_table="search_word_task",  # mysql中的任务表
        task_keys=["id", "url", "apikey"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="search_word_task_batch_record",  # mysql中的批次记录表
        batch_name="tuhu_getsearch",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
    )

    #spider.start_monitor_task() # 下发及监控任务
    spider.start() # 采集
