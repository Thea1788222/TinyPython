# 1-n号同学，1-n盏灯，等初始状态为关闭，每个人都将自己序号的整数倍的灯更换状态
# 如第一个人把所有灯都打开，第二个人把2、4、6...号灯关掉
# 问最后哪几盏灯是打开的状态
from idlelib.configdialog import changes


def turn_on_the_light(n):
    light_status=[False]*n
    for change_flag in range(1,n+1):
        for index in range(n):
            if (index+1)%change_flag==0:
                light_status[index]=not light_status[index]
    result=[i+1 for i,v in enumerate(light_status) if v]
    print(result)

# 只有完全平方数的约数个数是奇数，所以亮着的灯就是完全平方数序号的灯
def turn_on_the_light_2(n):
    result = []
    i = 1
    while i * i <= n:
        result.append(i * i)
        i += 1
    return result

print(turn_on_the_light(100))

turn_on_the_light(5)