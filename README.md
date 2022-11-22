# xxx爬虫文档
## 调研
    https://mkt-gateway.tuhu.cn/mlp-product-search-api/search/api/domain
    商品详情API
    
    https://cl-gateway.tuhu.cn/cl-tire-site/tireDetail/getTireDetail
    店铺 pattern
    https://api.tuhu.cn/Product/GetTireFlagShip?brand=普利司通/Bridgestone&pattern=EP150
    店铺名称 api

    https://cl-gateway.tuhu.cn/cl-tire-site/tireDetail/getTireSpecification
    商品规格 API

    https://api.tuhu.cn/Comment/GetProductComments?commentType=0&pageNumber={page}&productId={productId}
    商品评论 API
## 数据库设计
    search_word_task
    获取关键字种子

    comment_word_task
    关键字页数

    shop_name_task
    商品名称
    
    search_item
    关键词数据及页数
    
    product_specifications_task
    商品规格任务表

    commentdata_item
    评论结果数据

    product_item
    商品详情数据
    
## 爬虫逻辑
    1、从种子任务中获取关键词
    2、获取商品详情
    3、店铺和产品规格的数据直接更新到product_item表中
    4、获取商品评论
## 项目架构
    1、search_word_task 
    获取种子任务

    2、send_search_task
    产品详情爬虫

    3、shop_name_task
    获取商铺名称爬虫

    4、product_specifications_task
    获取产品规格爬虫

    5、comment_word_task
    获取用户评价