"生成随机验证码"

import random
import string

ALL_CHARS=string.ascii_letters+string.digits

def generate_code(*,code_len=4):
    code="".join(random.choices(ALL_CHARS,k=code_len))
    return code

if __name__=="__main__":
    for i in range(5):
        print(generate_code(code_len=6))