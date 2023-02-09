# -*- coding: utf-8 -*-
"""
Created on 2022-09-30 16:48:11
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


class ShopNameTask(feapder.BatchSpider):

    def init_task(self):
        pass

    def start_requests(self, task):
        id, productId, itemId, city, cityId, brand, province, ProvinceId = task
        # url = 'https://cl-gateway.tuhu.cn/cl-tire-site/tireDetail/getTireDetail'
        # 20230209
        url = 'https://cl-gateway.tuhu.cn/cl-product-components/GoodsDetail/detailModuleInfo'
        yield feapder.Request(url, task_id=id, productId=productId, itemId=itemId, city=city, cityId=cityId, province=province, ProvinceId=ProvinceId, brand=brand)

    def download_midware(self, request):
        # request.headers = {
        #     "accept": "application/json",
        #     "user-agent": "Dalvik/2.1.0 (Linux; U; Android 8.1.0; Pixel Build/OPM4.171019.021.P1) tuhuAndroid 6.11.1",
        #     "mid": "2YzBKWSvYDgJ3",
        #     "authorization": "Bearer null",
        #     "api_level": "2",
        #     "channel": "Android",
        #     # "deviceid": "8ce082ec-f04c-3a95-9ec0-a9923c4da6cf",
        #     "version": "6.11.1",
        #     "authtype": "oauth",
        #     "versioncode": "252",
        #     "refer": "/searchResult",
        #     "pv": "/tire/item",
        #     "metadata": "",
        #     "channeltype": "android",
        #     "source": "_SEM-smss00-pinpaici",
        #     # "distinct_id": "1be13031fd890ed1",
        #     "content-type": "application/json",
        #     "content-length": "370",
        #     "accept-encoding": "gzip"
        # }
        # data1 = {"activityId": "",
        #         "areaInfo": {"city": str(request.city), "cityId": str(request.cityId), "district": None,
        #                      "province": str(request.province), "provinceId": str(request.ProvinceId)}, "channel": "APP",
        #         "isPositionMatchRegion": False, "location": None, "orderChannel": "8手机", "pid": str(request.itemId),
        #         "priceBuyType": 0, "promotionType": 0, "rankingListId": None, "shopId": 0, "specialTireSize": None,
        #         "tireSize": None, "upstreamPrice": 0.0, "vehicleInfo": None}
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
            "blackBox": "eyJvcyI6ImFuZHJvaWQiLCJ2ZXJzaW9uIjoiMy4zLjQiLCJwYWNrYWdlcyI6ImNuLlR1SHUuYW5kcm9pZComNi4zOC41IiwicHJvZmlsZV90aW1lIjo0MTksImludGVydmFsX3RpbWUiOjEsInRva2VuX2lkIjoia1IyNWRnQzJqQzh6S2FRSHNRWGVmVW1Nalptb0pzS01VSDR1WUJwQUNrd3NSWGhPV2pwb1dyMmZ1eWczOVVGZ0NCMGFnNDRqdHNDOFltWHZpVHpTaHc9PSJ9",
            "fingerprint": "4oJl2oIwIcFkZHJl0WQ8LCJsZXJp0WzkI9e8MoupL9M8LCJmYWNhYW3b2oIwIcNkLbRrSHUkYWva2czfZCecN8upOCurI8m82HJlZcbiZVzq0WrbI9eqMTQiIcbk3GVo3cFiXtRf1WU8O9EiIdRl0sVkXsbaI9e80rIoNWRdQpJgQp7wSsFRSHNRWGVcUrBt3TbkUsNu3tRmWWVGSEjcZEYrWcvR0svROEVYTSji0DNvMGFu493IYbIoRFNpYbVfSrJkTqJiOE3GYWuuSt2zPSJz",
            "Content-Type": "application/json",
            # "Content-Length": "1173",
            "Host": "cl-gateway.tuhu.cn",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip"
        }
        # data1 = {"activityId": "",
        #          "areaInfo": {"city": str(request.city), "cityId": str(request.cityId), "district": None,
        #                       "province": str(request.province), "provinceId": str(request.ProvinceId)},
        #          "channel": "APP",
        #          "isPositionMatchRegion": False, "location": None, "orderChannel": "8手机", "pid": str(request.itemId),
        #          "priceBuyType": 0, "promotionType": 0, "rankingListId": None, "shopId": 0, "specialTireSize": None,
        #          "tireSize": None, "upstreamPrice": 0.0, "vehicleInfo": None}
        data1 = {"activityId":"","address":{"addressId":None},"count":1,"frontExtendModuleFlg":True,"moduleIdHashSet":["common_changePush","common_recommendBubble","common_unityButtonBar","common_headImage","common_promiseInfo","common_comment","common_talentAssessment","common_questionnaire","common_flagshipStore","common_buyProcess","common_consultant","common_introduceFAQ","common_askCarFriend","tire_price","tire_helpYouChoices","tire_promoteSales","tire_choices","tire_similarRecommend_rn"],"orderChannel":"8手机","packageList":None,"pid":str(request.itemId),"pinTuanGroupId":None,"position":{"addressDetail":None,"cityId":2,"cityName":"北京市","districtId":0,"districtName":"北京市","isPositionMatchRegion":False,"latitude":"","longitude":"","provinceId":2,"provinceName":"北京市","townId":"","townName":""},"priceBuyType":0,"serviceId":None,"shopId":0,"sourcePath":"","sourcePrice":None,"transferInfos":"","vehicle":{"carId":"","displacement":"","distance":0,"onRoadTime":"","productionYear":"","properties":None,"specialTireSize":None,"tid":"","tireSize":None,"vehicleId":""}}
        request.data = json.dumps(data1)
        return request

    def parse(self, request, response):
        if response.status_code != 200:
            log.warning(request.itemId + 'not 200! status:' + str(response.status))
            metrics.emit_counter("response_status_not_200", count=1, classify="shop_name_word")
            return False
        if response is None:
            log.error("response is None! " + request.url)
            metrics.emit_counter("response_is_none", count=1, classify="shop_name_word")
            yield self.update_task_batch(request.task_id, -1)
            return False
        if response.json['code'] != 10000:
            log.error("status code not 10000! " + response.text)
            log.error("status code not 10000! " + request.url)
            metrics.emit_counter("shop_name_is_request_not 10000", count=1, classify="shop_name_word")
            yield self.update_task_batch(request.task_id, -1)
            return False
        try:
            data = response.json.get('data')
            if data is None:
                log.info('商品没有店铺')
                metrics.emit_counter("shop_name_is_None", count=1, classify="shop_name_word")
                yield self.update_task_batch(request.task_id, 1)
                return False
            else:
                fagshipStoreModule = data.get('fagshipStoreModule')
                if fagshipStoreModule is None:
                    log.info('商品没有店铺')
                    metrics.emit_counter("shop_name_is_None", count=1, classify="shop_name_word")
                    yield self.update_task_batch(request.task_id, 1)
                    return False
                else:
                    shop_name = fagshipStoreModule.get("name")
                    db = MysqlDB()
                    table = 'product_item'
                    data = {'text_storeName': shop_name}
                    condition = f"itemId = '{request.itemId}' AND kw_productID = '{request.productId}'"
                    db.update_smart(table, data, condition)
                    yield self.update_task_batch(request.task_id, 1)

                # pattern = data.get('product').get('pattern')
                # url = f'https://api.tuhu.cn/Product/GetTireFlagShip?brand={str(request.brand)}&pattern={str(pattern)}'
                # # urltext = 'https://api.tuhu.cn/Product/GetTireFlagShip?brand=普利司通/Bridgestone&pattern=EP150'
                # yield feapder.Request(url, callback=self.parse_shop_name, task_id=request.task_id, itemId=request.itemId, productId=request.productId, download_midware=self.download_midware1)
        except Exception as e:
            log.error(traceback.format_exc())
            metrics.emit_counter("price_Parse_Exception", count=1, classify="shop_name_word")
            log.error(e)
            raise e

    # def parse_shop_name(self, request, response):
    #     if response.status_code != 200:
    #         log.warning(request.itemId + 'not 200! status:' + str(response.status))
    #         metrics.emit_counter("response_status_not_200", count=1, classify="shop_name_word")
    #         return False
    #     if response is None:
    #         log.error("response is None! " + request.url)
    #         metrics.emit_counter("response_is_none", count=1, classify="shop_name_word")
    #         yield self.update_task_batch(request.task_id, -1)
    #         return False
    #     if response.json['Code'] != '1':
    #         log.error("status code not 1! " + response.text)
    #         log.error("status code not 1! " + request.url)
    #         metrics.emit_counter("shop_name_is_request_not 10000", count=1, classify="shop_name_word")
    #         yield self.update_task_batch(request.task_id, -1)
    #         return False
    #     try:
    #         res_shop_name = response.json
    #         shop_name = ""
    #         if "FlagShip" in res_shop_name:
    #             FlagShip = res_shop_name["FlagShip"]
    #             if "Name" in FlagShip:
    #                 shop_name = FlagShip["Name"]
    #         db = MysqlDB()
    #         table = 'product_item'
    #         data = {'text_storeName': shop_name}
    #         condition = f"itemId = '{request.itemId}' AND kw_productID = '{request.productId}'"
    #         db.update_smart(table, data, condition)
    #         yield self.update_task_batch(request.task_id, 1)
    #     except Exception as e:
    #         log.error(traceback.format_exc())
    #         metrics.emit_counter("price_Parse_Exception", count=1, classify="shop_name_word")
    #         log.error(e)
    #         raise e

    # def download_midware1(self, request):
    #     request.headers = {
    #         "user-agent": "Dalvik/2.1.0 (Linux; U; Android 8.1.0; Pixel Build/OPM4.171019.021.P1) tuhuAndroid 6.11.1",
    #         "mid": "2YzBKWSvYDgJ3",
    #         "authorization": "Bearer null",
    #         "api_level": "2",
    #         # "channel": "_SEM-smss00-pinpaici",
    #         # "deviceid": "8ce082ec-f04c-3a95-9ec0-a9923c4da6cf",
    #         "versionnumber": "6.11.1",
    #         "versioncode": "252",
    #         "refer": "/searchResult",
    #         "pv": "/tire/item",
    #         "metadata": "",
    #         "channeltype": "android",
    #         "source": "_SEM-smss00-pinpaici",
    #         # "black_box": "eyJvcyI6ImFuZHJvaWQiLCJ2ZXJzaW9uIjoiMy4zLjQiLCJwYWNrYWdlcyI6ImNuLlR1SHUuYW5kcm9pZComNi4xMS4xIiwicHJvZmlsZV90aW1lIjoxNjQsImludGVydmFsX3RpbWUiOjIsInRva2VuX2lkIjoiVmE3cVh0dDlOaXBidndJZEEwWTFqY3pzVndxZUxrdjMwZFQxWWNmYXRzUDNzemdwbTJSb2UrNkFsSXZFNHlROXMwVEVwbGp5YklGYzl2WGgyMWRsSWc9PSJ9",
    #         # "fingerprint": "4oJl2oIwIcFkZHJl0WQ8LCJsZXJp0WzkI9e8MoupL9M8LCJmYWNhYW3b2oIwIcNkLbRrSHUkYWva2czfZCecN8unMSunI8m82HJlZcbiZVzq0WrbI9enNpaiIcbk3GVo3cFiXtRf1WU8O9IiIdRl0sVkXsbaI9e8VcEt2V7q3DbO0XB83d3JZEEmWTFgWafhVdEn1FJPRcz02UJNYTNeQc7CVGFj1sum0Cit292n0dRKNaeuTDUn4bZO2EZsXCzhTTZ8ZrBmOFenOH3HUqjRPTq85Q==",
    #         # "distinct_id": "1be13031fd890ed1",
    #         "accept-encoding": "gzip"
    #     }
    #     return request

    def exception_request(self, request, response):
        """
        @summary: 请求或者parser里解析出异常的request
        ---------
        @param request:
        @param response:
        ---------
        @result: request / callback / None (返回值必须可迭代)
        """
        metrics.emit_counter("exception_request", count=1, classify="shop_name_word")
        pass

    def failed_request(self, request, response):
        """
        @summary: 超过最大重试次数的request
        ---------
        @param request:
        ---------
        @result: request / item / callback / None (返回值必须可迭代)
        """
        metrics.emit_counter("failed_request", count=1, classify="shop_name_word")
        yield self.update_task_batch(request.task_id, -1)

if __name__ == "__main__":
    spider = ShopNameTask.to_DebugBatchSpider(
        task_id=87923,
        # task_id=88114,
        redis_key="tuhu:shop_name_task",  # redis中存放任务等信息的根key
        task_table="shop_name_task",  # mysql中的任务表
        task_keys=["id", "productId", "itemId", "city", "cityId", "brand", "province", "ProvinceId"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        batch_record_table="shop_name_task_batch_record",  # mysql中的批次记录表
        batch_name="shop_name",  # 批次名字
        batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
    )

    #spider.start_monitor_task() # 下发及监控任务
    spider.start() # 采集
