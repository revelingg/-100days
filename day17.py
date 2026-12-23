class User: 
    #methods what it does, attributes what it has 
    
    def __init__(self, user_id, username):
        self.id = user_id
        self.username = username
        self.followers = 0
        self.following = 0
    
    def follow(self, user):
        pass  
        user.followerrs += 1
        self.following += 1
        

user_1 = User("001", "Dan")
user_2 = User("002", "Keyli")

print(user_1.followers)
print(user_2.following)