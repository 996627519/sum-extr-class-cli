#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：sum-extr-class-cli 
@File ：evaluator.py
@Author ：zlh
@Date ：2026-05-17 16:21 
"""


def eval_classify_result(inputs, inputs_answer):
    """
    准确率评估函数
    :param inputs:
    :param inputs_answer:
    :return:
    """
    if inputs is None or inputs_answer is None:
        print("No inputs or labels")
        return None
    # print(type(inputs))
    true_count = 0
    false_count = 0
    res_array = inputs.splitlines()
    ori_array = inputs_answer.splitlines()
    if res_array.__len__() != ori_array.__len__():
        print("LLM输出结果少于预期数量，请重试")
        return None
    # print(ori_array)
    # print(len(res_array), "-------", len(ori_array))
    failure_res = []
    for i in range(len(res_array)):
        if res_array[i] == ori_array[i]:
            true_count += 1
        else:
            failure_res.append(f"第{i}组数据: 预测结果:{res_array[i]},实际类型:{ori_array[i]}")
            false_count += 1
    accuracy = true_count / (true_count + false_count)
    print(f"预测成功个数: {true_count}")
    print(f"预测失败个数: {false_count}")
    print("准确率: ", accuracy)
    if failure_res:
        print("预测失败部分:")
        print(failure_res)