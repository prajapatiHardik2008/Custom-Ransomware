from cryptography.fernet import Fernet
import os
#------------------------------------------------
def genkey():
    key = Fernet.generate_key()

    with open("Key.txt","wb") as f:
        f.write(key)
    print("Key Genrated ! ")
    return key 

#----------------------------------------------

def encrypt(file_path,key):
    
    f = Fernet(key)
    with open(file_path,"rb") as file:
        file_data = file.read()
    
    encry_data = f.encrypt(file_data)

    with open(file_path +".locked","wb") as file:
        file.write(encry_data)
    
    os.remove(file_path)
#---------------------------------------------

def decrypt(file_path,key):
    f = Fernet(key)
    with open(file_path,"rb") as file:
        encrypt_data = file.read()

    decrypt_data = f.decrypt(encrypt_data)
    org_path = file_path.replace(".locked","")
    with open(org_path,"wb") as file:
        file.write(decrypt_data)
    
    os.remove(file_path)

def check():
    if os.path.exists("key.txt"):
        with open("key.txt","r") as f:
            key_l = f.read()
        
        if key_l:
            return True
        else:
            return False
    else:
        return False

def getKey():
        with open("key.txt","rb") as keyf:
            key = keyf.read()

        return key
def New_keyEncryption():
    path = input("Enter file name to Encrypt:- ")
    key = genkey()
    if os.path.exists(path):
        encrypt(path,key)
        print("File Encrypted Successfuly")
    else:
        print("File Not Found ! ")
def Old_keyEncryption():
    key = getKey()
    path = input("Enter file name to Encrypt:- ")
    if os.path.exists(path):
        encrypt(path,key)
        print("File Encrypted Successfuly")
    else:
        print("File Not Found ! ")
#-----------main Menu--------------------

while True:
    print(" 1 Encrypt File ")
    print(" 2 Decrypt File ")
    print(" 3 Exit")
    ch = int(input("Enter Your Choice :- "))
    match ch:
        case 1:
            # check if key name file is in our Floder 
            if check(): # check if Key is Already in 
                new_key_ch = input("Do you Want to Continue with old key ? [y/n] :- ")
                if new_key_ch == "y":
                    Old_keyEncryption()
                elif new_key_ch == "n":
                    New_keyEncryption()
                else:
                    print("please Enter A valid choice ")
            else:
                New_keyEncryption()
        
        case 2:
            key = getKey()
            path = input("Enter file name to Decrypt:- ")
            if os.path.exists(path):
                decrypt(path,key)
            else:
                print("File Not Found !  ")

        case 3:
            break
        case __:
            print("please Enter a Valid choice ")                   

            
