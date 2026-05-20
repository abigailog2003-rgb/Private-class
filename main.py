class myclass:
    __privatevar = 30 
    def __privatemeth():
        print("hello")

    def hello():
        print(myclass.__privatevar)
ob=myclass()
ob.__privatemeth()
ob.hello() 
       