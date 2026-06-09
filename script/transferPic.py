#!/usr/bin/env python
# -*- coding: UTF-8 -*-
# Copyright (C) Shenshu Technologies Co., Ltd. 2022-2022. All rights reserved.
import os
import numpy as np
from PIL import Image
import sys

def process(input_path):
    try:
        is_yolo5789x = (sys.argv[1] == '5' or sys.argv[1] == '7' or sys.argv[1] == '8'
        or sys.argv[1] == '9' or sys.argv[1] == 'x')
        if sys.argv[1] == '1':
            image_size = 448
        elif sys.argv[1] == '2' or sys.argv[1] == '3' or sys.argv[1] == '4':
            image_size = 416
        elif is_yolo5789x:
            image_size = 640
        else:
            image_size = 448
        input_image = Image.open(input_path)
        input_image = input_image.resize((image_size, image_size), resample=Image.BILINEAR)
        # hwc
        img = np.array(input_image)
        # rgb to bgr
        img = img[:, :, ::-1]
        shape = img.shape
        img = img.astype("uint8")
        img = img.reshape([1] + list(shape))
        result = img.transpose([0, 3, 1, 2])
        output_name = input_path.rsplit('.', 1)[0] + "_yolov" + sys.argv[1] + ".bin"
        if sys.argv[1] == 'x':
            output_name = input_path.rsplit('.', 1)[0] + "_yolo" + sys.argv[1] + ".bin"
        result.tofile(output_name)
    except Exception as except_err:
        print(except_err)
        return 1
    else:
        return 0


if __name__ == "__main__":
    count_ok = 0
    count_ng = 0
    images = os.listdir(r'./')
    dir = os.path.realpath("./")
    for image_name in images:
        if not (image_name.lower().endswith((".bmp", ".dib", ".jpeg", ".jpg", ".jpe",
        ".png", ".pbm", ".pgm", ".ppm", ".sr", ".ras", ".tiff", ".tif"))):
            continue
        print("start to process image {}....".format(image_name))
        image_path = os.path.join(dir, image_name)
        ret = process(image_path)
        if ret == 0:
            print("process image {} successfully".format(image_name))
            count_ok = count_ok + 1
        elif ret == 1:
            print("failed to process image {}".format(image_name))
            count_ng = count_ng + 1
    print("{} images in total, {} images process successfully, {} images process failed"
          .format(count_ok + count_ng, count_ok, count_ng))
