# -*- coding: utf-8 -*-
"""
Created on 2022-09-30 19:09:08
---------
@summary:
---------
@author: Administrator
"""
import datetime
import time
import traceback

import feapder
from feapder.utils import metrics
from feapder.utils.log import log

from items.commentdata_item_item import CommentdataItemItem
from items.seve_data_state_task_item import SeveDataStateTaskItem


class CommentWordTask(feapder.BatchSpider):


    def init_task(self):
        pass

    def start_requests(self, task):
        id, productId, page =task
        url = f'''https://api.tuhu.cn/Comment/GetProductComments?commentType=0&pageNumber={page}&productId={productId}'''
        yield feapder.Request(url, task_id=id, productId=productId, pageNumber=page)

    def download_midware(self, request):
        request.headers = {
                # "user-agent": "Dalvik/2.1.0 (Linux; U; Android 8.1.0; Pixel Build/OPM4.171019.021.P1) tuhuAndroid 6.11.1",
                # "authorization": "Bearer null",
                # "api_level": "1",
                # "versionnumber": "6.11.1",
                # "versioncode": "252",
                # "refer": "/tire/item/comments/list",
                # "pv": "/tire/item/comments",
                # "metadata": "",
                # "channeltype": "android",
                # "accept-encoding": "gzip"
                "Host": "api.tuhu.cn"
            }
        return request

    def parse(self, request, response):
        if response.status_code != 200:
            log.warning(request.target + 'not 200! status:' + str(response.status))
            metrics.emit_counter("response_status_not_200", count=1, classify="comment_word")
            return False
        if response is None:
            log.error("response is None! " + request.url)
            metrics.emit_counter("response_is_none", count=1, classify="comment_word")
            yield self.update_task_batch(request.task_id, -1)
            return False
        if response.json['Code'] != 1:
            log.error("status code not 1! " + response.text)
            log.error("status code not 1! " + request.url)
            metrics.emit_counter("anti_crawler", count=1, classify="comment_word")
            yield self.update_task_batch(request.task_id, -1)
            return False
        try:
            data = response.json.get('Data')
            if data is None:
                log.info("data is None! productid:" + str(request.productId) + " pageNumber:" + str(request.pageNumber))
                metrics.emit_counter("data_is_NO_data", count=1, classify="comment_word")
                yield self.update_task_batch(request.task_id, -1)
                return False
            if data == []:
                log.info("data is NO DATA! productid:" + str(request.productId) + " pageNumber:" + str(request.pageNumber))
                metrics.emit_counter("data_is_NO_data", count=1, classify="comment_word")
                yield self.update_task_batch(request.task_id, 1)
                return False
            else:
                for commentdata in data:
                    commentdata_item = CommentdataItemItem()
                    commentdata_item.kw_nickName = commentdata.get('UserName')
                    commentdata_item.productId = request.productId
                    commentdata_item.date_publishedAt = commentdata.get('CommentTime')
                    commentdata_item.kw_cid = request.productId + str("|") + commentdata.get('CommentTime') + str("|") + commentdata.get('UserName')
                    commentdata_item.long_score = commentdata.get('CommentRate')
                    commentdata_item.text_content = commentdata.get('CommentContent')
                    commentdata_item.text_referenceStoreName = commentdata.get('InstallShop')
                    commentdata_item.kw_images = commentdata.get('CommentImages')
                    commentdata_item.bool_isAppendComment = commentdata.get('HasTempProductComment')
                    commentdata_item.bool_isComment = True
                    commentdata_item.long_commentCount = commentdata.get('ReplyCount')
                    commentdata_item.long_likeCount = commentdata.get('VoteCount')
                    commentdata_item.kw_boughtTime = commentdata.get('OrderTime')
                    commentdata_item.kw_boughtCarType = commentdata.get('CarTypeDes')
                    commentdata_item.batch_date = self.batch_date
                    yield commentdata_item
            yield self.update_task_batch(request.task_id, 1)
        except Exception as e:
            log.error(traceback.format_exc())
            metrics.emit_counter("price_Parse_Exception", count=1, classify="comment_word")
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
        metrics.emit_counter("exception_request", count=1, classify="comment_word")
        pass

    def failed_request(self, request, response):
        """
        @summary: 超过最大重试次数的request
        ---------
        @param request:
        ---------
        @result: request / item / callback / None (返回值必须可迭代)
        """
        metrics.emit_counter("failed_request", count=1, classify="comment_word")
        yield self.update_task_batch(request.task_id, -1)

if __name__ == "__main__":
    spider = CommentWordTask.to_DebugBatchSpider(
        task_id=145463,
        redis_key="tuhu:comment_word_task",  # redis中存放任务等信息的根key
        task_table="comment_word_task",  # mysql中的任务表
        task_keys=["id", "productId", "page"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="comment_word_task_batch_record",  # mysql中的批次记录表
        batch_name="comment_word_task",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
    )

    #spider.start_monitor_task() # 下发及监控任务
    spider.start() # 采集
