from utils.process_file import open_file
from utils.deepseek_utils import deepseek_api

def summarize_file(input):
    """
    文章摘要提取
    :param input:
    :return:
    """

    if input is None:
        print("input is none")
        return None
    inputs = open_file(input)

    prompts = f"""
    你是一个文章摘要提取系统，请对以下由'''包含的文本进行文章摘要提取
    '''
    {inputs}
    '''
    要求：
    1. 只需要提取文章摘要即可，不要输出多余字符
    """
    result = deepseek_api(prompts)
    return result
