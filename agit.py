import os
import argparse
import pathlib
import hashlib
import json
import random
import time
import shutil
def agit():
    parser=argparse.ArgumentParser()
    subparse=parser.add_subparsers(dest="command", required=True)
    init=subparse.add_parser("init",help="initialises a agit")
    init.add_argument("--path",default=".",help="give some path to create the agit in")

    commit=subparse.add_parser("commit",help="commit to a git")
    commit.add_argument("-m","--message",required=True)
    
    log=subparse.add_parser("log",help="shows all data in metadata.json")

    view=subparse.add_parser("view",help="makes a folder")
    view.add_argument("number")
    view.add_argument("--only",nargs='+')
    view.add_argument("--exclude", nargs="+")

    #load
    load=subparse.add_parser("load",help="restore previous checkpoints")
    load.add_argument("number")
    load.add_argument("--only",nargs="+")
    load.add_argument("--exclude",nargs="+")
    #delete
    delt=subparse.add_parser("dlt",help="deltes a checkpoints")
    delt.add_argument("number")
    
    

    r=parser.parse_args()
    return r
##
def ainit(fx):
    
        res=os.path.join(fx.path,".agit")
        if os.path.exists(res):
            print(".agit already exists")
        else :
            os.makedirs(res)
            os.path.join(f"{fx.path}/.agit","metadata.json")
            os.mkdir(f"{fx.path}/.agit/objects")
            with open(f"{fx.path}/.agit/metadata.json","w") as f:
                json.dump({},f)

            print("Initialised agit successfully!")

def acommit(fx):
    try:
        with open('.agit/metadata.json','r') as f:
            d=json.load(f)
            l=[]
            if d:
                n = str(int(list(d)[-1]) + 1)
            else:
                n = "1"
            d[n]={"message":fx.message,"files":{}}
        for root, dirs, files in os.walk("."):
            ig=['.agit','.git','.gitignore','.agitignore.txt']
            if os.path.exists(".agitignore.txt"):
                with open(".agitignore.txt","r") as f:
                    a=f.readlines()
                a=[a.strip('\n') for a in a ]
                a=[a for a in a if not a.startswith('#')]
                ig+=a
                # for j in ig:
            else : print("can't find .agitignore")
            #     dirs.remove(f"{j}")## don't go inside .agit
            dirs[:]=[x for x in dirs if x not in ig]
            dirs[:]=[x for x in dirs if not x.startswith("view_")]
            for file in files:
                if file in ig:
                    continue
                path = os.path.join(root, file)
                l.append(os.path.relpath(path, "."))
        for i in l:
            with open(f"{i}","rb") as f:
                data=f.read()
            name=hashlib.sha1(data).hexdigest()
            obj = os.path.join(".agit", "objects", name)
            if not os.path.exists(obj):
                with open(obj, "wb") as f:
                    f.write(data)
            d[n]["files"][i]=name
        d[n]["date"]=time.strftime("%Y/%m/%d",time.localtime())
        d[n]["time"]=time.strftime("%H:%M:%S",time.localtime())
        d[n]["nfiles"]=len(l)
            
        with open(".agit/metadata.json","w") as f:
            json.dump(d,f,indent=2)
        if os.path.exists(".agitignore.txt"):
            print("Using .agitignore presenet!")
        else:
            with open(".agitignore.txt","a") as f:
                f.write("# Add file names which should not be tracked.#xyz will be ignored\n")
        

    except FileNotFoundError:
        print(".agit not present.perhaps you forgot to initialise. tip : do init check")
def showlogs(fx):
    try:
        with open(".agit/metadata.json","r") as f:
            data=json.load(f)
            for i in data:
                f=f"{data[i]["message"]} , Files : "       
                a=f" {i} : {f} ",(",".join(data[i]["files"].keys())),f" Date : {data[i]["date"]} , Time : {data[i]["time"]}"
                if i==list(data.keys())[0]:print("--------------------------------"*len(a))
                print(f"{i} : {f} ",(" ,".join(data[i]["files"].keys())),f" , Date : {data[i]["date"]} , Time : {data[i]["time"]}")
                # print("--------------------------------"*len(a))
                if i==list(data.keys())[-1]:print("--------------------------------"*len(a))
    except FileNotFoundError:
        raise FileNotFoundError("metadata.json not found")
def view(fx):
    pass
    try:
        folder=f"view_{fx.number}"
        with open(".agit/metadata.json","r") as f:
            data=json.load(f)
            if fx.number not in data:
                print("the commit number is not present ! ")
                return 0
        file=data[fx.number]['files'] #dict {"filename":hash}
        for name,h in file.items():
            if fx.only and name not in fx.only:
                continue
            if fx.exclude and name in fx.exclude:
                continue
            
            with open(os.path.join(".agit", "objects", h), "rb") as ff:
                datt= ff.read()
            print(f"{name} restored for viewing")
            out = os.path.join(folder, name)
            if os.path.exists(out):
                print(f"{out} exists, overwriting!")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as f:
                f.write(datt)


            
    except FileNotFoundError:
        print("agit view failed!")
        raise FileNotFoundError("metadata.json not found")
def load(fx):
    try:
        with open(".agit/metadata.json","r") as f:
            data=json.load(f)
            if fx.number not in data:
                print("the commit number is not present ! ")
                return 0
            confirm = input("restoring previous commits will overwrite your file/files.\n"
            "are you sure?y/n")
        if confirm=="y":
            file=data[fx.number]['files'] #dict {"filename":hash}
            for name,h in file.items():
                if fx.only and name not in fx.only:
                    continue
                if fx.exclude and name in fx.exclude:
                    continue
                
                with open(os.path.join(".agit", "objects", h), "rb") as ff:
                    datt= ff.read()
                print(f"{name} restored for viewing")
                out = os.path.join(name)
                if os.path.exists(out):
                    print(f"{out} exists, overwriting!")
                os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
                with open(out, "wb") as f:
                    f.write(datt)
    except FileNotFoundError:
        print("agit view failed!")
        raise FileNotFoundError("metadata.json not found")
def delete(fx):
    try:
        with open(".agit/metadata.json","r") as f:
          d=json.load(f)
          if fx.number not in d:
                print("the commit number is not present ! ")
                return 0
          inp=input("Confirm deletion y/n")
          if inp=='y':
            del d[str(fx.number)]
            with open(".agit/metadata.json","w") as f:
                      json.dump(d,f,indent=2)
          else :
              return 0
          print("Commit deleted")
    except FileNotFoundError:
        print("file not found")
          
args = agit()
if args.command != "init" and not os.path.isdir(".agit"):
    print("Not an agit folder. Run: agit init")
elif args.command == "init":
    ainit(args)
elif args.command == "commit":
    acommit(args)
elif args.command == "log":
    showlogs(args)
elif args.command == "view":
    view(args)
elif args.command == "load":
    load(args)
elif args.command == "dlt":
    delete(args)