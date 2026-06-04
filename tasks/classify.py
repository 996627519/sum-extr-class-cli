from utils.deepseek_utils import deepseek_api
from utils.process_file import open_file
from eval.evaluator import eval_classify_result
from itertools import batched


def classify_file(inputs, labels):
    """
    分类函数
    :param inputs:
    :param labels:
    :return:
    """
    if inputs is None or labels is None:
        print("No inputs or labels")
        return None

    # 拆分labels
    labels = [l.strip() for l in labels.split(",")]
    # 读入文件中的内容
    # inputs = [line.strip() for line in open(inputs, encoding="UTF-8")]
    inputs_questions = open_file(inputs)
    inputs_answers = open_file(inputs, 'B')
    prompts = f"""
    请对文本进行分类。
    示例：
    ---
    文本：苹果发布新手机
    类别：科技
    
    文本：银行利率下降
    类别：金融
    
    文本：世界杯开赛
    类别：体育
    ---
    
    现在请对以下由分隔符'''包住的文本进行分类
    '''
    {inputs_questions}
    '''
    类别范围：{labels}
    
    要求：
    1. 只能从给定类别中选择,如果不确定，选择最相关的一个
    2. 只输出一个类别，不要有多余文本
    3. 如果涉及股票、银行、利率，优先归类为金融
    """
    res = classify_batch(inputs_questions, labels)
    eval_classify_result(res, inputs_answers)
    return res


def classify_one(input, labels):
    """
    单次分类
    :param input:
    :param labels: str
    :return:
    """

    prompts = f"""
        请对文本进行分类。
        示例：
        ---
        文本：苹果发布新手机
        类别：科技

        文本：银行利率下降
        类别：金融

        文本：世界杯开赛
        类别：体育
        ---

        现在请对以下由分隔符'''包住的文本进行分类
        '''
        {input}
        '''
        类别范围：{labels}

        要求：
        1. 只能从给定类别中选择,如果不确定，选择最相关的一个
        2. 只输出一个类别，不要有多余文本
        3. 如果涉及股票、银行、利率，优先归类为金融
        """
    return deepseek_api(prompts)


def classify_batch(inputs, labels):
    """
    批量分类
    :param inputs: []
    :param labels: str
    :return:
    """
    res = []
    inputs = inputs.splitlines()
    for i in inputs:
        single_res = classify_one(i, labels)
        single_res = single_res.strip()
        if single_res not in labels:
            print(single_res)
            single_res = "未知类别"
        res.append(single_res)
    res = '\n'.join(res)
    print(res)
    return res

