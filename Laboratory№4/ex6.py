import time

sizes=[10_000,100_000,1_000_000]

def append_to_list(list_source):
    result=[]
    for i in list_source:
        if i % 2 == 0:
            result.append(i**2)
    return result

def append_to_list_ver2(list_source):
    return [i for i in list_source if i % 2 == 0]

for size in sizes:
    list_source=list(range(size))
    
    app_time=[]
    comp_time=[]

    for _ in range(7):
        start=time.time()
        append_to_list(list_source)
        app_time.append(round(time.time()-start, 6))
        start=time.time()
        append_to_list_ver2(list_source)
        comp_time.append(round(time.time()-start, 6))

    avarage_app_time = round(sum(app_time)/len(app_time), 6)
    avarage_comp_time = round(sum(comp_time)/len(comp_time), 6)

    print(f"Size: {size}, append_to_list time: {avarage_app_time}, append_to_list_ver2 time: {avarage_comp_time}")
    print(f"Different: {round(avarage_app_time-avarage_comp_time, 6)}")
    print(f"append_to_list time: {app_time}")
    print(f"append_to_list_ver2 time: {comp_time}")
    print("------------------------------")