import datetime
import json
import os
import time
from os.path import exists

import feapder
from feapder.db.mysqldb import MysqlDB
from feapder.utils import metrics
from feapder.utils.log import log

from ftp import upload, file2zip


class SeveData(feapder.BatchSpider):

    def start_requests(self, task):
        id, update_time = task
        url = 'https://www.baidu.com/'
        prox = 'socks5://xushaowei:xsw8319691@192.144.159.152:9080'
        yield feapder.Request(url, task_id=id, proxy=prox)

    def parse(self, request, response):
        if response.status_code != 200:
            log.warning(request.target + 'not 200! status:' + str(response.status))
            log.warning('代理可能失效')
            metrics.emit_counter("response_status_not_200", count=1, classify="get_sever_data")
            return False
        if response is None:
            log.error("response is None! " + request.url)
            metrics.emit_counter("response_is_none", count=1, classify="get_sever_data")
            yield self.update_task_batch(request.task_id, -1)
            return False
        var = 1
        while var == 1:  # 该条件永远为true，循环将无限执行下去
            time.sleep(5)
            print("You entered: ", var)
        log.info('代理验证成功')
        db = MysqlDB()
        Date_Time = datetime.datetime.now().strftime("%Y-%m-%d")
        batch_size = 5000
        total_count = self.get_total_count()
        if total_count <= 0:
            return False
        toysl_page = total_count / batch_size
        # start_time = datetime.datetime.now()
        log.info('开始保存数据')
        for i in range(int(toysl_page) + 1):
            start = batch_size * i
            sql = f'''SELECT a.kw_supplierDocType, a.kw_retailPlatform, a.kw_source, a.kw_supplier, a.kw_url, b.kw_nickName, b.date_publishedAt,
                    b.long_score, b.text_content, a.text_storeName, b.text_referenceStoreName, a.long_productCommentCount, b.kw_cid, a.kw_productID,
                    a.kw_productUrl, a.text_productName, a.double_productPrice, a.bool_productShelves, a.long_productPositiveRate, a.text_productBrandName,
                    a.object_prooductBranchPrpos, b.kw_images, b.bool_isAppendComment, b.bool_isComment, b.long_commentCount, b.long_likeCount,
                    b.kw_boughtTime, b.kw_boughtCarType
                    FROM product_item a INNER JOIN commentdata_item b ON a.kw_productID = b.productId
                    WHERE a.batch_date = "{Date_Time}" AND b.batch_date = "{Date_Time}"
                    LIMIT {batch_size} OFFSET {start}'''
            datas = db.find(sql, to_json=True)
            aaa = 0
            for data in datas:
                aaa += 1
                append = data.get("bool_isAppendComment")
                if append == 0:
                    bool_isAppendComment = False
                    data.update(bool_isAppendComment=bool_isAppendComment)
                else:
                    bool_isAppendComment = True
                    data.update(bool_isAppendComment=bool_isAppendComment)
                Comment = data.get("bool_isComment")
                if Comment == 0:
                    bool_isComment = False
                    data.update(bool_isComment=bool_isComment)
                else:
                    bool_isComment = True
                    data.update(bool_isComment=bool_isComment)
                productShelves = data.get("bool_productShelves")
                if productShelves == 0:
                    bool_productShelves = False
                    data.update(bool_productShelves=bool_productShelves)
                else:
                    bool_productShelves = True
                    data.update(bool_productShelves=bool_productShelves)
                # commenttime = data.get('date_publishedAt')
                # today_reduce_1 = (datetime.datetime.now() + datetime.timedelta(days=-2)).strftime('%Y-%m-%d')
                # if commenttime > today_reduce_1:
                self.seve_data(data)
            log.info('get_jiuxian_json finished ' + str(aaa) + ' count ' + str(i))
        log.info('保存数据成功')

        var = 1
        while var == 1:  # 该条件永远为true，循环将无限执行下去
            time.sleep(5)
            print("You entered: ", var)

        log.info('开始切割文件')
        Date_Time_file = datetime.datetime.now().strftime('%Y%m%d')
        filename = Date_Time.replace('-', '')
        RESULTS_DIR = 'regulation/' + Date_Time_file + '/ec/tuhu.cn/'
        data_seve = RESULTS_DIR + 'data_' + filename + '_'
        data_path = f'{RESULTS_DIR}/data_0001.json'

        with open(data_path, 'r', encoding='utf-8') as f1:
            # ll = [json.loads(line) for line in f1.readlines()]
            ll = []
            line1 = f1.readline()
            ll.append(json.loads(line1))
            while line1 is not None and line1 != '':
                line1 = f1.readline()
                if len(line1) > 2:
                    ll.append(json.loads(line1))
            f1.flush()
            # time.sleep(5)
            log.info('数据总量:' + str(len(ll)))
            size_of_the_split = 100000
            total = len(ll) // size_of_the_split

            for i in range(0, total + 1):
                for datas in ll[i * size_of_the_split:(i + 1) * size_of_the_split]:
                    json_str = json.dumps(datas, ensure_ascii=False)
                    with open(data_seve + str(i + 1) + ".json", 'a', encoding='utf-8') as f:
                        f.write(json_str)
                        f.write('\n')
        log.info('切割文件成功')
        self.upload_data()
        yield self.update_task_batch(request.task_id, 1)

    def seve_data(self, data):
        Date_Time = datetime.datetime.now().strftime('%Y%m%d')
        RESULTS_DIR = 'regulation/' + Date_Time + '/ec/tuhu.cn'
        data_path = f'{RESULTS_DIR}/data_0001.json'
        if os.path.exists(data_path):
            with open(data_path, 'a', encoding='utf-8') as f:
                f.write('\r')
                json.dump(data, open(data_path, 'a', encoding='utf-8'),
                          ensure_ascii=False)
                f.flush()
                f.close()
        else:
            exists(RESULTS_DIR) or os.makedirs(RESULTS_DIR)
            json.dump(data, open(data_path, 'w', encoding='utf-8'),
                      ensure_ascii=False)
            with open(data_path, 'a', encoding='utf-8') as f:
                f.write('\r')
                f.flush()
                f.close()

    def upload_data(self):
        Date_Time = datetime.datetime.now().strftime('%Y%m%d')
        RESULTS_DIR = 'regulation/' + Date_Time + '/ec/tuhu.cn'
        for i in range(1, 16):
            f1 = f'{RESULTS_DIR}/data_{Date_Time}_{i}.json'
            f2 = f'{RESULTS_DIR}/data_{Date_Time}_{i}.zip'
            if os.path.exists(f1):
                file2zip(f2, f1)
        for i in range(1, 16):
            f3 = f'data_{Date_Time}_{i}'
            f2 = f'{RESULTS_DIR}/data_{Date_Time}_{i}.zip'
            if os.path.exists(f2):
                upload(f2, f3)

    def get_total_count(self):
        Date_Time = datetime.datetime.now().strftime('%Y-%m-%d')
        sql = f'''SELECT count(*)
                    FROM product_item a INNER JOIN commentdata_item b ON a.kw_productID = b.productId 
                    WHERE a.batch_date = "{Date_Time}" AND b.batch_date = "{Date_Time}"'''
        db = MysqlDB()
        rst = db.find(sql)
        counts = rst[0]
        for count in counts:
            if count is None:
                return 0
            return count



if __name__ == "__main__":
    spider = SeveData.to_DebugBatchSpider(
        task_id=1,
        # batch_interval=1,  # 批次周期 天为单位 若为小时 可写 1 / 24
        redis_key="tuhu:seve_data",  # redis中存放任务等信息的根key
        task_table="seve_data_state_task",  # mysql中的任务表
        batch_record_table="seve_data_batch_record",  # mysql中的批次记录表
        batch_name="保存数据",  # 批次名字
        batch_interval=1,  # 批次时间 天为单位 若为小时 可写 1 / 24
        task_keys=["id", "update_time"],  # 需要获取任务表里的字段名，可添加多个
        task_state="state",  # mysql中任务状态字段
        related_batch_record="comment_word_task_batch_record"

    )
    # spider.start_monitor_task()  # 下发及监控任务
    # spider.get_data() # 保存
    spider.start() # 采集