# -*- coding: utf-8 -*-
"""
Created on 2022-09-30 13:00:58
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

from items.comment_word_task_item import CommentWordTaskItem
from items.product_item_item import ProductItemItem
from items.product_specifications_task_item import ProductSpecificationsTaskItem
from items.shop_name_task_item import ShopNameTaskItem

db = MysqlDB()
product_id_listall = set()

class SendSearchTask(feapder.BatchSpider):

    def init_task(self):
        pass

    def start_requests(self, task):
        id, target, offset, orderType, Province, ProvinceId, City, CityId =task
        # url = 'https://mkt-gateway.tuhu.cn/mlp-product-search-api/search/api/domain'
        # 20230209
        url = 'https://mkt-gateway.tuhu.cn/mlp-product-search-api/search/api/newDomain'
        yield feapder.Request(url, task_id=id, target=target, offset=offset, orderType=orderType, Province=Province, ProvinceId=ProvinceId, City=City, CityId=CityId)

    def download_midware(self, request):
        # request.headers = {
        #                 "accept": "application/json",
        #                 "authtype": "oauth",
        #                 "user-agent": "Dalvik/2.1.0 (Linux; U; Android 8.1.0; Pixel Build/OPM4.171019.021.P1) tuhuAndroid 6.11.1",
        #                 # "mid": "2YzBKWSvYDgJ3",
        #                 "authorization": "Bearer null",
        #                 "api_level": "2",
        #                 "channel": "_SEM-smss00-pinpaici",
        #                 # "deviceid": "8ce082ec-f04c-3a95-9ec0-a9923c4da6cf",
        #                 "versionnumber": "6.11.1",
        #                 "versioncode": "252",
        #                 "refer": "/home",
        #                 "pv": "/search",
        #                 "metadata": "",
        #                 "channeltype": "android",
        #                 "source": "_SEM-smss00-pinpaici",
        #                 # "black_box": "eyJvcyI6ImFuZHJvaWQiLCJ2ZXJzaW9uIjoiMy4zLjQiLCJwYWNrYWdlcyI6ImNuLlR1SHUuYW5kcm9pZComNi4xMS4xIiwicHJvZmlsZV90aW1lIjo1NiwiaW50ZXJ2YWxfdGltZSI6NCwidG9rZW5faWQiOiJqQmhmeG0xMWo0cVhMS1wvRU5qUDRDWFRaelwvY1lRNzRHaUpJMEZiVHR6SHQ0M3RvWCs0SXgyUlhxNjB0aFhEbzRTY3p0QW5yUE5YcVwvdHlYMG1VUUowZz09In0=",
        #                 # "fingerprint": "4oJl2oIwIcFkZHJl0WQ8LCJsZXJp0WzkI9e8MoupL9M8LCJmYWNhYW3b2oIwIcNkLbRrSHUkYWva2czfZCecN8unMSunI8m82HJlZcbiZVzq0WrbI9etNom80WvqZXJsYWn53GbjZSIwMom83GzhZWv50WQ8O8JgQc7c4GqnMWeq2V7MSrmlRUvgUDRDWVmlOGjm0V3K1TRNZUmv2FZZZb7pZCjr4UVqQXNUZVNX3c7BMpBIQ9FR1X3IRc7a0tVDSUjZSW3F2Wfr4bFm0qrBPTq85Q==",
        #                 # "distinct_id": "1be13031fd890ed1",
        #                 "content-type": "application/json",
        #                 "content-length": "310",
        #                 "accept-encoding": "gzip"
        #             }
        # data = {"orderType": request.orderType, "originalSearch": "false", "searchWord": request.target,
        #         "filters": {"Category": "", "MaxPrice": "99999", "MinPrice": "0"},
        #         "page": {"offset": request.offset},
        #         "locateInfo": {"cityName": str(request.City), "lng": "", "cityId": str(request.CityId),
        #                        "provinceName": str(request.Province), "provinceId": str(request.ProvinceId),
        #                        "lat": ""},
        #         "sourceContext": {"adChannel": "APP"}, "queryId": ""}
        # 20230209
        request.headers = {
            "Accept": "application/json",
            "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; ONEPLUS A5000 Build/PQ3A.190801.002) tuhuAndroid 6.38.5",
            "mid": "3HL2PIXH75PeH",
            "Authorization": "Bearer e469d07ef06b4a9ea987a727438436df",
            "api_level": "2",
            "distinct_id": "6fb04782-2a2d-492f-9e2a-ab6f2363b15e",
            "channel": "Android",
            "deviceId": "6cf6601f-8fc1-34fe-94ca-288ca925876c",
            "version": "6.38.5",
            "authType": "oauth",
            "blackBox": "eyJvcyI6ImFuZHJvaWQiLCJ2ZXJzaW9uIjoiMy4zLjQiLCJwYWNrYWdlcyI6ImNuLlR1SHUuYW5kcm9pZComNi4zOC41IiwicHJvZmlsZV90aW1lIjoyMjcsImludGVydmFsX3RpbWUiOjIsInRva2VuX2lkIjoidU1SMGdScFwvbEVwU1ljSGswS1FtUzhVcXg0SnFpVmxMVFl3SzZXN2NsR1dvS2xBSjNGNUk0bWd6VHlFRWtQQk1FQWZwREdKVEJPekF2VjEzYVJOMnZnPT0ifQ==",
            "fingerprint": "4oJl2oIwIcFkZHJl0WQ8LCJsZXJp0WzkI9e8MoupL9M8LCJmYWNhYW3b2oIwIcNkLbRrSHUkYWva2czfZCecN8upOCurI8m82HJlZcbiZVzq0WrbI9enODAiIcbk3GVo3cFiXtRf1WU8O9IiIdRl0sVkXsbaI9e83UrSMG3S2Fml1EVmUrb9SGimSrFjUt2u3sN8TGFo3siuVHRKVVRiScrpZHBS293QOEJeMrYoRbmlUsrwTDFcRGrkVtUvTrFhTGqnRFBUUqjqRoj9WHF2LqEzPSJz",
            "Content-Type": "application/json",
            "Content-Length": "643",
            "Host": "mkt-gateway.tuhu.cn",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip"
        }
        data = {"topPids":"","orderType":"0","originalSearch":request.orderType,"foldState":0,"searchWord":request.target,
                "queryParam":{"searchFrom":"PRODUCT_SEARCH","s":request.target,"ru_key":"/searchResult"},
                "filters":{"Category":"","MaxPrice":"99999","MinPrice":"0"},"page":{"offset":request.offset},
                "locateInfo":{"geoCityName":"","districtName":str(request.City),"cityName":str(request.City),"lng":"","cityId":str(request.CityId),"provinceName":str(request.Province),"geoDistrictName":"","provinceId":str(request.ProvinceId),"lat":"","geoProvinceName":""},"sourceContext":{"adChannel":"APP"},"vehicle":{"vehicleName":"","distance":"","displacement":"","vehicleId":"","productionYear":"","brand":"","tid":"","onRoadTime":"","carId":""},"queryId":""}
        request.data = json.dumps(data)
        return request

    def parse(self, request, response):
        if response.status_code != 200:
            log.warning(request.target + 'not 200! status:' + str(response.status))
            metrics.emit_counter("response_status_not_200", count=1, classify="send_search_word")
            return False
        if response is None:
            log.error("response is None! " + request.url)
            metrics.emit_counter("response_is_none", count=1, classify="send_search_word")
            yield self.update_task_batch(request.task_id, -1)
            return False
        if response.json['code'] != 10000:
            log.error("status code not 10000! " + response.text)
            log.error("status code not 10000! " + request.url)
            metrics.emit_counter("anti_crawler", count=1, classify="send_search_word")
            yield self.update_task_batch(request.task_id, -1)
            return False
        try:
            product_id_list = set()
            data = response.json
            itemLists = data.get('data').get('itemList')
            if itemLists is None or len(itemLists) == 0:
                log.info('itemLists is None or itemLists is not data')
                metrics.emit_counter("itemLists is None or null", count=1, classify="send_search_word")
                yield self.update_task_batch(request.task_id, 1)
                return False
            for productIdList in itemLists:
                productId = productIdList.get('productId')
                if productId is not None:
                    if productId in product_id_list:
                        continue
                    else:
                        product_id_list.add(productId)
                else:
                    continue
            for itemList in itemLists:
                productId = itemList.get('productId')
                if productId in product_id_list and productId not in product_id_listall:
                    product_item = ProductItemItem()
                    product_item.kw_productID = itemList.get('productId')
                    product_item.itemId = itemList.get('itemId')
                    product_item.kw_url = f"https://wx.tuhu.cn/vue/wx/pages/_newcomments/product?productId={str(itemList.get('productId'))}&_tab=0"
                    product_item.kw_productUrl = "https://wx.tuhu.cn/vue/wx/pages/tire/detail?_tab=0&productid=" + str(itemList.get('productId')) + "&variantid=26&activityid="
                    product_item.text_productName = itemList.get('title')
                    product_item.double_productPrice = itemList.get('price')
                    product_item.bool_productShelves = True
                    product_item.long_productPositiveRate = itemList.get('favourableRate')
                    product_item.long_productCommentCount = itemList.get('commentNum')
                    product_item.text_productBrandName = itemList.get('brand')
                    product_item.batch_date = self.batch_date
                    yield product_item

                    shop_name_task = ShopNameTaskItem()
                    shop_name_task.productId = itemList.get('productId')
                    shop_name_task.itemId = itemList.get('itemId')
                    shop_name_task.city = request.City
                    shop_name_task.cityId = request.CityId
                    shop_name_task.province = request.Province
                    shop_name_task.ProvinceId = request.ProvinceId
                    shop_name_task.brand = itemList.get('brand')
                    yield shop_name_task

                    product_specifications_task = ProductSpecificationsTaskItem()
                    product_specifications_task.productId = itemList.get('productId')
                    product_specifications_task.itemId = itemList.get('itemId')
                    yield product_specifications_task

                    for page in range(1, 5):
                        values = {"productId": productId, "page": page}
                        db.add_smart("comment_word_task", values)
                    product_id_listall.add(productId)
                    product_id_list.remove(productId)
                else:
                    log.info('重复productId')
        except Exception as e:
            log.error(traceback.format_exc())
            metrics.emit_counter("price_Parse_Exception", count=1, classify="author_info")
            log.error(e)
            raise e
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
        metrics.emit_counter("exception_request", count=1, classify="list_word")
        pass

    def failed_request(self, request, response):
        """
        @summary: 超过最大重试次数的request
        ---------
        @param request:
        ---------
        @result: request / item / callback / None (返回值必须可迭代)
        """
        metrics.emit_counter("failed_request", count=1, classify="list_word")
        yield self.update_task_batch(request.task_id, -1)


if __name__ == "__main__":
    spider = SendSearchTask.to_DebugBatchSpider(
        task_id=9,
        redis_key="tuhu:search_item_task",  # redis中存放任务等信息的根key
        task_table="search_item",  # mysql中的任务表
        task_keys=["id", "target", "offset", "orderType", "Province", "ProvinceId", "City", "CityId"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="search_item_task_batch_record",  # mysql中的批次记录表
        batch_name="关键词搜索",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
    )

    #spider.start_monitor_task() # 下发及监控任务
    spider.start() # 采集
