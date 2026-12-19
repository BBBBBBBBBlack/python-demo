"给定两个uin(数字)升序数组arr1, arr2,合并其中的uin,保持升序排列并去重,输出到一个新数组arr3"


def merge(arr1, arr2):
    i = j = 0
    arr3 = []
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            num = arr1[i]
            i += 1
        elif arr1[i] > arr2[j]:
            num = arr2[j]
            j += 1
        else:
            num = arr1[i]
            i += 1
            j += 1
        if not arr3 or arr3[-1] != num:
            arr3.append(num)
    while i < len(arr1):
        if not arr3 or arr3[-1] != arr1[i]:
            arr3.append(arr1[i])
        i += 1
    while j < len(arr2):
        if not arr3 or arr3[-1] != arr2[j]:
            arr3.append(arr2[j])
        j += 1
    return arr3


if __name__ == "__main__":
    arr1 = [1, 3, 5, 7]
    arr2 = [2, 4, 6, 8]
    print(merge(arr1, arr2))



    
