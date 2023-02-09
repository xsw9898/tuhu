# -*- coding: utf-8 -*-
"""
Created on 2022-09-30 18:37:35
---------
@summary:
---------
@author: Administrator
"""
import json
import traceback

import feapder
from feapder.db.mysqldb import MysqlDB
from feapder.utils import metrics
from feapder.utils.log import log


class ProductSpecificationsTask(feapder.BatchSpider):

    def init_task(self):
        pass

    def start_requests(self, task):
        id, productId, itemId =task
        url = 'https://cl-gateway.tuhu.cn/cl-tire-site/tireDetail/getTireSpecification'
        yield feapder.Request(url, task_id=id, productId=productId, itemId=itemId)

    def download_midware(self, request):
        request.headers = {
            "accept": "application/json",
            "user-agent": "Dalvik/2.1.0 (Linux; U; Android 8.1.0; Pixel Build/OPM4.171019.021.P1) tuhuAndroid 6.11.1",
            "mid": "2YzBKWSvYDgJ3",
            "authorization": "Bearer null",
            "api_level": "2",
            "channel": "Android",
            "deviceid": "8ce082ec-f04c-3a95-9ec0-a9923c4da6cf",
            "version": "6.11.1",
            "authtype": "oauth",
            "versioncode": "252",
            "refer": "/tire/item/comments",
            "pv": "/tire/item",
            "metadata": "",
            "channeltype": "android",
            "source": "_SEM-smss00-pinpaici",
            "distinct_id": "1be13031fd890ed1",
            "content-type": "application/json",
            "content-length": "26",
            "accept-encoding": "gzip"
        }
        data1 = {"pid": str(request.itemId)}
        request.data = json.dumps(data1)
        return request

    def parse(self, request, response):
        if response.status_code != 200:
            log.warning(request.itemId + 'not 200! status:' + str(response.status))
            metrics.emit_counter("response_status_not_200", count=1, classify="product_specifications_word")
            return False
        if response is None:
            log.error("response is None! " + request.url)
            metrics.emit_counter("response_is_none", count=1, classify="product_specifications_word")
            yield self.update_task_batch(request.task_id, -1)
            return False
        if response.json['code'] != 10000:
            log.error("status code not 10000! " + response.text)
            log.error("status code not 10000! " + request.url)
            metrics.emit_counter("shop_name_is_request_not 10000", count=1, classify="product_specifications_word")
            yield self.update_task_batch(request.task_id, -1)
            return False
        try:
            properties = response.json.get('data').get('properties')
            db = MysqlDB()
            table = 'product_item'
            data = {'object_prooductBranchPrpos': properties}
            condition = f"itemId = '{request.itemId}' AND kw_productID = '{request.productId}'"
            db.update_smart(table, data, condition)
            yield self.update_task_batch(request.task_id, 1)
        except Exception as e:
            log.error(traceback.format_exc())
            metrics.emit_counter("price_Parse_Exception", count=1, classify="product_specifications_word")
            log.error(e)
            raise e

    def exception_request(self, request, response):
        """
        @summary: 请求或者parser里解析出异常的request
        ---------
        @param request:
        @param response:
        ---------
        @result: request / callback / None (返回值必须可迭代)
        """
        metrics.emit_counter("exception_request", count=1, classify="product_specifications_word")
        pass

    def failed_request(self, request, response):
        """
        @summary: 超过最大重试次数的request
        ---------
        @param request:
        ---------
        @result: request / item / callback / None (返回值必须可迭代)
        """
        metrics.emit_counter("failed_request", count=1, classify="product_specifications_word")
        yield self.update_task_batch(request.task_id, -1)

if __name__ == "__main__":
    spider = ProductSpecificationsTask.to_DebugBatchSpider(
        task_id=87509,
        redis_key="tuhu:product_specifications_task",  # redis中存放任务等信息的根key
        task_table="product_specifications_task",  # mysql中的任务表
        task_keys=["id", "productId", "itemId"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="product_specifications_task_batch_record",  # mysql中的批次记录表
        batch_name="get_product_specifications",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
    )

    #spider.start_monitor_task() # 下发及监控任务
    spider.start() # 采集
