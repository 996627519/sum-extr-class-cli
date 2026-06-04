import json
from utils.process_file import open_file
from utils.deepseek_utils import deepseek_api
from utils.process_file import load_json
from utils.utils import validate_json


def extract_message(inputs, schema):
    if inputs is None:
        print("input is none")
        return None

    json_schema = load_json(schema)

    # 文件校验
    if inputs.endswith(".txt"):
        inputs = open_file(inputs)

    prompts = f"""
    你是一个信息提取系统
    请你对以下由分隔符'''包围的内容严格按照给定的JSON Schema进行关键信息提取
    JSON Schema:{json_schema}
    '''
    {inputs}
    '''
    要求：
    1. 只输出JSON
    2. 字段必须完整
    3. 如果字段不存在则填null
    4. 不需要任何解释
    """
    result = deepseek_api(prompts)

    # 输出结果json schema内容校验
    validate_json(json_schema, json.loads(result))
    return result
