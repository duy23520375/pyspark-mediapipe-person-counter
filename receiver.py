import json
import os
import numpy as np
from pyspark.sql import SparkSession
from pyspark.streaming import StreamingContext
from detect_object import detect_person
from tcp_example import config

if not os.path.exists("json_output"):
    os.makedirs("json_output")

def process_image(item: dict):
    # Định hình lại mảng theo đúng kích thước gửi từ sender
    image = np.array(item["image"]).reshape(400, 800, 3).astype(np.uint8)
    timestamp = item["timestamp"]

    # Đếm và lấy bounding box
    bboxes = detect_person(image)
    
    # Lưu kết quả xuống JSON
    json.dump({
        "bboxes": bboxes,
        "timestamp": timestamp
    }, open(f"json_output/{timestamp}.json", "w+", encoding='utf-8'), ensure_ascii=False, indent=4)
    
    print(f"Đã xử lý và lưu kết quả frame: {timestamp}")

def main():
    spark = SparkSession.builder.appName("Person Counting for video streaming").getOrCreate()
    sc = spark.sparkContext
    sc.setLogLevel("WARN")
    
    ssc = StreamingContext(sc, 1)
    
    stream = ssc.socketTextStream(config.stream_host, config.port)
    
    json_stream = stream.map(lambda payload: json.loads(payload))
    json_stream.foreachRDD(lambda rdd: rdd.foreach(process_image))

    print("Đang chờ dữ liệu từ Sender...")
    ssc.start()
    ssc.awaitTermination()

if __name__ == "__main__":
    main()