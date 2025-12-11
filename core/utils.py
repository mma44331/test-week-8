import re

from output_string import *
def get_input_user()->tuple:
    flag = True #דגל
    while True:

        #קךט מהמשתמש
        ip = input("Please enter an IP address")
        mask = input("Please enter a netmask address")
        #  בודק אם זה בפומט תקין
        if re.match(r'^(\d{1,3}\.){3}\d{1,3}$', ip) and re.match(r'^(\d{1,3}\.){3}\d{1,3}$', mask):

            #  מפצל אותם למערך לפי תו .
            okt1 = [int(i) for i in ip.split(".")]
            okt2 = [int(i) for i in mask.split(".")]
            for i in range(4):
                if 0 > okt1[i] > 255 and 0 > okt2[i] > 255:
                    flag = False
            if not flag:
                continue
            break
    return (ip,mask)


def network_address(ip:str,mask:str):
    lias_ip, list_mask = ip.split("."), mask.split(".")
    for i in range(len(list_mask)):
        if int(list_mask[i]) < 255:
            okt = i
    mask_oct = int(list_mask[okt])

    x = 256 - mask_oct
    count = 0
    while x > 1:
        x //= 2
        count += 1

    zeros = count
    bin = 8 - (zeros % 8)
    lias_ip[okt] = (int(lias_ip[okt]) // (2 ** bin)) * (2 ** bin)
    network = ""
    for i in lias_ip:
        network += str(i) + "."
    network = network[:-1]
    return network



def broadcast_address(ip:str,mask:str):
    network = network_address(ip,mask)
    list_network = network.split(".")
    list_broadcast = list_network
    lias_ip, list_mask = ip.split("."), mask.split(".")
    for i in range(len(list_mask)):
        if int(list_mask[i]) < 255:
            okt = i
    mask_oct = int(list_mask[okt])
    x = 256 - mask_oct
    count = 0
    while x > 1:
        x //= 2
        count += 1

    zeros = count
    bin = 8 - (zeros % 8)

    if list_network[-1] + 2**bin != 255:
        list_broadcast[-1] = list_network[-1] + (2** bin) -1
    # elif list_network[-2] + 2 ** bin != 255:
    return list_broadcast


def finding_amount_hosts(ip:str,mask:str):
    network = network_address(ip,mask)
    list_network, list_mask = network.split("."), mask.split(".")
    count = 0
    for i in range(len(list_network)):
        x = 256 - i
        while x > 1:
            x //= 2
            count += 1
    hosts = (2 ** count) - 2
    return hosts

def cidr_representation(ip:str,mask:str):
    network = network_address(ip, mask)
    list_network, list_mask = network.split("."), mask.split(".")
    count = 0
    for i in range(len(list_network)):
        x = 256 - i
        while x > 1:
            x //= 2
            count += 1

    return "/" + str(32 - count)




network_address("192.168.10.130","255.255.255.192")