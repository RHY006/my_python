#定义求解函数
def find_integer():
    for i in range(2,85):  #i的范围从2到84
        if 168 % i == 0:   #i是168的因子
            j = 168 // i   #计算对应的j
            if i > j and (i + j)% 2 ==0 and(i-j)%2==0:  #确保i和j同为偶数或奇数
                m = (i+j)//2
                n = (i-j)//2
                x = n*n-100
                print(f"x:{x},m:{m},n:{n}")
        find_integer()