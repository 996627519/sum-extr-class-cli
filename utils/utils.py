import json


# 校验结果json schema是否都在源json schema中,不在则直接设置为空
def validate_json(o_json_schema, r_json_schema):
    for key in r_json_schema:
        if key not in o_json_schema:
            r_json_schema[key] = None
    return True
